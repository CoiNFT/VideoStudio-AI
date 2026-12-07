"""Validate Grok visual plans and remap events after video cuts."""

import json
import sys
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent

sys.path.insert(0, str(BASE.parent / "timeline-engine"))

from timeline_mapper import construir_ranges, mapear_evento

FPS = 30
DURATION_MS = 15000
TOTAL_FRAMES = 450

ALLOWED_TYPES = {
    "motion_graphic",
    "dynamic_caption",
    "transition",
    "illustration",
    "cinematic_illustration",
}


def validate_plan(events):
    if not isinstance(events, list) or not events:
        raise ValueError("Expected a non-empty event list.")

    ids = set()

    for event in events:
        if not isinstance(event, dict):
            raise ValueError("Each event must be an object.")

        for field in (
            "id", "type", "description",
            "visualPrompt", "animation", "purpose"
        ):
            value = event.get(field)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Invalid field: {field}")

        event_id = event["id"]

        if event_id in ids:
            raise ValueError(f"Duplicate event ID: {event_id}")

        ids.add(event_id)

        if event["type"] not in ALLOWED_TYPES:
            raise ValueError(f"Unsupported type: {event['type']}")

        start = event.get("startMs")
        end = event.get("endMs")

        for value in (start, end):
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
            ):
                raise ValueError(f"Invalid timing: {event_id}")

        if not 0 <= start < end <= DURATION_MS:
            raise ValueError(f"Invalid event range: {event_id}")

    return events


def main():
    source = BASE / "sample_plan.json"

    events = validate_plan(
        json.loads(source.read_text(encoding="utf-8-sig"))
    )

    print(f"VALIDATED: {len(events)} visual events")

    # Simulated edit: remove one second of source footage.
    cuts = [
        {"startSeconds": 5.0, "endSeconds": 6.0}
    ]

    _, ranges, edited_frames = construir_ranges(
        cuts, FPS, TOTAL_FRAMES
    )

    mapped = [
        mapear_evento(event, ranges, FPS, TOTAL_FRAMES)
        for event in events
    ]

    result = {
        "provider": "Grok",
        "integration": "manual_web_experiment",
        "fps": FPS,
        "original_duration_seconds": TOTAL_FRAMES / FPS,
        "edited_duration_seconds": edited_frames / FPS,
        "simulated_cuts": cuts,
        "events": mapped,
    }

    print(json.dumps(result, indent=2, ensure_ascii=True))

    print("\n===== INTEGRATION SUMMARY =====")

    for event in mapped:
        print(event["id"], event["mapping"]["status"])

    print(f"Original frames: {TOTAL_FRAMES}")
    print(f"Edited frames: {edited_frames}")
    print("GROK VISUAL PLAN PROCESSED SUCCESSFULLY")


if __name__ == "__main__":
    main()
