"""Offline, manually annotated timeline used to explore evidence retrieval."""

import argparse
import json
from pathlib import Path
import re


DATA = Path(__file__).resolve().parent / "data" / "session.json"
STOPWORDS = {"a", "an", "and", "did", "do", "i", "in", "is", "it", "of", "on", "the", "to", "what", "where"}
SAMPLE = [
    {"seconds": 12, "note": "Removed the first screw and placed it in the blue tray."},
    {"seconds": 38, "note": "Placed the second screw beside the blue notebook."},
    {"seconds": 54, "note": "Lifted the cover and placed it on the table."},
]


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS


def search(events, query):
    """Rank notes by shared query terms; no overlap means no evidence."""
    terms = words(query)
    matches = [(len(terms & words(event["note"])), event) for event in events]
    return [event for score, event in sorted(matches, key=lambda x: (-x[0], x[1]["seconds"])) if score]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="create a sample, manually annotated session")
    query = sub.add_parser("search", help="find matching observations")
    query.add_argument("question")
    args = parser.parse_args()
    if args.command == "demo":
        if DATA.exists():
            parser.exit(1, f"{DATA} already exists; leaving it unchanged.\n")
        DATA.parent.mkdir(parents=True, exist_ok=True)
        DATA.write_text(json.dumps(SAMPLE, indent=2) + "\n", encoding="utf-8")
        print(f"Created sample session at {DATA}")
        return
    if not DATA.exists():
        parser.exit(1, "No session found. Run 'python undo.py demo' first.\n")
    events = json.loads(DATA.read_text(encoding="utf-8"))
    results = search(events, args.question)
    if not results:
        print("No matching observation. There is not enough evidence to answer.")
        return
    print("Matching observations (manual notes, not verified video evidence):")
    for event in results:
        minutes, seconds = divmod(event["seconds"], 60)
        print(f"  {minutes:02d}:{seconds:02d}  {event['note']}")


if __name__ == "__main__":
    main()
