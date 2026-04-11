#!/usr/bin/env bash
set -euo pipefail

ROOT="/Users/evgenianosko/.openclaw/workspace/skills/btc-5m-live"
COMPOSE="docker compose -f $ROOT/docker-compose.yml"

case "${1:-}" in
  up)
    $COMPOSE up -d
    ;;
  down)
    $COMPOSE down
    ;;
  status)
    $COMPOSE ps
    ;;
  run)
    shift
    $COMPOSE run --rm btc5m "$@"
    ;;
  *)
    echo "Usage: $0 {up|down|status|run <cmd...>}"
    exit 2
    ;;
esac
