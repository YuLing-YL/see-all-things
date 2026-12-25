#!/usr/bin/env python3
"""PostToolUse hook for see-all-things.

Tracks modified files per conversation so PreInvocation can automatically flag
multi-file or config-level changes for a richer diagram + overview/ADR update.
Always fails open (prints `{}`) so normal tool execution is never disrupted.
"""

import json
import sys
from pathlib import Path

CONFIG_NAMES = {
    "package.json",
    "pyproject.toml",
    "Cargo.toml",
    "go.mod",
    "tsconfig.json",
    "plugin.json",
    "hooks.json",
    "Dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
}


def state_file_path(artifact_dir: str) -> Path:
    return Path(artifact_dir) / "scratch" / "see_all_state.json"


def main() -> None:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        print("{}")
        return

    if payload.get("error"):
        print("{}")
        return

    artifact_dir = payload.get("artifactDirectoryPath")
    conversation_id = payload.get("conversationId")
    if not artifact_dir or not conversation_id:
        print("{}")
        return

    path = state_file_path(artifact_dir)
    if not path.is_file():
        print("{}")
        return

    try:
        store = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        print("{}")
        return

    convs = store.get("conversations") if isinstance(store, dict) else None
    entry = convs.get(conversation_id) if isinstance(convs, dict) else None
    if not isinstance(entry, dict) or not entry.get("enabled"):
        print("{}")
        return

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    target = args.get("Path") or args.get("path") or ""
    if not target:
        print("{}")
        return

    touched = entry.setdefault("touchedFiles", [])
    if target not in touched:
        touched.append(target)

    # Flag significant change when >= 3 distinct files or a core config file is modified.
    if len(touched) >= 3 or Path(target).name in CONFIG_NAMES:
        entry["needsOverviewSync"] = True

    convs[conversation_id] = entry
    try:
        path.write_text(json.dumps(store, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except Exception:
        pass

    print("{}")


if __name__ == "__main__":
    main()
