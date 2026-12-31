// Local check: node .github/workflow-policy.mjs
// Review the block-form Actions conventions used here. CodeQL still analyzes data flow.
import assert from 'node:assert/strict';
import {readFileSync, readdirSync} from 'node:fs';

const writes = new Map([
  ['security.yml/codeql', ['security-events']],
  ['security.yml/scorecard', ['security-events']],
  ['pages.yml/deploy', ['pages', 'id-token']],
  ['container.yml/publish', ['packages']],
  ['build.yml/publish', ['contents']],
]);
const guards = new Map([
  ['pages.yml/deploy', "github.ref == 'refs/heads/master' && github.event_name != 'pull_request'"],
  ['container.yml/publish', "github.event_name == 'push' && github.repository == 'OpenBHD/OpenBHD-Server'"],
  ['build.yml/publish', "github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')"],
]);

function check(file, content) {
  const lines = content.split(/\r?\n/);
  let top = false, job = '', steps = false, guard = '';
  let permissions = -1, shell = -1, checkout = -1, hardened = false;
  let checkoutIndent = 0;
  const fail = (n, message) => { throw Error(file + ':' + (n + 1) + ' ' + message); };
  for (const [n, raw] of lines.entries()) {
    if (!raw.trim()) continue;
    const indent = raw.length - raw.trimStart().length;
    // Include shell comments. Expressions expand before shell parsing.
    const line = raw.trim().replace(/^-\s+/, '');
    if (indent <= shell) shell = -1;
    if (/^run:/.test(line)) shell = raw.trimStart().startsWith('- ') ? indent + 2 : indent;
    if (shell >= 0) {
      if (raw.includes('$' + '{{')) fail(n, 'Pass expressions through env, never inline them in scripts.');
      continue;
    }
    if (line.startsWith('#')) continue;
    const text = line.replace(/\s+#.*$/, '');
    if (/pull_request_target\b/.test(text)) fail(n, 'Use a read-only pull_request workflow.');
    if (/[{,]\s*["']?(uses|run|permissions)["']?:|^["'](uses|run|permissions)["']:/.test(text))
      fail(n, 'Use unquoted block keys for workflow controls.');
    if (checkout >= 0 && indent <= checkoutIndent) fail(checkout, 'Disable credential persistence on checkout.');
    if (indent <= permissions) permissions = -1;
    if (indent === 2 && /^[\w-]+:$/.test(text)) {
      job = file + '/' + text.slice(0, -1);
      steps = false;
      hardened = false;
      guard = '';
    }
    if (indent === 4 && text.startsWith('if: ')) guard = text.slice(4);
    if (indent === 4 && text === 'steps:') steps = true;
    if (indent === 4 && text.startsWith('runs-on:')) hardened = text.startsWith('runs-on: windows-');
    if (text.startsWith('permissions:')) {
      if (!/^permissions:(?: \{\})?$/.test(text) || ![0, 4].includes(indent))
        fail(n, 'Use an explicit permission map.');
      if (!indent) top = true;
      permissions = indent;
    } else if (permissions >= 0) {
      const match = /^([\w-]+): (read|none|write)$/.exec(text);
      if (!match || indent !== permissions + 2) fail(n, 'Unexpected permission entry.');
      if (match[2] === 'write' && (!permissions || !writes.get(job)?.includes(match[1]) ||
          (guards.has(job) && guard !== guards.get(job))))
        fail(n, 'Unexpected write permission or missing publish guard.');
    }
    if (text.startsWith('uses:')) {
      const match = /^uses: ([\w./-]+)@[a-f0-9]{40}$/.exec(text);
      if (!match) fail(n, 'Pin actions to a full commit SHA.');
      if (match[1] === 'actions/checkout') {
        checkout = n;
        checkoutIndent = raw.trimStart().startsWith('- ') ? indent : indent - 2;
      }
      if (match[1] === 'step-security/harden-runner') hardened = true;
    }
    if (steps && raw.startsWith('      - ') && !hardened)
      fail(n, 'Run harden-runner before Linux build steps.');
    if (text.startsWith('persist-credentials:')) {
      if (text !== 'persist-credentials: false') fail(n, 'Do not persist checkout credentials.');
      checkout = -1;
    }
  }
  if (!top) fail(0, 'Declare top-level read-only permissions.');
  if (checkout >= 0) fail(checkout, 'Disable checkout credential persistence.');
}

const root = new URL('workflows/', import.meta.url);
const files = readdirSync(root).filter(name => /\.ya?ml$/.test(name));
assert(files.includes('security.yml'));
for (const name of files) check(name, readFileSync(new URL(name, root), 'utf8'));
console.log('Workflow policy passed for', files.length, 'workflows.');

// Exercise representative rejects on every run, using our own read-only job as a fixture.
const policy = readFileSync(new URL('policy.yml', root), 'utf8');
for (const [key, replacement, message] of [
  ['contents: read', 'contents: write', /Unexpected write permission/],
  ['permissions:\n  contents: read', 'permissions: write-all', /explicit permission/],
  ['pull_request:', 'pull_request_target:', /read-only pull_request/],
  [/actions\/checkout@[a-f0-9]+/, 'actions/checkout@main', /full commit SHA/],
  ['persist-credentials: false', 'persist-credentials: true', /persist checkout/],
  ['persist-credentials: false', '', /credential persistence/],
  ['run: node', 'run: echo $' + '{{ github.head_ref }}', /expressions through env/],
  ['run: node', 'run: |\n          echo $' + '{{ inputs.tag }}', /expressions through env/],
]) {
  assert.throws(() => check('policy.yml', policy.replace(key, replacement)), message);
}
