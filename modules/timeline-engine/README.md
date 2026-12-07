# VideoStudio AI - Timeline Engine

A standalone Python module for frame-accurate event remapping
in automated video editing workflows.

## Overview

When sections of a video are removed, visual events must
be repositioned to remain synchronized with the edited timeline.

This module calculates preserved video ranges and remaps
visual events after cuts.

## Features

- Frame-based timeline mapping
- Automatic event repositioning
- Partial and complete event removal
- Event fragmentation across cuts
- Overlapping cut validation
- Invalid event duration validation
- No external Python dependencies

## Requirements

- Python 3.10 or newer

## Quick Start

Run the functional example:

```bash
python example.py
```

## Automated Tests

```bash
python tests/test_timeline.py
```

The original test suite covers seven scenarios:

1. Fully preserved events
2. Fully removed events
3. Events split across cuts
4. Events ending at a cut boundary
5. Events starting after a cut
6. Overlapping cuts
7. Invalid event duration

## Example

A four-second video at 30 FPS contains 120 frames.

Removing the interval between seconds 1 and 2
produces a three-second timeline with 90 frames.

Visual events are automatically remapped to the
edited timeline.

## Scope and Limitations

This prototype assumes a constant frame rate and
valid source timeline metadata.

It maps timeline events but does not render video
or generate visual assets.

## Project Status

Experimental standalone component extracted from
the VideoStudio AI development project.

The complete production pipeline remains private.

## Author

Gabriel - CoiNFT
Independent AI Builder & Digital Creator

https://github.com/CoiNFT
