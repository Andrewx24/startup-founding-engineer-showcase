# Startup Founding Engineer Showcase

Public examples that demonstrate founding-engineer skills for early-stage AI startups: shipping production systems quickly, owning architecture, and making reliability-minded decisions.

## What this proves

- Ability to go from zero to a working multi-provider LLM orchestration system
- Production reliability patterns (failover, retries, schema ownership)
- Document pipeline design with evaluation
- Judgment about trade-offs under startup constraints

## Contents

- `orchestration_example/` — Multi-provider failover and retries demo
- `document_pipeline/` — Simple ingestion → extraction → evaluation example
- `ARCHITECTURE.md` — Design notes and 30/60/90 day framing

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python orchestration_example/main.py
python document_pipeline/example.py
```

## Audience

Pre-seed to Series A founders and early engineering leads evaluating founding or first/second engineers.
