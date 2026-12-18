---
name: repo-guardrails
description: Audit a repo for missing Claude Code guardrails and, with the user's approval, add them — pre-push checks that block on failing tests/build, a guard for production-touching or irreversible commands, a permission allowlist for safe commands, "ask" rules for owned files, CI test gaps, and small scripts for recurring chores. Use when the user asks for hooks/rules/safety for a repo, or when a session-start note says the repo has no guardrails and the moment is relevant (before a push, deploy, or production change).
---

# Repo guardrails

Turn "things that hurt us before" into automatic checks. Every repo differs, so **propose first, install only what the user approves**, and prove each guard works.

## 1. Look (read-only)

Find out, from the repo itself:
- **How it ships.** What does a push to the default branch trigger (CI workflows, Pages/Vercel/Netlify deploy, release)? Are there deploy commands for prod resources (firebase deploy, terraform apply, kubectl, db migrations)?
- **How it is checked.** Test, typecheck, lint and build commands (package scripts, Makefile, pyproject). Which of them CI runs, and what CI skips (e.g. security-rules or integration tests).
- **What is owned or generated.** Files that another source owns (design tokens from a handoff, generated clients, vendored code, lockfiles).
- **Recurring chores.** Things done by hand more than once in this repo's history or this session (stale processes holding ports, manual screenshot runs, multi-step deploys).
- **Existing config.** `.claude/settings.json`, `.claude/settings.local.json`, git hooks, CI files. Merge with these; never replace them.

## 2. Propose (one message, ranked by value)

Offer only what this repo needs, each with one line on the failure it prevents:

1. **Pre-push check.** A PreToolUse hook on Bash that matches `git push`, runs the repo's fast checks (tests + typecheck/build), and returns `permissionDecision: "deny"` with the tail of the output when one fails. Add slower, path-scoped checks only when the relevant files changed (e.g. rules tests when `firestore.rules` differs from `origin/<default>`).
2. **Production guard.** A PreToolUse hook on Bash: `deny` force pushes to shared branches, and `ask` for prod deploys, destructive cloud/GitHub API calls and data migrations. Name the target in the reason.
3. **Permissions.** `allow` the read-only and test commands the repo runs constantly, `ask` on editing owned files (`Edit(path)`), and `deny` the irreversible ones.
4. **CI gaps.** Checks that run locally but not in CI.
5. **Scripts for chores.** Turn repeated manual fixes into package scripts (`pre<script>` hooks work well for cleanup).

Put shared guardrails in the project's `.claude/settings.json` and the hook scripts in `.claude/hooks/` (committed). Personal allowlists go in `.claude/settings.local.json`.

## 3. Build

- Write hooks as **Node `.mjs` scripts** (or the repo's own language) that read the hook JSON from stdin. Don't depend on `jq`, which is often missing, especially on Windows. Reference them as `node "$CLAUDE_PROJECT_DIR/.claude/hooks/<name>.mjs"`.
- Exit 0 with no output when the hook does not apply. Keep non-matching paths instant.
- Give slow hooks a `timeout` and a `statusMessage`.

## 4. Prove each guard

- **Write test payloads to files** with the Write tool, then run `node .claude/hooks/x.mjs < payload.json`. Never put trigger text (a push, force or deploy command) inside a Bash command line: once the guards are live, they react to the text of your own test command and prompt the user for nothing.
- Check every branch: allowed → silent, `ask`, and `deny`.
- For blocking checks, **prove the block**. Add a temporary failing test, confirm the push is denied and the reason names it, then delete the test.
- For path-scoped checks, temporarily touch the path (e.g. append a comment), confirm the extra check runs, then restore the file byte for byte.
- Run any new chore script once for real.
- If the user is shown an approval prompt caused by a test, say so right away.

## 5. Hand off

Commit the guardrails as their own commit, and ask before pushing: CI changes take effect on push. Add one line to the repo's CLAUDE.md, if it has one, saying where the guardrails live. Tell the user how to review them (`/hooks`) and how to opt this repo out of the session-start reminder: create `.claude/.no-guardrails`.
