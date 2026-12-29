#!/usr/bin/env bash
# Prints one line for each new event on a GitHub repo's PRs. It only reads from GitHub.
#
#   bash watch-prs.sh STATE_FILE [REPO_FOLDER] [PR_NUMBER...]
#
# STATE_FILE   What was already seen. Kept between runs, so nothing is missed. Not in the repo.
# REPO_FOLDER  Default: the current folder.
# PR_NUMBER    Report only these PRs (or issues). Default: all.
#
# Events: PR merged, closed, reopened or no longer a draft; review; comment on a PR or an issue.
# PR_WATCH_INTERVAL (60) and PR_WATCH_OUTAGE (600) change the seconds between polls and
# the seconds without an answer before it says so.
set -u

die() { printf 'WATCHER: %s\n' "$1"; exit 1; }
to_unix() { if command -v cygpath >/dev/null 2>&1; then cygpath -u "$1"; else printf '%s\n' "$1"; fi; }

[ $# -ge 1 ] && [ -n "$1" ] || die 'usage: watch-prs.sh STATE_FILE [REPO_FOLDER] [PR_NUMBER...]'
command -v gh >/dev/null 2>&1 || die 'the gh program is not installed'
state=$(to_unix "$1"); shift
repo=.
case "${1-}" in
  '') [ $# -eq 0 ] || shift ;;
  *[!0-9#]*) repo=$(to_unix "$1"); shift ;;
esac
only=" $* "; only=${only//#/}
case "$only" in *[!0-9\ ]*) die "PR numbers expected, got:$only" ;; esac

mkdir -p "$(dirname "$state")" 2>/dev/null
state_dir=$(cd "$(dirname "$state")" 2>/dev/null && pwd) || die "can't use the state file's folder: $state"
state=$state_dir/$(basename "$state")
cd "$repo" 2>/dev/null || die "no such folder: $repo"
git rev-parse --git-dir >/dev/null 2>&1 || die "not a git repo: $repo"
top=$(git rev-parse --show-toplevel 2>/dev/null)
[ -z "$top" ] || [ "$top" != "$(git -C "$state_dir" rev-parse --show-toplevel 2>/dev/null)" ] ||
  die 'the state file must be outside the repo'

snap=$state.snap events=$state.events next=$state.next error=$state.error
trap 'rm -f "$snap" "$events" "$next" "$error"' EXIT
trap 'exit 0' INT TERM HUP

# Each jq filter prints rows of: kind, id, status, time, PR number, text. Tabs separate them.
clean='def clean: (. // "") | gsub("[\\s\\p{Cc}]+"; " ") | if length > 300 then .[0:300] + "..." else . end;'
query='query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) {
  nameWithOwner
  pullRequests(first: 100, orderBy: {field: UPDATED_AT, direction: DESC}) { nodes {
    number title state isDraft updatedAt closedAt
    reviews(last: 20) { nodes { fullDatabaseId state body submittedAt author { login } } }
  } } } }'
