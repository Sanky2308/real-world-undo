"""Ask Meta's Model API about a video selected explicitly by the user."""

import argparse
import os
from pathlib import Path
import sys


MODEL = "muse-spark-1.3"
INSTRUCTIONS = (
    "Answer using only visible evidence in this video. Give an approximate "
    "timestamp in seconds for the relevant moment, and say what you can see. "
    "If the event or object cannot be clearly identified, say so; do not guess. "
    "Timestamps are estimates and must be verified by viewing the video. "
    "Question: "
)


def analyze(client, path, question):
    """Upload one clip, request an answer, then attempt to remove the remote file."""
    with path.open("rb") as clip:
        uploaded = client.files.create(
            file=clip,
            purpose="user_data",
            extra_body={"expires_after": {"anchor": "created_at", "seconds": 3600}},
        )
    try:
        response = client.responses.create(
            model=MODEL,
            input=[{
                "type": "message", "role": "user", "content": [
                    {"type": "input_text", "text": INSTRUCTIONS + question},
                    {"type": "input_file", "file_id": uploaded.id},
                ],
            }],
            max_output_tokens=4000,
        )
        return response.output_text
    finally:
        try:
            client.files.delete(uploaded.id)
        except Exception:
            print(
                f"Could not delete uploaded file {uploaded.id}; remove it in the "
                "Meta Model API dashboard. An expiry was requested as a fallback.",
                file=sys.stderr,
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="MP4 video to upload to Meta")
    parser.add_argument("question", help="Question about the clip")
    args = parser.parse_args()
    if not args.video.is_file() or args.video.suffix.lower() != ".mp4":
        parser.error("video must be an existing MP4 file")
    if not os.environ.get("MODEL_API_KEY"):
        parser.error("MODEL_API_KEY is not set; see README for setup")
    try:
        from openai import OpenAI
    except ImportError:
        parser.error("Install dependencies first: python -m pip install -r requirements.txt")
    client = OpenAI(base_url="https://api.meta.ai/v1", api_key=os.environ["MODEL_API_KEY"])
    print("Uploading the selected video to Meta Model API for analysis. Usage charges may apply.", file=sys.stderr)
    answer = analyze(client, args.video, args.question)
    print(answer or "The model returned no answer. Try again with a clearer clip.")


if __name__ == "__main__":
    main()
