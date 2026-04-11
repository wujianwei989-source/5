#!/usr/bin/env python3
"""
Deprecated compatibility wrapper.

Canonical BTC 5m runner is: test_btc_5m_session_exit_sl.py
This wrapper keeps old command paths working but routes execution
through the canonical script to avoid duplicated strategy logic.
"""

import argparse
import os
import subprocess
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=float, default=0.70)
    ap.add_argument("--stake-usd", type=float, default=4.0)
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--repo", default="/Users/evgenianosko/.openclaw/workspace/pm-hl-conservative-plus-repo")
    ap.add_argument("--profile", default="conservative")
    ap.add_argument("--entry-timeout-min", type=int, default=8)
    ap.add_argument("--poll-sec", type=float, default=2.0)
    args = ap.parse_args()

    script = "/Users/evgenianosko/.openclaw/workspace/skills/btc-5m-live/scripts/test_btc_5m_session_exit_sl.py"
    cmd = [
        ".venv/bin/python",
        script,
        "--profile",
        str(args.profile),
        "--threshold",
        str(args.threshold),
        "--stake-usd",
        str(args.stake_usd),
        "--entry-timeout-min",
        str(args.entry_timeout_min),
        "--poll-sec",
        str(args.poll_sec),
    ]
    if args.execute:
        cmd.append("--execute")

    p = subprocess.run(cmd, cwd=args.repo)
    return int(p.returncode)


if __name__ == "__main__":
    raise SystemExit(main())
