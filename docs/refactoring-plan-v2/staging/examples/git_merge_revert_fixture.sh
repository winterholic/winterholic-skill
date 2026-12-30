#!/usr/bin/env bash
set -eu
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
cd "$d"
git init -q -b main
git config user.name Fixture
git config user.email fixture@example.invalid
printf 'base\n' > base.txt; git add base.txt; git commit -qm base
git switch -qc feature
printf 'feature\n' > feature.txt; git add feature.txt; git commit -qm feature
feature=$(git rev-parse HEAD)
git switch -q main
printf 'main\n' > main.txt; git add main.txt; git commit -qm main
git merge --no-ff -qm merge feature
merge=$(git rev-parse HEAD)
git revert -m 1 --no-edit "$merge" >/dev/null
test ! -e feature.txt
git merge-base --is-ancestor "$feature" HEAD
echo 'PASS revert removes feature tree but preserves feature ancestry'
git merge --no-edit feature
test ! -e feature.txt
echo 'PASS repeated merge does not restore reverted feature'
git revert --no-edit HEAD >/dev/null
test -f feature.txt
echo 'PASS revert of revert restores feature'
git --version
