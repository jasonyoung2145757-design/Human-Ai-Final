# Human-Ai-Final

BridgeShift AI is a high-fidelity Streamlit prototype for an AI-powered hotel shift handoff platform. The project was designed for a class business proposal assignment, but this repository focuses on the product prototype itself: a believable, presentation-ready demo that shows how AI can improve multilingual frontline operations.

## Project Overview

Hotels rely on constant shift handoffs between housekeeping, front desk, and engineering. In real operations, important information is often passed through hallway conversations, paper notes, or group chats. That makes handoffs slow, inconsistent, and easy to lose.

BridgeShift AI proposes a simple workflow:

- a frontline worker records a short voice handoff
- AI converts the note into structured tasks and detected fields
- supervisors only review exceptions that truly need judgment
- the next shift receives a concise, actionable briefing instead of raw transcripts

This repository contains a working prototype of that workflow.

## What the Prototype Demonstrates

The Streamlit app is built to feel like an actual early-stage product demo rather than a wireframe set.

It includes four main views:

1. `Overview`
   Introduces the product concept, design direction, and demo flow.
2. `Frontline Capture`
   Simulates the worker-facing interface for recording a handoff and previewing AI-structured output.
3. `Supervisor Review`
   Shows the exception queue where only high-impact or ambiguous issues are surfaced for human review.
4. `Next Shift Briefing`
   Shows the cleaned, prioritized summary the incoming team would actually use.

## Design Goals

The prototype was intentionally designed around the human side of hospitality operations:

- low-friction input instead of long forms
- multilingual workflow assumptions
- guest-impact awareness
- cross-department coordination
- AI embedded in workflow rather than presented as a generic chatbot

Visually, the app uses a boutique hospitality aesthetic:

- warm cream backgrounds
- deep teal accents
- premium, calm layout
- hotel-inspired visual plates and branded interface styling

## Repository Structure

```text
.
├── README.md
├── bridgeshift
│   ├── app.py
│   ├── requirements.txt
│   ├── .streamlit/config.toml
│   ├── assets/
│   ├── narrative_plan.md
│   ├── proposal_outline.md
│   └── supplemental_report.md
├── outputs/
└── tmp/
```

Important files:

- `bridgeshift/app.py`
  Main Streamlit application.
- `bridgeshift/assets/`
  Prototype visuals used in the interface.
- `bridgeshift/.streamlit/config.toml`
  Theme configuration for the app.
- `bridgeshift/supplemental_report.md`
  Supporting written material for the underlying business idea.

## Running the Prototype

### Requirements

- Python 3.10+
- Streamlit

Install dependencies:

```bash
pip install -r bridgeshift/requirements.txt
```

Run the app:

```bash
streamlit run bridgeshift/app.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Demo Scenarios

The prototype comes with three built-in sample handoff scenarios:

- VIP room leak and crib request
- Missing linen and minibar restock
- Noisy AC with late-checkout overlap

These scenarios help demonstrate:

- AI task extraction
- urgency detection
- room and issue classification
- exception routing
- shift briefing generation

## Prototype Highlights

### 1. Frontline Capture

The worker-facing screen simulates a realistic hotel handoff flow:

- select department
- select spoken language
- enter or preview the voice note transcript
- attach an optional room photo
- run AI analysis

The output includes:

- detected room and issue type
- urgency classification
- routing suggestions
- task list generation
- structured summary

### 2. Supervisor Review

Instead of forcing supervisors to read every handoff, the prototype highlights only the cases that need escalation or judgment.

Supervisors can mark each issue as:

- `Approve`
- `Escalate`
- `Clarify`

This makes the AI feel operationally useful rather than noisy.

### 3. Next Shift Briefing

The incoming team sees a simplified briefing with:

- what to start with
- what to watch for
- what carries over from the previous shift
- a final action queue

This is the core product value: turning fragmented updates into something executable.

## Why This Project Matters

This prototype is built around a practical AI application, not speculative technology. It uses familiar AI capabilities such as transcription, extraction, summarization, and routing, but places them inside a workflow where they solve a real communication problem.

The result is a startup concept that is:

- creative
- feasible
- human-centered
- visually convincing for class presentation

## Notes

- The prototype is intentionally demo-oriented and uses static scenario data.
- It is meant to support product storytelling and concept validation, not production deployment.
- The proposal documents in `bridgeshift/` provide additional context for the business concept behind the interface.

## Authoring Context

This repository was assembled as part of a Human-AI class final project focused on proposing an original AI application and presenting it through a convincing prototype.
