#!/bin/sh
# commit.sh "message" -- commits only paper-100 task paths, rebases on remote, pushes
cd "$(git rev-parse --show-toplevel)"
git add paper-100-plan.md resources/paper-100
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -- paper-100-plan.md resources/paper-100 || exit 1
for i in 1 2 3 4 5; do git pull -q --rebase origin study/free-topics && git push -q origin HEAD:study/free-topics && break; sleep 3; done
git log --oneline -1
