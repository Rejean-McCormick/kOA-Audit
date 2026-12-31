"""Offline checks for pinned public KeyFlow and Katalyse checkouts.

Run with Python 3.11+, Node 20+, Git and Katalyse's test dependencies.
Clone with core.autocrlf=false so Git preserves the locked source bytes.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch


REVISIONS = {
    'KeyFlow': '833e24cc287c99de912ede0a5e0684c7a929a613',
    'Katalyse': '06dc6d35247139fa4e57e8cd8fc4384a7214fa7b',
}
ENGINE_SHA256 = 'f5cf15d5d4eebc6d2473fecaf320b6144a33c5cd04833f45ea2c0ce62d8f262a'

FORM_CHECKS = r"""
import { strict as assert } from 'node:assert';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
const [keyflow, katalyse] = process.argv.slice(2);
const source = join(keyflow, 'web', 'engine.mjs');
const copy = join(katalyse, 'frontend', 'keyflow', 'engine.mjs');
const { compile, validate, translate } = await import(pathToFileURL(source));
const integrated = await import(pathToFileURL(copy));

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const read = path => readFileSync(path, 'utf8');
const pin = JSON.parse(read(join(katalyse, 'frontend', 'keyflow', 'manifest.json')));
const tests = [];
function check(label, run) {
  run();
  tests.push(label);
}
check('Moteur source et copie Katalyse identiques au verrou SHA-256 en LF', () => {
  assert.equal(sha256(read(source)), pin.sha256);
  assert.equal(sha256(read(copy)), pin.sha256);
});
const field = (id, type, options = {}) => ({ id, type, label_key: 'field.' + id, required: true, ...options });
const blueprint = {
  blueprint_version: '1.0', blueprint_type: 'form',
  form: { id: 'CAP-DEMO-01', domain: 'simulation', title_key: 'title', status: 'draft' },
  languages: { source: 'fr', targets: ['en'] },
  translations: [{key: 'field.minutes', fr: 'Temps de traitement', en: 'Processing time'}],
  blocks: [{id: 'procedure', title_key: 'procedure', fields: [
    field('phase', 'select', {options: [{key: 'before'}, {key: 'after'}]}),
    field('minutes', 'integer', {min_value: 0, max_value: 480}),
    field('procedure_documented', 'boolean'),
    field('minutes_training', 'integer', {required: false, min_value: 0, max_value: 480}),
    field('consent', 'consent'),
    field('version', 'hidden', {default_value: '1'}),
  ]}]
};
const before = {phase: 'before', minutes: 40, procedure_documented: false, consent: true};
const after = {phase: 'after', minutes: 25, procedure_documented: true, minutes_training: 0, consent: true};
const compiled = compile(blueprint);
check('Formulaire fictif compilé en brouillon', () => assert.equal(compiled.ok, true));
const {model} = compiled;
const samples = [before, after].map(row => validate(model, row));
check('Même résultat de validation dans le moteur source et dans la copie Katalyse', () => {
  const copy = integrated.compile(blueprint);
  assert.equal(copy.ok, true);
  assert.deepEqual([before, after].map(row => integrated.validate(copy.model, row)), samples);
  assert.ok(samples.every(item => item.ok));
});
check('Une réponse absente reste absente, zéro est conservé', () => {
  assert.equal(Object.hasOwn(samples[0].values, 'minutes_training'), false);
  assert.equal(samples[1].values.minutes_training, 0);
  assert.equal(samples[0].values.procedure_documented, false);
});
check('Version du formulaire conservée dans les deux réponses', () => {
  assert.ok(samples.every(s => s.values.version === '1'));
});
check('Même identifiant en français et en anglais, repli marqué', () => {
  assert.equal(translate(model, 'field.minutes', 'fr').text, 'Temps de traitement');
  assert.equal(translate(model, 'field.minutes', 'en').text, 'Processing time');
  assert.equal(translate(model, 'field.minutes', 'it').status, 'fallback');
});
for (const [label, delta] of [
  ['Consentement absent', {consent: undefined}],
  ['Consentement refusé', {consent: false}],
  ['Indicateur obligatoire manquant', {minutes: null}],
  ['Nombre fourni en texte', {minutes: '40'}],
  ['Durée négative', {minutes: -1}],
  ['Durée hors plafond', {minutes: 481}],
  ['Option inconnue', {phase: 'unregistered'}],
  ['Version modifiée', {version: '2'}],
  ['Champ supplémentaire', {extra: true}],
]) {
  check(label + ' : rejet sans réponse validée', () => {
    const result = validate(model, {...before, ...delta});
    assert.equal(result.ok, false);
    assert.equal(Object.hasOwn(result, 'values'), false);
  });
}
for (const [label, change] of [
  ['Branchement conditionnel non pris en charge', b => { b.blocks[0].condition = {field_id: 'phase', equals: 'before'}; }],
  ['Champ marqué sensible', b => { b.blocks[0].fields[0].sensitivity = 'personal_identity'; }],
  ['Identifiant de champ répété', b => { b.blocks[0].fields.push(b.blocks[0].fields[0]); }],
  ['Publication directe', b => { b.form.status = 'published'; }],
]) {
  check(label + ' : refus explicite', () => {
    const draft = structuredClone(blueprint);
    change(draft);
    assert.equal(compile(draft).ok, false);
  });
}
const rows = samples.map(s => s.values);
console.log(JSON.stringify({tests, pin: pin.sha256, blueprint_sha256: sha256(JSON.stringify(blueprint)), rows}));
"""


def run(command, cwd, env, source=None):
    proc = subprocess.run(command, cwd=cwd, env=env, input=source, capture_output=True,
                          encoding='utf-8', timeout=180, check=False)
    if proc.returncode:
        raise RuntimeError(f'{command[0]} failed: {proc.stderr[-1000:]} {proc.stdout[-1000:]}')
    return proc.stdout


def checkout(repo, path, env):
    revision = run(['git', 'rev-parse', 'HEAD'], path, env).strip()
    if revision != REVISIONS[repo] or run(['git', 'status', '--porcelain'], path, env):
        raise RuntimeError(f'{repo}: expected clean checkout at {REVISIONS[repo]}')


def test_counts(path, files, env):
    out = run(['node', '--test', '--test-reporter=tap', *files], path, env)
    counts = {key: int(value) for key, value in re.findall(r'^# (\w+) (\d+)$', out, re.M)}
    if not counts.get('tests') or counts.get('pass') != counts['tests']:
        raise RuntimeError('Incomplete native Node suite')
    return counts['pass']


def observe(katalyse, rows):
    sys.path.insert(0, str(katalyse / 'backend'))
    from katalyse.jobs import run_tool
    from katalyse.security import Fault, digest
    from katalyse.integrations import ik

    checks = []
    def check(label, passed):
        if not passed:
            raise AssertionError(label)
        checks.append(label)

    def reject(label, tool, data):
        try:
            run_tool(tool, data)
        except Fault as err:
            check(label, err.status == 422 and err.code == 'INPUT_INVALID')
        else:
            raise AssertionError(label)

    locked = katalyse / 'contracts/upstream/interaction-kernel'
    entries = json.loads((locked / 'lock.json').read_bytes())['files']
    profiles = ik.catalog()
    check('Contrats IK vérifiés sur leurs octets, sans adoption automatique',
          len(entries) == 35 and bool(profiles['profiles']) and not profiles['adopted'])
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / 'contracts'
        shutil.copytree(locked, clone)
        path = clone / entries[0]['path']
        path.write_bytes(path.read_bytes() + b'\n')
        with patch.object(ik, 'BASE', clone):
            try:
                ik.catalog()
            except Fault as err:
                check('Une copie modifiée du contrat est refusée',
                      err.status == 503 and err.code == 'CONTRACT_MISMATCH')
            else:
                raise AssertionError('Modified contract accepted')

    # Plan a follow-up in the fictional calendar. No reservations or external writes.
    def at(hour):
        return f'2026-01-05T{hour:02d}:00:00Z'

    def interval(start, end):
        return {'start': at(start), 'end': at(end)}

    plan = run_tool('exchange.windows', {
        **interval(9, 17),
        'busy': [interval(15, 18), interval(11, 13), interval(10, 12), interval(6, 8)],
    })
    check('Créneaux de suivi calculés sans double comptage des conflits',
          plan['windows'] == [
              {'start': '2026-01-05T09:00:00+00:00', 'end': '2026-01-05T10:00:00+00:00'},
              {'start': '2026-01-05T13:00:00+00:00', 'end': '2026-01-05T15:00:00+00:00'},
          ])
    reject('Créneau sans fuseau horaire refusé', 'exchange.windows',
           {**interval(9, 17), 'start': '2026-01-05T09:00:00'})
    reject('Créneau inversé refusé', 'exchange.windows', interval(17, 9))
    check('Journée occupée sans créneau disponible',
          run_tool('exchange.windows', {**interval(9, 17), 'busy': [interval(8, 18)]})['windows'] == [])

    first, second = rows
    check('Réponse absente, réponse négative et zéro restent distincts',
          'minutes_training' not in first and first['procedure_documented'] is False
          and second['minutes_training'] == 0 and second['procedure_documented'] is True)
    observations = [
        {'dimension': 'operate', 'phase': row['phase'],
         'finding': f"{row['minutes']} minutes", 'evidence': ['sha256:' + digest(row)],
         'uncertainty': 'Scénario fictif, une observation par phase'} for row in rows
    ]
    data = {'observations': observations}
    result = run_tool('exchange.capability', data)
    check('Les deux observations gardent leurs références et leurs incertitudes',
          all(result['dimensions']['operate'][o['phase']] == {
              k: o[k] for k in ('finding', 'evidence', 'uncertainty')} for o in observations))
    check('Neuf dimensions restent sans preuve, sans score agrégé',
          len(result['dimensions']) == 10 and len(result['missing']) == 9
          and 'operate' not in result['missing'] and 'score' not in result)
    check('Résultat reproductible à entrées identiques',
          digest(result) == digest(run_tool('exchange.capability', data)))
    partial = run_tool('exchange.capability', {'observations': observations[:1]})
    check('Une phase manquante demeure indéterminée',
          partial['dimensions']['operate']['after'] is None and 'operate' in partial['missing'])
    reject('Observation dupliquée refusée', 'exchange.capability',
           {'observations': [observations[0], observations[0]]})
    for field, value in [('dimension', 'other'), ('phase', 'other'), ('uncertainty', ''),
                         ('evidence', ['x'] * 101)]:
        reject('Observation invalide refusée : ' + field, 'exchange.capability',
               {'observations': [{**observations[0], field: value}]})
    reject('Liste vide refusée', 'exchange.capability', {'observations': []})

    measured = run_tool('laboratory.measurements', {'rows': [
        {'property': 'training', 'unit': 'min', 'missing_reason': 'Non renseigné'},
        {'property': 'training', 'unit': 'min', 'value': second['minutes_training']},
    ]})
    check('La mesure manquante est exclue du calcul et son motif est gardé',
          measured['groups'][0]['count'] == 1 and measured['groups'][0]['mean'] == 0
          and measured['missing'] == [{'row': 0, 'reason': 'Non renseigné'}])
    comparison = run_tool('validation.compare', {
        'expected': [40, 25], 'observed': [r['minutes'] for r in rows]})
    check('Les deux durées correspondent à la référence synthétique',
          comparison['all_within_tolerance'] and comparison['rmse'] == 0)
    mismatch = run_tool('validation.compare', {'expected': [40, 25], 'observed': [40, 26]})
    check('Une divergence de durée est signalée',
          not mismatch['all_within_tolerance'] and mismatch['rows'][1]['absolute_error'] == 1)
    reject('Conclusion positive sans preuve refusée', 'validation.evidence-check',
           {'criteria': [{'id': 'procedure', 'finding': 'supported', 'evidence': []}]})
    evidence = run_tool('validation.evidence-check', {'criteria': [
        {'id': 'training', 'finding': 'unverified', 'evidence': []},
        {'id': 'procedure', 'finding': 'contradicted', 'evidence': observations[0]['evidence']},
    ]})
    check('Inconnu et contredit restent distincts',
          evidence['unverified'] == ['training'] and evidence['contradicted'] == ['procedure'])
    return checks, {'ik_files': len(entries), 'dimensions': len(result['dimensions']),
                    'missing_dimensions': result['missing'], 'observation_sha256': digest(result),
                    'input_sha256': digest(data), 'reference_rmse': comparison['rmse']}


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--keyflow', type=Path, required=True)
    parser.add_argument('--katalyse', type=Path, required=True)
    args = parser.parse_args()
    keyflow, katalyse = args.keyflow.resolve(), args.katalyse.resolve()
    env = {k: v for k, v in os.environ.items() if not k.startswith('KATALYSE_')}
    env.update(KATALYSE_DATABASE_URL='sqlite:///:memory:', KATALYSE_ALLOW_PUBLIC_SEARCH='0',
               KATALYSE_ROOT=str(katalyse), PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',
               PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
    os.environ.update(KATALYSE_DATABASE_URL='sqlite:///:memory:', KATALYSE_ALLOW_PUBLIC_SEARCH='0')
    checkout('KeyFlow', keyflow, env)
    checkout('Katalyse', katalyse, env)
    counts = {
        'keyflow': test_counts(keyflow, ['tests/engine.test.mjs'], env),
        'katalyse_forms': test_counts(katalyse, ['tests/ui/structured-forms.test.mjs'], env),
        'katalyse_navigation': test_counts(katalyse, ['tests/ui/shell-navigation.test.mjs'], env),
    }
    out = run([sys.executable, '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider',
               '--disable-warnings', 'tests'], katalyse, env)
    match = re.search(r'(\d+) passed(?:, \d+ warnings?)? in ', out)
    if not match or re.search(r'\d+ (?:skipped|xfailed|xpassed|deselected)', out):
        raise RuntimeError('Incomplete native Python suite')
    counts['katalyse_backend'] = int(match[1])
    form = json.loads(run(['node', '--input-type=module', '-', str(keyflow), str(katalyse)],
                          keyflow, env, FORM_CHECKS))
    if form['pin'] != ENGINE_SHA256:
        raise RuntimeError('Unexpected engine digest')
    observations, evidence = observe(katalyse, form['rows'])
    counts.update(form_checks=len(form['tests']), observation_checks=len(observations))
    print(json.dumps({
        'schema': 'koa.synthetic-capability.v1', 'revisions': REVISIONS,
        'engine_sha256': ENGINE_SHA256, 'blueprint_sha256': form['blueprint_sha256'],
        'counts': counts, 'checks': {'form': form['tests'], 'observation': observations},
        'responses': form['rows'], 'evidence': evidence,
        'runtime': {'python': platform.python_version(), 'node': run(['node', '--version'], keyflow, env).strip(),
                    'packages': {name: importlib.metadata.version(name) for name in
                                 ('fastapi', 'sqlalchemy', 'pytest', 'scipy', 'numpy', 'httpx', 'networkx')}},
    }, ensure_ascii=True, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
