#!/usr/bin/env bash


CONTROL_PLANE_PLUGINS="${CONTROL_PLANE_PLUGINS:-/home/sheena/workspace/control_plane_plugins/plugins}"

plugin_dirs=(
  --plugin-dir "$CONTROL_PLANE_PLUGINS/writing"
  --plugin-dir "$CONTROL_PLANE_PLUGINS/ux-practice"
  --plugin-dir "$CONTROL_PLANE_PLUGINS/eng-practice"

)

CLAUDE_PLUGINS_LOADED=1 claude "${plugin_dirs[@]}" "$@"
