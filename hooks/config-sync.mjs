// Auto-sync ~/.claude (skills, hooks, settings, agents, commands) with its GitHub repo.
//   node config-sync.mjs pull   -> SessionStart: fetch + rebase remote changes
//   node config-sync.mjs push   -> Stop: commit local changes and push (in background)
// Does nothing if ~/.claude is not a git clone with an "origin" remote, so it is
// harmless for anyone who copies settings.json without cloning the repo.
import { execFileSync, spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { homedir, hostname } from 'node:os';
import { join } from 'node:path';

const dir = join(homedir(), '.claude');
const mode = process.argv[2];

// Drain stdin so the hook runner never blocks on us.
process.stdin.resume();
process.stdin.on('data', () => {});

const git = (...args) =>
  execFileSync('git', ['-C', dir, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], timeout: 20000 }).trim();

function ok(...args) {
  try { git(...args); return true; } catch { return false; }
}

function done(code = 0) { process.exit(code); }

if (!existsSync(join(dir, '.git')) || !ok('remote', 'get-url', 'origin')) done();

if (mode === 'pull') {
  if (!ok('fetch', '--quiet', 'origin')) done();
  // Commit pending local edits first so a rebase never loses them.
  commitLocal();
  if (!ok('rebase', '--quiet', '@{u}')) {
    ok('rebase', '--abort');
    process.stdout.write(JSON.stringify({
      hookSpecificOutput: {
        hookEventName: 'SessionStart',
        additionalContext:
          'config-sync: ~/.claude could not be rebased onto its GitHub remote (conflict). ' +
          'Local config was left as is. Tell the user once that their synced Claude config needs a manual merge in ~/.claude.',
      },
    }));
  }
  done();
}

if (mode === 'push') {
  if (process.argv[3] !== '--bg') {
    // Run detached so the Stop hook returns immediately.
    const child = spawn(process.execPath, [process.argv[1], 'push', '--bg'], { detached: true, stdio: 'ignore', windowsHide: true });
    child.unref();
    done();
  }
  commitLocal();
  if (ok('rev-list', '--count', '@{u}..HEAD') && git('rev-list', '--count', '@{u}..HEAD') !== '0') {
    if (!ok('push', '--quiet', 'origin', 'HEAD')) {
      // Remote moved ahead: rebase and retry once.
      if (ok('pull', '--rebase', '--quiet')) ok('push', '--quiet', 'origin', 'HEAD');
      else ok('rebase', '--abort');
    }
  }
  done();
}

function commitLocal() {
  if (git('status', '--porcelain') === '') return;
  ok('add', '-A');
  ok('commit', '--quiet', '-m', `sync from ${hostname()}`);
}
