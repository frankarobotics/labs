#!/bin/bash
# Checks that every non-merge commit in the range $1 (e.g. origin/main..HEAD) is signed off by its author.

set -e

range="${1:?usage: check-dco.sh <revision-range>}"
failed=0

for sha in $(git rev-list --no-merges "$range"); do
    author=$(git log -1 --format='%an <%ae>' "$sha")
    if ! git log -1 --format='%B' "$sha" | grep -qiF "Signed-off-by: $author"; then
        echo "Missing 'Signed-off-by: $author' in $(git log -1 --format='%h %s' "$sha")" >&2
        failed=1
    fi
done

if [ "$failed" -ne 0 ]; then
    echo "Sign off with 'git commit -s', or fix existing commits with 'git rebase --signoff <base>'." >&2
    exit 1
fi

echo "All commits in $range are signed off."
