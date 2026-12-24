import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import path from 'node:path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const rows = JSON.parse(fs.readFileSync(path.join(dir, 'baseline.json')));
const version = rows.find(row => row.repo === 'ui-toolkit')?.core;
assert.match(version, /^\d+\.\d+\.\d+$/);
for (const row of rows) {
  if (row.repo === 'embed-webcomponent') assert.equal(row.core, null);
  else assert.equal(row.core, version, row.repo + ' must follow the common framework release');
}
const names = new Set(rows.map(r => r.repo));
assert.equal(names.size, rows.length);
assert.ok(names.size >= 20);
const order = new Set();
const stack = new Set();
function visit(name) {
  if (order.has(name)) return;
  assert.ok(!stack.has(name), 'Dependency cycle at ' + name);
  stack.add(name);
  const r = rows.find(row => row.repo === name);
  assert.ok(r, 'Missing dependency ' + name);
  assert.match(r.repo, /^[a-z0-9-]+$/);
  assert.match(r.commit, /^[a-f0-9]{40}$/);
  if (r.downport) assert.match(r.downport, /^[a-f0-9]{40}$/);
  if (r.nw702) assert.ok(r.downport, 'Missing downport tag for ' + r.repo);
  assert.ok(['main','standard'].includes(r.branch));
  assert.ok(['prototype','experimental','unassessed','beta','stable','maintenance'].includes(r.stage));
  if (r.stage === 'stable') assert.ok(r.release && r.evidence, 'Stable requires release and system evidence');
  for (const dep of r.dependencies) {
    assert.match(dep, /^[a-zA-Z0-9-]+\/[a-zA-Z0-9-]+$/);
    if (dep.startsWith('abap2UI5-addons/')) visit(dep.split('/')[1]);
  }
  stack.delete(name);
  order.add(name);
}
for (const name of names) visit(name);
function tagLink(row, suffix) {
  const name = version + suffix;
  return '[' + name + '](https://github.com/abap2UI5-addons/' + row.repo + '/tree/' + name + ')';
}
const body = [
  '# Installation baseline · abap2UI5 ' + version, '',
  'Use core ' + version + ' for Standard and Cloud, and ' + version + '-702 for downports. The bundle check examines objects and ABAP syntax for UI Toolkit, Basis Tools, SQL Console, ABAP Cloud GUI, Admin Cockpit and Interface Monitor. Cloud checks exclude native SQL. SAP runtime compatibility remains unverified. Cloud records catalogue declarations. The downport column links to generated 702 sources. A dash means no declaration or no pin found. The source links point to the aligned commits.', '',
  '| Source | Stage | Git tag | Cloud | Downport tag | Install first |',
  '|---|---|---|---|---|---|',
  ...rows.map(r => '| [' + r.repo + '](https://github.com/abap2UI5-addons/' + r.repo + '/tree/' + r.commit + ') | ' + [r.stage, r.core ? tagLink(r, '') : '—', r.cloud ? 'yes' : '—', r.downport ? tagLink(r, '-702') : '—', r.dependencies.join(', ') || '—'].join(' | ') + ' |'),
  '', '## Dependency order', '', 'Start with abap2UI5. Select only the required projects. Install external dependencies in the order shown above. The sequence below covers dependencies within this organisation.', '',
  ...[...order].map((n,i) => (i+1) + '. ' + n), ''
].join('\n');
const dest = path.join(dir,'MATRIX.md');
if (process.argv.includes('--write')) fs.writeFileSync(dest, body);
else assert.equal(fs.readFileSync(dest,'utf8'), body, 'Regenerate with node releases/check.mjs --write');
if (process.argv.includes('--remote')) {
  for (const r of rows) {
    const endpoint = 'repos/abap2UI5-addons/' + r.repo + '/commits/' + r.commit;
    const sha = execFileSync('gh',['api',endpoint,'--jq','.sha'],{encoding:'utf8',timeout:30000});
    assert.equal(sha.trim(),r.commit);
    if (!r.core) continue;
    for (const [suffix, expected] of [['', r.commit], ['-702', r.downport]]) {
      if (!expected) continue;
      const ref = 'repos/abap2UI5-addons/' + r.repo + '/commits/' + version + suffix;
      const actual = execFileSync('gh', ['api', ref, '--jq', '.sha'], {encoding:'utf8',timeout:30000});
      assert.equal(actual.trim(), expected, r.repo + ' tag differs from the inventory');
    }
  }
}
console.log(rows.length + ' repositories checked');
