#!/usr/bin/env python3
"""Manage per-conversation state for the see-all-things plugin."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def state_path(artifact_dir: str) -> Path:
    return Path(artifact_dir) / "scratch" / "see_all_state.json"


def load_store(path: Path) -> dict:
    if not path.is_file():
        return {"conversations": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"conversations": {}}
    if isinstance(data, dict) and isinstance(data.get("conversations"), dict):
        return data
    return {"conversations": {}}


def save_store(path: Path, store: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(store, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Toggle see-all mode state for a conversation.")
    parser.add_argument("--artifact-dir", required=True, help="Conversation artifact directory path.")
    parser.add_argument("--conversation-id", required=True, help="Current conversation ID.")
    parser.add_argument(
        "action",
        choices=[
            "on",
            "off",
            "status",
            "quiz-on",
            "quiz-off",
            "set-overview",
            "set-level",
            "clear-sync",
        ],
        help="State action to perform.",
    )
    parser.add_argument("--quiz", action="store_true", help="Enable quiz mode when turning on.")
    parser.add_argument(
        "--level",
        choices=["beginner", "balanced", "senior"],
        help="Explanation perspective level.",
    )
    parser.add_argument("--overview-path", help="Path to the architecture overview artifact.")
    args = parser.parse_args()

    path = state_path(args.artifact_dir)
    store = load_store(path)
    convs = store.setdefault("conversations", {})
    entry = convs.get(args.conversation_id) or {
        "conversationId": args.conversation_id,
        "enabled": False,
        "quiz": False,
        "level": "balanced",
        "overviewPath": "",
        "touchedFiles": [],
        "needsOverviewSync": False,
    }
    entry.setdefault("level", "balanced")
    entry.setdefault("touchedFiles", [])
    entry.setdefault("needsOverviewSync", False)
    now = datetime.now(timezone.utc).isoformat()

    if args.action == "on":
        entry["enabled"] = True
        if args.quiz:
            entry["quiz"] = True
        if args.level:
            entry["level"] = args.level
        if args.overview_path:
            entry["overviewPath"] = args.overview_path
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "off":
        entry["enabled"] = False
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "quiz-on":
        entry["enabled"] = True
        entry["quiz"] = True
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "quiz-off":
        entry["quiz"] = False
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "set-level":
        if args.level:
            entry["level"] = args.level
        entry["enabled"] = True
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "set-overview":
        if args.overview_path:
            entry["overviewPath"] = args.overview_path
        entry["touchedFiles"] = []
        entry["needsOverviewSync"] = False
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)
    elif args.action == "clear-sync":
        entry["touchedFiles"] = []
        entry["needsOverviewSync"] = False
        entry["updatedAt"] = now
        convs[args.conversation_id] = entry
        save_store(path, store)

    print(json.dumps(entry, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
