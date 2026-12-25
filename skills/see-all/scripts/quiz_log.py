#!/usr/bin/env python3
"""Lightweight quiz mastery tracker for see-all-things (--quiz mode)."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def quiz_path(artifact_dir: str) -> Path:
    return Path(artifact_dir) / "scratch" / "see_all_quiz.json"


def load_store(path: Path) -> dict:
    if not path.is_file():
        return {"items": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"items": []}
    if isinstance(data, dict) and isinstance(data.get("items"), list):
        return data
    return {"items": []}


def save_store(path: Path, store: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(store, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Track quiz concepts and mastery.")
    parser.add_argument("--artifact-dir", required=True, help="Conversation artifact directory path.")
    parser.add_argument("--conversation-id", required=True, help="Current conversation ID.")
    parser.add_argument("action", choices=["add", "list", "resolve"], help="Quiz log action.")
    parser.add_argument("--topic", help="Short concept or module name.")
    parser.add_argument("--note", default="", help="Brief note on what was missed.")
    args = parser.parse_args()

    path = quiz_path(args.artifact_dir)
    store = load_store(path)
    items = store.setdefault("items", [])
    now = datetime.now(timezone.utc).isoformat()

    if args.action == "add":
        if not args.topic:
            parser.error("--topic is required for add")
        existing = next(
            (i for i in items if i.get("topic") == args.topic and i.get("conversationId") == args.conversation_id),
            None,
        )
        if existing:
            existing["note"] = args.note or existing.get("note", "")
            existing["mastered"] = False
            existing["updatedAt"] = now
        else:
            items.append(
                {
                    "conversationId": args.conversation_id,
                    "topic": args.topic,
                    "note": args.note,
                    "mastered": False,
                    "updatedAt": now,
                }
            )
        save_store(path, store)
        print(json.dumps(items, ensure_ascii=False, indent=2))
    elif args.action == "resolve":
        if not args.topic:
            parser.error("--topic is required for resolve")
        for item in items:
            if item.get("topic") == args.topic and item.get("conversationId") == args.conversation_id:
                item["mastered"] = True
                item["updatedAt"] = now
        save_store(path, store)
        print(json.dumps(items, ensure_ascii=False, indent=2))
    else:
        filtered = [i for i in items if i.get("conversationId") == args.conversation_id]
        print(json.dumps(filtered, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
