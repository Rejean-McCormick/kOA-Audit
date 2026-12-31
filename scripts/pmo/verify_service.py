"""Local capability job test. Uses the pinned Katalyse source and test-only SQLite."""
import argparse
import json
import os
from pathlib import Path
import sys
from uuid import uuid4

from verify_forms import checkout, observe, run, FORM_CHECKS, REVISIONS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--keyflow', type=Path, required=True)
    parser.add_argument('--katalyse', type=Path, required=True)
    args = parser.parse_args()
    source, target = args.keyflow.resolve(), args.katalyse.resolve()
    for name, path in [('KeyFlow', source), ('Katalyse', target)]:
        checkout(name, path, os.environ)
    form = json.loads(run(['node', '--input-type=module', '-', str(source), str(target)],
                          source, os.environ, FORM_CHECKS))
    for key in list(os.environ):
        if key.startswith('KATALYSE_'):
            del os.environ[key]
    os.environ.update(KATALYSE_DATABASE_URL='sqlite:///:memory:',
                      KATALYSE_ALLOW_PUBLIC_SEARCH='0', KATALYSE_MODE='demo')
    researcher, other = str(uuid4()), str(uuid4())
    os.environ.update(KATALYSE_DEMO_TOKEN=researcher, KATALYSE_OTHER_TOKEN=other)
    sys.path.insert(0, str(target / 'backend'))
    from fastapi.testclient import TestClient
    from katalyse.api import create_app
    from katalyse.service import Service
    from katalyse.db import make_engine
    from katalyse.security import digest
    from katalyse.catalog import STUDIOS

    checks = []
    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    def ref(kind):
        return {'owner': 'demo-konnaxion', 'kind': kind, 'id': 'simulation',
                'scope': 'demo-lab', 'binding': 'live'}

    client = TestClient(create_app(Service(make_engine('sqlite:///:memory:'))))
    headers = {'Authorization': 'Bearer ' + researcher, 'Idempotency-Key': str(uuid4())}
    foreign = {'Authorization': 'Bearer ' + other, 'Idempotency-Key': str(uuid4())}
    res = client.post('/api/v1/workspaces', headers=headers, json={
        'project_ref': ref('project'), 'context_ref': ref('context'),
        'enabled_studios': STUDIOS, 'preferences': {}})
    check('Espace fictif créé en mémoire', res.status_code == 201)
    base = '/api/workbench/v1/workspaces/' + res.json()['id'] + '/jobs'
    observations = [
        {'dimension': 'operate', 'phase': row['phase'],
         'finding': f"{row['minutes']} minutes", 'evidence': ['sha256:' + digest(row)],
         'uncertainty': 'Scénario fictif, une observation par phase'} for row in form['rows']
    ]
    payload = {'tool': 'exchange.capability', 'input': {'observations': observations}}
    check('Soumission sans identité refusée',
          client.post(base, json=payload, headers={'Idempotency-Key': str(uuid4())}).status_code == 401)
    check('Soumission depuis une autre organisation refusée',
          client.post(base, json=payload, headers=foreign).status_code == 404)
    res = client.post(base, json=payload, headers=headers)
    check('Travail placé en file', res.status_code == 202 and res.json()['state'] == 'queued')
    job_id = res.json()['id']
    path = base + '/' + job_id
    retry = client.post(base, json=payload, headers=headers)
    check('Nouvelle soumission identique sans création en double',
          retry.status_code == 202 and retry.json()['id'] == job_id)
    changed = {'tool': 'exchange.capability', 'input': {'observations': observations[:1]}}
    check('Même clé et données différentes refusées',
          client.post(base, json=changed, headers=headers).status_code == 409)
    check('Lecture depuis une autre organisation refusée',
          client.get(path, headers=foreign).status_code == 404)
    check('Annulation par une autre organisation refusée',
          client.post(path + '/cancel', headers=foreign).status_code == 404)
    check('Exécution par le processus de travail isolé', client.app.state.jobs.work_once())
    response = client.get(path, headers=headers)
    check('Résultat accessible dans le périmètre autorisé',
          response.status_code == 200 and response.json()['state'] == 'succeeded')
    output = response.json()['output']
    check('Preuve de calcul sans reçu propriétaire ni artefact canonique',
          output['canonical_artifact'] is False and output['owner_receipt'] is False)
    expected = observe(target, form['rows'])[1]
    check('Empreintes identiques en calcul direct et via le service',
          output['input_digest'] == 'sha256:' + expected['input_sha256']
          and output['output_digest'] == 'sha256:' + expected['observation_sha256'])
    check('Résultat terminé toujours inaccessible à une autre organisation',
          client.get(path, headers=foreign).status_code == 404)
    check('Une seule tâche, aucune réexécution en attente',
          len(client.get(base, headers=headers).json()['items']) == 1
          and not client.app.state.jobs.work_once())
    print(json.dumps({'schema': 'koa.synthetic-capability-service.v1', 'revisions': REVISIONS,
                      'checks': checks, 'count': len(checks),
                      'input_sha256': expected['input_sha256'],
                      'output_sha256': expected['observation_sha256']},
                     sort_keys=True, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()
