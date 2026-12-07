#!/bin/bash
# Prints the directory of the service named $1 (services/<group>/<name>).

set -e

name="$1"
paths=$(find services -mindepth 2 -maxdepth 2 -type d -name "$name" -exec test -f '{}/docker-compose.yml' \; -print 2>/dev/null)
count=$(printf '%s' "$paths" | grep -c . || true)

if [ "$count" -eq 0 ]; then
    echo "Error: Service not found: $name" >&2
    exit 1
fi

if [ "$count" -gt 1 ]; then
    echo "Error: Ambiguous service '$name' matches multiple directories:" >&2
    printf '  %s\n' $paths >&2
    exit 1
fi

echo "$paths"
