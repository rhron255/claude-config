# claude-config

My Claude Code setup: skills, hooks and settings. It syncs itself from `~/.claude`.

## What's here

| Path | What |
|---|---|
| `skills/` | Personal skills (`linear-algebra-1`, `obsidian-latex`, `repo-guardrails`) |
| `hooks/` | Hook scripts. `config-sync.mjs` keeps this repo in sync, `guardrails-nudge.mjs` suggests `/repo-guardrails` in repos without guardrails |
| `settings.json` | User settings: hooks, enabled plugins, extra marketplaces |

Credentials, history, sessions, project memory and plugin caches are never committed. `.gitignore` lists only what is allowed through.

## Grab a single skill

Copy a folder from `skills/` into your own `~/.claude/skills/`:

```sh
git clone https://github.com/rhron255/claude-config /tmp/cc
cp -r /tmp/cc/skills/obsidian-latex ~/.claude/skills/
```

## Use the whole setup on a new machine (autosync)

Needs `git`, `node` and push access to this repo.

```sh
cd ~/.claude
git init -b main
git remote add origin https://github.com/rhron255/claude-config
git fetch origin
git checkout -f -B main --track origin/main   # overwrites local settings.json / skills with the repo's
```

From then on, every session start pulls changes and every reply pushes local edits (commit message `sync from <hostname>`). If a pull conflicts, local files are left untouched and Claude tells you to merge by hand in `~/.claude`.

The sync hook does nothing in a `~/.claude` that isn't a clone, so copying `settings.json` on its own is safe.

