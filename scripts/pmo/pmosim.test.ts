import 'reflect-metadata';
import test from 'node:test';
import assert from 'node:assert/strict';
import { IdentityService } from '../../src/orgo/modules/identity/identity.service';
import { WorkService } from '../../src/orgo/modules/work/work.service';
import type { ExecutionContext } from '../../src/orgo/platform/contracts';
import type { Database } from '../../src/orgo/platform/database';

const organizationId = 'org-a';
const permissions = ['work:read', 'work:write'];
const role = {
  organization_id: organizationId,
  role_permissions: [...permissions, 'admin:read'].map(code => ({ permission: { code } })),
};
const grant = { role, role_id: 'team-a-reader', scope_type: 'team', scope_reference: 'team-a' };
const identity = (overrides: Record<string, unknown> = {}) => new IdentityService({
  loginSession: { findUnique: async () => ({
    organization_id: organizationId, user_id: 'actor-a', expires_at: new Date('2099-01-01'),
  }) },
  userAccount: { findFirst: async () => ({
    id: 'actor-a', role_assignments: [grant, {
      role_id: 'org-b-admin',
      role: { organization_id: 'org-b', role_permissions: [{ permission: { code: '*' } }] },
    }],
  }) },
  apiToken: { findUnique: async () => null },
  ...overrides,
} as unknown as Database);

const work = new WorkService({} as Database);
const context = () => identity().authenticate('synthetic', { organization: organizationId });
const scope = { access_scope_type: 'team', access_scope_reference: 'team-a' };
const forbidden = { code: 'SCOPE_FORBIDDEN', status: 403 };

test('PMO synthetic / identity context does not inherit a foreign role or scoped admin rights', async () => {
  const ctx = await context();
  assert.deepEqual(ctx.permissions, []);
  assert.deepEqual(ctx.roleIds, []);
  assert.deepEqual(ctx.workGrants, [{ scope_type: 'team', scope_reference: 'team-a', role_id: 'team-a-reader', permissions }]);
});
test('PMO synthetic / different requested organization is refused', async () => {
  await assert.rejects(identity().authenticate('synthetic', {organization: 'org-b'}), {code: 'TENANT_MISMATCH', status: 403});
});
test('PMO synthetic / inactive identity, expired session and revoked session are refused', async () => {
  const inactive = identity({ userAccount: {findFirst: async () => null} });
  const expired = identity({ loginSession: {findUnique: async () => ({expires_at: new Date('2000-01-01')})} });
  const revoked = identity({ loginSession: {findUnique: async () => ({expires_at: new Date('2099-01-01'), terminated_at: new Date('2020-01-01')})} });
  for (const svc of [inactive, expired, revoked]) {
    await assert.rejects(svc.authenticate('synthetic', {}), {code: 'UNAUTHENTICATED', status: 401});
  }
});
test('PMO synthetic / matching scope allows read and write', async () => {
  const ctx = await context();
  for (const permission of permissions) work.assertAccess(ctx, scope, permission);
});
test('PMO synthetic / another scope, missing scope, unassigned capability and incomplete scope fail closed', async () => {
  const ctx = await context();
  assert.throws(() => work.assertAccess(ctx, {...scope, access_scope_reference:'team-b'}, 'work:read'), forbidden);
  assert.throws(() => work.assertAccess(ctx, {}, 'work:write'), forbidden);
  assert.throws(() => work.assertAccess(ctx, scope, 'work:assign'), forbidden);
  assert.throws(() => work.assertAccess(ctx, {access_scope_type:'team'}, 'work:write'), {code:'INVALID_SCOPE'});
});
test('PMO synthetic / restricted case creation is rejected before writing', async () => {
  const ctx = await context();
  let writes = 0;
  const tx = {case:{create: async () => { writes += 1; }}} as unknown as Database;
  await assert.rejects(work.createCase(ctx, {...scope,title:'Synthetic review',label:'2.11',visibility:'RESTRICTED'}, tx), forbidden);
  assert.equal(writes,0);
});
test('PMO synthetic / case and task queries include tenant and team scope, including the task parent', async () => {
  const ctx = await context();
  const expected = { organization_id: organizationId, AND: [{OR: [{...scope, visibility:{not:'RESTRICTED'}}]}] };
  assert.deepEqual(work.caseScope(ctx), expected);
  const task = work.taskScope(ctx);
  assert.equal(task.organization_id, organizationId);
  assert.deepEqual(task.AND, [
    {OR: [{...scope,OR: [{visibility:{not:'RESTRICTED'}},{owner_user_id:'actor-a'},{owner_role_id:{in:['team-a-reader']}}]}]},
    {OR: [{case_id:null},{case:expected}]},
  ]);
});
test('PMO synthetic / lack of read rights blocks query before repository access', async () => {
  const ctx: ExecutionContext = {...await context(),workGrants:[]};
  await assert.rejects(work.getCase(ctx,'case-a'), {code:'FORBIDDEN',status:403});
  await assert.rejects(work.getTask(ctx,'task-a'), {code:'FORBIDDEN',status:403});
});
