# Grok Video Director

![Status](https://img.shields.io/badge/Status-Experimental-8B5CF6)
![Powered by](https://img.shields.io/badge/Powered_by-Grok-black)
![Format](https://img.shields.io/badge/Output-JSON-blue)

## Overview

Grok Video Director is an experimental component of VideoStudio AI designed to explore Grok's capabilities in intelligent audiovisual direction and structured visual planning.

The objective is to transform narration and scripts into actionable video editing instructions.

## Experimental Capabilities

- Context-aware visual planning
- Motion graphics suggestions
- Illustration prompts
- Dynamic caption suggestions
- Cinematic transition planning
- Structured JSON generation
- Narrative and visual coherence

## Proposed Workflow

```mermaid
graph TD
    A[Script or Narration] --> B[Grok]
    B --> C[Structured Visual Plan]
    C --> D[Timeline Engine]
    D --> E[Visual Composition]
    E --> F[Final Video]
```

## First Experiment

An initial experiment was conducted using Grok's web interface to generate a structured visual plan for a 15-second narration.

The resulting plan contains eight visual events, including:

- Motion graphics
- Dynamic captions
- Contextual illustrations
- Cinematic transitions

Each event includes timing information, visual descriptions, animation suggestions and narrative purpose.

[Explore the original sample plan](./sample_plan.json)

## Integration Goals

- Connect Grok-generated plans to the Timeline Engine
- Validate structured AI responses
- Map visual events to rendering components
- Explore Grok Imagine for contextual visual assets
- Evaluate automated integration through the Grok API

## Current Status

## Current Status

- [x] Initial Grok prompt experiment
- [x] Structured visual plan generated
- [x] Sample plan published
- [x] Automated JSON validation
- [x] Timeline Engine integration
- [x] GitHub Actions validation
- [ ] Visual asset generation
- [ ] Automated rendering
- [ ] Grok API integration

## Run the Prototype

```bash
python modules/grok-video-director/validate_and_map.py
```

The prototype validates Grok-generated visual events and
remaps their timing after simulated video cuts.

No external Python dependencies or API keys are required.

## Continuous Integration

[![Automated Tests](https://github.com/CoiNFT/VideoStudio-AI/actions/workflows/timeline-tests.yml/badge.svg)](https://github.com/CoiNFT/VideoStudio-AI/actions/workflows/timeline-tests.yml)


## Why Grok?

This project explores how Grok's reasoning and multimodal capabilities could support intelligent creative decisions in automated video production.

Future experiments aim to evaluate its practical performance in real-world creator workflows.

## Limitations

The current experiment uses Grok's web interface manually.

Automated API integration and end-to-end video rendering from Grok-generated plans are not yet implemented.

## Parent Project

[VideoStudio AI](../../README.md)

## Author

Gabriel - CoiNFT

Independent AI Builder & Digital Creator from Brazil.
