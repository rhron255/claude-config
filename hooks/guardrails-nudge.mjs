// SessionStart hook (user-level): if the current git repo has no Claude Code guardrails,
// add a note to Claude's context to mention /repo-guardrails when relevant.
// It only adds context: no checks run and no files change. Silent when the repo already
// has project hooks, when the repo opted out with .claude/.no-guardrails, or outside git.
import { execSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

let input = {};
try {
  const raw = await new Promise((resolve) => {
    let s = '';
    process.stdin.on('data', (d) => (s += d));
    process.stdin.on('end', () => resolve(s));
  });
  input = JSON.parse(raw || '{}');
} catch { /* no input */ }

let root;
try {
  root = execSync('git rev-parse --show-toplevel', { cwd: input.cwd || process.cwd(), stdio: ['ignore', 'pipe', 'ignore'], encoding: 'utf8' }).trim();
} catch {
  process.exit(0); // not a git repo
}

const claudeDir = join(root, '.claude');
if (existsSync(join(claudeDir, '.no-guardrails'))) process.exit(0);

const hasHooks = ['settings.json', 'settings.local.json'].some((f) => {
  try {
    const s = JSON.parse(readFileSync(join(claudeDir, f), 'utf8'));
    return s.hooks && Object.keys(s.hooks).length > 0;
  } catch {
    return false;
  }
});
if (hasHooks) process.exit(0);

process.stdout.write(JSON.stringify({
  hookSpecificOutput: {
    hookEventName: 'SessionStart',
    additionalContext:
      'This git repo has no Claude Code guardrails yet (no project hooks in .claude/settings*.json). ' +
      'Do not run anything for this. When it becomes relevant — the user is about to push, deploy, change production, ' +
      'or a check was skipped or a manual fix repeated — briefly mention that /repo-guardrails can propose pre-push checks, ' +
      'a production guard and a permission allowlist for this repo. Mention it at most once per session.',
  },
}));
