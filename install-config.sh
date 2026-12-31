#!/usr/bin/env bash
# Copies tmp/merge-config.new.json over the live Metadata Utilities config.json, only while Playnite is closed and the live file still matches tmp/merge-config.installed.json.
# After the copy, the new config becomes the baseline and the shared copy in dist/.
set -euo pipefail

project_dir="$(cd "$(dirname "$0")" && pwd)"
# Playnite folder: $PLAYNITE_DIR, else %APPDATA%\Playnite read from Windows (needs WSL's Windows interop).
if [ -z "${PLAYNITE_DIR:-}" ]; then
    windows_appdata="$(cmd.exe /c 'echo %APPDATA%' 2>/dev/null | tr -d '\r' || true)"
    if [ -z "$windows_appdata" ]; then
        echo "Can't read %APPDATA% from Windows. Set PLAYNITE_DIR to the Playnite folder (WSL path). Nothing written."
        exit 1
    fi
    PLAYNITE_DIR="$(wslpath "$windows_appdata")/Playnite"
fi
live_config_path="$PLAYNITE_DIR/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be/config.json"
if [ ! -f "$live_config_path" ]; then
    echo "No Metadata Utilities config at $live_config_path. Set PLAYNITE_DIR to the Playnite folder (WSL path). Nothing written."
    exit 1
fi

if ! running_tasks="$(/mnt/c/Windows/System32/tasklist.exe 2>/dev/null)"; then
    echo "Can't run tasklist.exe to check whether Playnite runs. Nothing written."
    exit 1
fi
if grep -qi 'Playnite.DesktopApp' <<<"$running_tasks"; then
    echo "Playnite is running: close it fully, then run this again. Nothing written."
    exit 1
fi
if ! python3 -I -c 'import json, sys; sys.exit(json.load(open(sys.argv[1], encoding="utf-8-sig")) != json.load(open(sys.argv[2], encoding="utf-8-sig")))' "$project_dir/tmp/merge-config.installed.json" "$live_config_path"; then
    echo "The live config changed since tmp/merge-config.installed.json. Nothing written."
    exit 1
fi
python3 -I -c 'import json, sys; json.load(open(sys.argv[1], encoding="utf-8"))' "$project_dir/tmp/merge-config.new.json"
mkdir -p "$project_dir/tmp/backups"
cp "$live_config_path" "$project_dir/tmp/backups/config.live-backup-$(date +%Y-%m-%d-%H%M).json"
cp "$project_dir/tmp/merge-config.new.json" "$live_config_path"
cp "$project_dir/tmp/merge-config.new.json" "$project_dir/tmp/merge-config.installed.json"
shared_config_dir="$project_dir/dist/ExtensionsData/485ab5f0-bfb1-4c17-93cc-20d8338673be"
mkdir -p "$shared_config_dir"
cp "$project_dir/tmp/merge-config.new.json" "$shared_config_dir/config.json"
echo "Overwritten. Backup of the old file is in $project_dir/tmp/backups; baseline and dist/ updated."
