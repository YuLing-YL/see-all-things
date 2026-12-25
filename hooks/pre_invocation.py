#!/usr/bin/env python3
"""PreInvocation hook for see-all-things.

Injects a concise reminder on the first model call of each turn (invocationNum == 0)
when /see-all mode is enabled for the current conversation.
Always fails open (prints `{}`) so normal turns are never blocked.
"""

import json
import sys
from pathlib import Path


def state_file_path(artifact_dir: str) -> Path:
    return Path(artifact_dir) / "scratch" / "see_all_state.json"


def build_reminder(state: dict) -> str:
    quiz_enabled = bool(state.get("quiz", False))
    level = state.get("level") or "balanced"
    overview_path = state.get("overviewPath") or "architecture-overview.md"
    parts = [
        "[see-all mode ON] Explain changes with adaptive detail: "
        "tiny edits (copy/style/typo) -> 1-2 sentences, skip diagram; "
        "logic/module changes -> focused Before/After Mermaid diff diagram (highlight added/changed/removed nodes with classDef) "
        "+ real file/function names with clickable file:// links + 1-line design trade-off + 1-line Blast Radius (affected callers & regression checks); "
        f"major architectural changes -> also update {overview_path}."
    ]
    if level == "beginner":
        parts.append(" [level=beginner] Define key concepts plainly and use a brief analogy.")
    elif level == "senior":
        parts.append(" [level=senior] Skip basics; focus on trade-offs, invariants, and edge cases.")
    if quiz_enabled:
        parts.append(" [quiz ON] End key changes with 1 brief intuition-check question tied to the diagram.")
    parts.append(" Follow the user's language.")
    return "".join(parts)


def main() -> None:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        print("{}")
        return

    # Only inject once per user turn, not before every follow-up tool call.
    if payload.get("invocationNum", 0) != 0:
        print("{}")
        return

    artifact_dir = payload.get("artifactDirectoryPath")
    conversation_id = payload.get("conversationId")
    if not artifact_dir:
        print("{}")
        return

    path = state_file_path(artifact_dir)
    if not path.is_file():
        print("{}")
        return

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        print("{}")
        return

    if isinstance(data, dict) and conversation_id and isinstance(data.get("conversations"), dict):
        conv_state = data["conversations"].get(conversation_id)
    else:
        conv_state = data

    if not isinstance(conv_state, dict) or not conv_state.get("enabled"):
        print("{}")
        return

    recorded_id = conv_state.get("conversationId")
    if recorded_id and conversation_id and recorded_id != conversation_id:
        print("{}")
        return

    result = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": build_reminder(conv_state)
                }
            }
        ]
    }
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
