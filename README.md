![VideoStudio AI](./Banner%20futurista%20do%20VideoStudio%20AI.png)

# 🎬 VideoStudio AI

### Intelligent Video Production for Independent Creators

![Status](https://img.shields.io/badge/Status-Active_Prototype-8B5CF6)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?logo=ffmpeg&logoColor=white)
[![Timeline Engine Tests](https://github.com/CoiNFT/VideoStudio-AI/actions/workflows/timeline-tests.yml/badge.svg)](https://github.com/CoiNFT/VideoStudio-AI/actions/workflows/timeline-tests.yml)



## Overview

VideoStudio AI is an experimental AI-powered video production system designed to automate editing workflows and make advanced audiovisual production more accessible to independent creators.

## Current Prototype Capabilities

- Automated video editing
- Dynamic word-by-word captions
- Motion graphics and animated overlays
- Text-to-speech integration
- Audio post-processing
- Visual element tracking
- Remotion-based video composition
- FFmpeg media processing

## Production Pipeline

```mermaid
graph TD
    A[Script or Raw Footage] --> B[Content Processing]
    B --> C[Voice and Audio]
    B --> D[Dynamic Captions]
    B --> E[Motion Graphics]
    C --> F[Video Composition]
    D --> F
    E --> F
    F --> G[Final Video]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Automation and media processing |
| TypeScript | Video composition |
| Remotion | Programmatic video rendering |
| FFmpeg | Audio and video processing |
| Edge TTS | Voice generation |


## Roadmap

- [x] Initial video production prototype
- [x] Text-to-speech integration
- [x] Dynamic captions
- [x] Experimental motion graphics
- [ ] Intelligent scene planning
- [ ] Automatic visual asset selection
- [ ] Multimodal AI integration
- [ ] Grok-powered editing assistant
- [ ] Integrated creator interface

## Vision

To build a modular, intelligent and cost-efficient video production system that empowers independent creators through artificial intelligence.

## Project Status

This project is under active development.

Selected technical documentation, demonstrations and prototype modules will be published in this repository.

## Creator

**Gabriel — CoiNFT**

Independent AI Builder & Digital Creator from Brazil.

- [GitHub](https://github.com/CoiNFT)
- [YouTube](https://www.youtube.com/@coinft)

## Public Prototype Modules

### Timeline Engine

A standalone Python module for frame-accurate visual event
remapping after video cuts.

- Seven automated test scenarios
- Executable demonstration
- No external Python dependencies
- Continuous integration with GitHub Actions

[Explore the Timeline Engine](./modules/timeline-engine)

[Technical Architecture](./docs/architecture.md)

[View Automated Tests](https://github.com/CoiNFT/VideoStudio-AI/actions)

## Grok Video Director

![Grok](https://img.shields.io/badge/Grok-Experimental_Integration-black)
![Validation](https://img.shields.io/badge/Validation-Passing-22C55E)

An experimental AI-assisted video direction module that
transforms narration into structured visual editing plans
using Grok.

### Validated Capabilities

- Structured visual planning with Grok
- Context-aware illustration prompts
- Cinematic transition suggestions
- Automated JSON validation
- Frame-accurate timeline remapping
- Continuous integration with GitHub Actions

### Proof of Concept

- 8 Grok-generated visual events processed
- 7 automated timeline test scenarios passed
- Successful GitHub Actions validation
- No external Python dependencies

### Next Development Goals

- Direct Grok API integration
- Grok Imagine visual asset generation
- Intelligent audiovisual composition
- Automated rendering of AI-generated visual plans

The current prototype uses plans manually generated
through Grok's web interface.

[Explore Grok Video Director](./modules/grok-video-director)

[View Grok-generated sample plan](./modules/grok-video-director/sample_plan.json)

[View automated validation](https://github.com/CoiNFT/VideoStudio-AI/actions)