prs_jq=$clean'.data.repository | ["repo", .nameWithOwner], (.pullRequests.nodes |
  ["floor", "pr", (if length == 100 then last.updatedAt else "0" end)],
  (reverse[] | .number as $n |
    ["pr", $n, (if .state == "OPEN" and .isDraft then "DRAFT" else .state end), .closedAt // "0", $n, (.title | clean)],
    (.reviews.nodes[] | select(.state != "PENDING" and (.state != "COMMENTED" or (.body // "") != "")) |
      ["review", .fullDatabaseId, .state, .submittedAt // "0", $n,
       "by \(.author.login // "ghost") [review \(.fullDatabaseId)]: \(.body | clean)"])))
  | map(tostring) | join("\t")'
inline_jq=$clean'["floor", "inline", (if length == 100 then last.created_at else "0" end)],
  (reverse[] | (.pull_request_url | split("/") | last) as $n |
    ["inline", .id, "-", .created_at, $n,
     "comment on PR #\($n) \(.path | clean):\(.line // .original_line // "file") by \(.user.login // "ghost") [inline \(.id)]: \(.body | clean)"])
  | map(tostring) | join("\t")'
comments_jq=$clean'["floor", "comment", (if length == 100 then last.created_at else "0" end)],
  (reverse[] | (.issue_url | split("/") | last) as $n |
    ["comment", .id, "-", .created_at, $n,
     "comment on \(if .html_url | contains("/pull/") then "PR" else "issue" end) #\($n) by \(.user.login // "ghost") [comment \(.id)]: \(.body | clean)"])
  | map(tostring) | join("\t")'

ask() { MSYS_NO_PATHCONV=1 gh api "$@" 2>>"$error" </dev/null; }
snapshot() {
  : >"$error"
  ask graphql -F owner='{owner}' -F name='{repo}' -f query="$query" --jq "$prs_jq" >"$snap" &&
    ask 'repos/{owner}/{repo}/pulls/comments?sort=created&direction=desc&per_page=100' --jq "$inline_jq" >>"$snap" &&
    ask 'repos/{owner}/{repo}/issues/comments?sort=created&direction=desc&per_page=100' --jq "$comments_jq" >>"$snap"
}

# Compares the snapshot with the state: writes the events and the next state.
# Only the newest 100 PRs and comments are fetched. If there were more on the first run, "floor"
# is the time of the oldest one fetched: something unknown from before it is old, not new.
compare() {
  local old=$state
  [ -s "$state" ] || old=/dev/null
  : >"$events"
  LC_ALL=C awk -F '\t' -v only="$only" -v events="$events" '
    function say(line) { if (only !~ /[0-9]/ || index(only, " " $5 " ")) print line >> events }
    phase == 1 { seen[$1 FS $2] = $3; next }
    $1 == "repo" {
      first = !(("repo" FS "name") in seen)
      if (!first && seen["repo" FS "name"] != $2) { wrong = 1; exit }
      seen["repo" FS "name"] = $2; next
    }
    $1 == "floor" { if (first) seen[$1 FS $2] = $3; next }
    {
      key = $1 FS $2; known = key in seen; was = known ? seen[key] : ""; seen[key] = $3
      total[$1]++; if (known) old[$1]++
      if (first || was == $3) next
      floor = seen["floor" FS ($1 == "review" ? "pr" : $1)]
      if (!known && $4 "" <= floor "") next
      if ($1 == "pr") {
        if ($3 == "MERGED") say("PR #" $5 " merged: " $6)
        else if ($3 == "CLOSED") say("PR #" $5 " closed without merging: " $6)
        else if (was == "CLOSED") say("PR #" $5 " reopened: " $6)
        else if (was == "DRAFT") say("PR #" $5 " is ready for review, no longer a draft: " $6)
      } else if ($1 == "review") {
        if (!known) say("review (" tolower($3) ") on PR #" $5 " " $6)
      } else say($6)
    }
    END {
      if (wrong) exit 3
      for (kind in total) if (!first && total[kind] == 100 && !old[kind] && kind ~ /inline|comment/)
        print "WATCHER: over 100 new comments at once, so some may be missing here" >> events
      for (key in seen) print key FS seen[key]
    }' phase=1 "$old" phase=2 "$snap" >"$next"
}

interval=${PR_WATCH_INTERVAL:-60} outage=${PR_WATCH_OUTAGE:-600}
failing_since='' told=''
[ -s "$state" ] || new=1
while true; do
  if snapshot; then
    [ -z "$told" ] || printf 'WATCHER: GitHub answers again\n'
    failing_since='' told='' new=''
    compare
    case $? in
      0) cat "$events" && mv -f "$next" "$state" ;;  # Printed first: a kill in between repeats, never loses.
      3) die "the state file belongs to another repo: $state" ;;
    esac
  else
    [ -n "$failing_since" ] || failing_since=$SECONDS
    # On the very first run say it at once: it is probably the setup, such as a login or a remote.
    if [ -z "$told" ] && { [ -n "${new-}" ] || [ $((SECONDS - failing_since)) -ge "$outage" ]; }; then
      told=1
      printf 'WATCHER: no answer from GitHub, still trying. gh says: %s\n' "$(head -n 1 "$error" | cut -c 1-300)"
    fi
  fi
  sleep "$interval"
done
