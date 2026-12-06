#!/bin/bash
# Restores research browser profile from the latest backup
set -euo pipefail

PROFILE_DST="/srv/sandboxed/backups/research-browser/profile-active"
BACKUP_DIR="/srv/sandboxed/backups/research-browser"

LATEST=$(ls -t "$BACKUP_DIR"/profile-*.tar.gz 2>/dev/null | head -1)
if [ -z "$LATEST" ]; then
  echo "No backup found in $BACKUP_DIR"
  exit 1
fi

mkdir -p "$PROFILE_DST"
tar xzf "$LATEST" -C "$PROFILE_DST"
echo "Restored from $LATEST"
