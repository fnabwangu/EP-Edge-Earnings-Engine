# EP-Edge-Earnings-Engine

A minimal evidence-first earnings propagation engine in Python.

## MVP scope

- SEC-style earnings event modeling
- economic signal extraction and propagation
- bounded graph traversal with cycle protection
- historical novelty / awareness filtering
- trade candidate generation without execution

## Quick start

```bash
python -m pytest -q
```

## Core pieces

- `packages/domain/models.py` defines research objects
- `packages/propagation/engine.py` performs bounded propagation
- `packages/trading/strategy.py` creates trade candidates only when residual information is high enough
- `workflows/earnings_event.py` assembles the end-to-end event workflow

## Current status

This repository is intentionally at the MVP stage: it demonstrates the research-to-decision boundary and avoids direct brokerage execution.
