#!/bin/bash
# Backs up research browser profile to a timestamped tarball
set -euo pipefail

PROFILE_SRC="/srv/sandboxed/backups/research-browser/profile-active"
BACKUP_DIR="/srv/sandboxed/backups/research-browser"

if [ ! -d "$PROFILE_SRC" ]; then
  echo "Error: Profile directory not found at $PROFILE_SRC"
  exit 1
fi

mkdir -p "$BACKUP_DIR"
BACKUP_FILE="$BACKUP_DIR/profile-$(date +%Y%m%d-%H%M%S).tar.gz"
tar czf "$BACKUP_FILE" -C "$PROFILE_SRC" .
echo "Backed up to $BACKUP_FILE ($(du -h "$BACKUP_FILE" | cut -f1))"

# Keep only last 5 backups
ls -t "$BACKUP_DIR"/profile-*.tar.gz | tail -n +6 | xargs -r rm -v
