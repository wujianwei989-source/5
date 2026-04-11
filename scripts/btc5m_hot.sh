#!/usr/bin/env bash
set -euo pipefail

PROFILE="${1:-conservative}"
CTL="/Users/evgenianosko/.openclaw/workspace/skills/btc-5m-live/scripts/btc5m_ctl.sh"

if [[ "$PROFILE" != "conservative" && "$PROFILE" != "aggressive" ]]; then
  echo "Usage: $0 [conservative|aggressive]"
  exit 2
fi

exec "$CTL" start --profile "$PROFILE"
