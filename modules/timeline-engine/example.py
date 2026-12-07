"""Demonstrate timeline remapping after a video cut."""

import json
from timeline_mapper import construir_ranges, mapear_evento

FPS = 30
TOTAL_FRAMES = 120

cuts = [
    {"startSeconds": 1.0, "endSeconds": 2.0}
]

_, ranges, duration = construir_ranges(
    cuts, FPS, TOTAL_FRAMES
)

events = [
    {"id": "preserved", "startMs": 500, "endMs": 800},
    {"id": "removed", "startMs": 1100, "endMs": 1500},
    {"id": "fragmented", "startMs": 800, "endMs": 2200}
]

mapped = [
    mapear_evento(event, ranges, FPS, TOTAL_FRAMES)
    for event in events
]

assert duration == 90
assert mapped[0]["mapping"]["status"] == "mapped"
assert mapped[1]["mapping"]["status"] == "removed_by_cuts"
assert mapped[2]["mapping"]["status"] == "partially_removed_by_cuts"

result = {
    "original_frames": TOTAL_FRAMES,
    "edited_frames": duration,
    "original_duration_seconds": TOTAL_FRAMES / FPS,
    "edited_duration_seconds": duration / FPS,
    "events": mapped
}

print(json.dumps(result, indent=2))
print("\nEXAMPLE PASSED")
