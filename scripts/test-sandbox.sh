#!/usr/bin/env bash
set -euo pipefail

if [[ $# -gt 1 || ( $# -eq 1 && $1 != --plan ) ]]; then
  echo 'Usage: test-sandbox.sh [--plan]' >&2
  exit 2
fi

root=$(cd "$(dirname "$0")/.." && pwd -P)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/pi-test.XXXXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
name=pi-test-$(printf '%s' "${tmp##*.}" | tr '[:upper:]' '[:lower:]')
project="$tmp/project"
cp "$root/sbxenv.global.yaml" "$tmp/sbxenv.yaml"
cp -R "$root/sandbox" "$tmp/.sbx-kits"
for kit in pi-packages pi-prompts python openrouter; do
  if [[ ! -f "$tmp/.sbx-kits/$kit/$kit.yaml" ]]; then
    echo "Missing kit: $kit" >&2
    exit 1
  fi
done

git init -q -b main "$project"
printf 'schemaVersion: "1"\n' > "$project/sbxenv.yaml"
git -C "$project" add sbxenv.yaml
git -C "$project" -c user.name=Test -c user.email=test@example.invalid commit -q -m 'Initialize test project' --no-gpg-sign

# The first explicit path sets projectDir; fileDir stays local to each file.
args=(--name "$name" "$project/sbxenv.yaml" "$tmp/sbxenv.yaml")
sbx --cloud=false env plan "${args[@]}"
if [[ ${1:-} == --plan ]]; then exit 0; fi
remote="sandbox-$name"
printf '\nGit transfer: the temporary repository is separate from your worktree.\n'
printf 'Copy this command now. After committing smoke in Pi, run it in a second host terminal from any directory:\n\n'
printf 'git -C %q fetch %q && git -C %q rev-parse %q\n\n' "$project" "$remote" "$project" "$remote/smoke"
read -r -p 'Check clone: true, the temporary project and kit paths. Start Pi? [y/N] ' answer
case $answer in y|Y) ;; *) exit 0 ;; esac

# Keep the files needed by env rm if startup or cleanup is interrupted.
trap - EXIT
printf 'Test repository: %s\nSandbox remote: sandbox-%s\n' "$project" "$name"
printf 'If interrupted, clean up from the host:\n  sbx --cloud=false env rm --force'
printf ' %q' "${args[@]}"
printf ' && rm -rf -- %q\n' "$tmp"
sbx --cloud=false env run "${args[@]}"
sbx --cloud=false env rm --force "${args[@]}"
rm -rf -- "$tmp"
