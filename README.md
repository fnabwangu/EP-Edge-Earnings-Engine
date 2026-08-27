# EP-Edge-Earnings-Engine

Minimal evidence-first architecture scaffold for an earnings propagation trading research system.

## What is included

- Typed core research and trading objects
- Deterministic propagation path scoring with configurable depth decay
- Explicit execution boundary object (`OrderProposal`) with approval-first defaults
- Workflow orchestrator state machine with persisted state history
- Machine-readable `ResearchObject` artifact for downstream rendering

## Run tests

```bash
python -m unittest discover -s tests -p "test_*.py"
```