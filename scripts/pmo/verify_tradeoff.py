"""A faster fictional procedure with more errors and rework, on pinned sources."""
import argparse
import json
import os
from pathlib import Path
import sys

from verify_forms import checkout, run, REVISIONS


FORM = r"""
import { strict as assert } from 'node:assert';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
const [keyflow, katalyse] = process.argv.slice(2);
const source = await import(pathToFileURL(join(keyflow, 'web', 'engine.mjs')));
const copy = await import(pathToFileURL(join(katalyse, 'frontend', 'keyflow', 'engine.mjs')));
const field = (id, type, options = {}) => ({id, type, label_key: 'field.' + id, required: true, ...options});
const blueprint = {
  blueprint_version: '1.0', blueprint_type: 'form',
  form: {id: 'CAP-DEMO-02', domain: 'simulation', title_key: 'title', status: 'draft'},
  languages: {source: 'fr', targets: ['en']},
  translations: [{key: 'field.minutes', fr: 'Temps de traitement', en: 'Processing time'}],
  blocks: [{id: 'procedure', title_key: 'procedure', fields: [
    field('phase', 'select', {options: [{key: 'before'}, {key: 'after'}]}),
    field('case_id', 'integer', {min_value: 1, max_value: 20}),
    field('minutes', 'integer', {min_value: 0, max_value: 480}),
    field('error', 'boolean'), field('rework', 'boolean'), field('consent', 'consent')
  ]}]
};
const a = source.compile(blueprint);
const b = copy.compile(blueprint);
assert.ok(a.ok && b.ok);
const produce = (phase, minutes, errors, reworks) => Array.from({length: 20}, (_, i) => ({
  phase, case_id: i + 1, minutes: minutes + (i % 2 ? 2 : -2),
  error: i < errors, rework: i < reworks, consent: true
}));
const input = [...produce('before', 40, 1, 2), ...produce('after', 25, 4, 6)];
function validate(row) {
  const result = source.validate(a.model, row);
  assert.deepEqual(copy.validate(b.model, row), result);
  return result;
}
const rows = input.map(row => {
  const result = validate(row);
  assert.ok(result.ok);
  assert.deepEqual({...result.values}, row);
  return result.values;
});
for (const change of [{error: undefined}, {rework: undefined}, {error: 'false'},
                      {consent: false}, {minutes: -1}, {case_id: 21}]) {
  assert.equal(validate({...input[0], ...change}).ok, false);
}
console.log(JSON.stringify(rows));
"""


def evaluate(rows, run_tool, digest):
    phases = ('before', 'after')
    expected_cases = {(phase, i) for phase in phases for i in range(1, 21)}
    if len(rows) != len(expected_cases) or {(r['phase'], r['case_id']) for r in rows} != expected_cases:
        raise ValueError('Each case must occur exactly once in each phase')
    measurements = []
    references = []
    for phase in phases:
        batch = [row for row in rows if row['phase'] == phase]
        references.append('sha256:' + digest(batch))
        for row in batch:
            for key, unit, value in (
                    ('minutes', 'min', row['minutes']),
                    ('error', '%', 100 * int(row['error'])),
                    ('rework', '%', 100 * int(row['rework']))):
                measurements.append({'property': phase + '.' + key, 'unit': unit, 'value': value})
    result = run_tool('laboratory.measurements', {'rows': measurements})
    groups = {record['property']: record for record in result['groups']}
    if result['missing'] or len(groups) != 6 or any(group['count'] != 20 for group in groups.values()):
        raise ValueError('Incomplete measurements')
    metrics = {key: [groups[phase + '.' + key]['mean'] for phase in phases]
               for key in ('minutes', 'error', 'rework')}
    # The decision rule belongs to this simulation. Katalyse checks the supplied findings.
    criteria = [
        {'id': key, 'finding': 'supported' if values[1] <= values[0] else 'contradicted',
         'evidence': references} for key, values in metrics.items()
    ]
    evidence = run_tool('validation.evidence-check', {'criteria': criteria})
    improvement = (not evidence['contradicted'] and not evidence['unverified']
                   and any(values[1] < values[0] for values in metrics.values()))
    return metrics, evidence, improvement


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--keyflow', type=Path, required=True)
    parser.add_argument('--katalyse', type=Path, required=True)
    args = parser.parse_args()
    source, target = args.keyflow.resolve(), args.katalyse.resolve()
    for name, path in [('KeyFlow', source), ('Katalyse', target)]:
        checkout(name, path, os.environ)
    rows = json.loads(run(['node', '--input-type=module', '-', str(source), str(target)],
                          source, os.environ, FORM))
    for key in list(os.environ):
        if key.startswith('KATALYSE_'):
            del os.environ[key]
    os.environ.update(KATALYSE_DATABASE_URL='sqlite:///:memory:', KATALYSE_ALLOW_PUBLIC_SEARCH='0')
    sys.path.insert(0, str(target / 'backend'))
    from katalyse.jobs import run_tool, run_isolated
    from katalyse.security import digest

    metrics, evidence, improvement = evaluate(rows, run_tool, digest)
    expected = {'minutes': [40, 25], 'error': [5, 20], 'rework': [10, 30]}
    if metrics != expected or evidence['contradicted'] != ['error', 'rework'] or improvement:
        raise AssertionError('The faster procedure must retain both adverse findings')
    if evidence['criteria'][0]['finding'] != 'supported' or evidence['unverified']:
        raise AssertionError('The time improvement must remain visible')
    # A decision that always rejects is just as misleading as a time-only decision.
    stable = rows[:20] + [{**row, 'phase': 'after'} for row in rows[:20]]
    faster = stable[:20] + [{**row, 'minutes': row['minutes'] - 15} for row in stable[20:]]
    if evaluate(stable, run_tool, digest)[2] or not evaluate(faster, run_tool, digest)[2]:
        raise AssertionError('The rule must distinguish an unchanged procedure from an improvement')
    for invalid in (rows[:-1], rows[:-1] + [rows[-2]]):
        try:
            evaluate(invalid, run_tool, digest)
        except ValueError:
            continue
        raise AssertionError('Missing or duplicate case accepted')
    status, worker = run_isolated('validation.evidence-check', {'criteria': evidence['criteria']})
    if (status != 'succeeded' or worker['value'] != evidence
            or worker['output_digest'] != 'sha256:' + digest(evidence)):
        raise AssertionError('The isolated worker disagrees with the direct calculation')
    print(json.dumps({
        'schema': 'koa.synthetic-tradeoff.v1', 'revisions': REVISIONS,
        'cases_per_phase': 20, 'phases': ['before', 'after'], 'metrics': metrics,
        'contradicted': evidence['contradicted'], 'overall_improvement_supported': improvement,
        'rule_controls': {'unchanged': False, 'faster_with_stable_quality': True},
        'validated_rows': len(rows), 'rejected_forms': 6, 'rejected_batches': 2,
        'input_sha256': digest(rows), 'output_sha256': digest(evidence),
        'worker_output_sha256': worker['output_digest'].removeprefix('sha256:'),
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
