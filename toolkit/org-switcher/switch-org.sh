#!/bin/sh
# macOS/Linux launcher for the IDMC Org Switcher.
# Usage: ./switch-org.sh [org-name | --add | --list]
cd "$(dirname "$0")"
python3 switch_org.py "$@"
