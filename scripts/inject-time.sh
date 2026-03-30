#!/usr/bin/env bash
# inject-time.sh — outputs a Claude Code systemMessage with the current exact time.
# Registered as a SessionStart hook in ~/.claude/settings.json.

TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S %Z')
UNIX=$(date '+%s')

printf '{"systemMessage": "Session started at: %s (unix: %s). Use get_current_time() via the extra-features MCP for live time checks during this session."}' \
  "$TIMESTAMP" "$UNIX"
