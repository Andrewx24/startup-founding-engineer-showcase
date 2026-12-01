# Architecture Notes

## Multi-provider orchestration

The `orchestration_example` shows the pattern of treating LLM providers as fallible dependencies:

- Ordered list of providers with different reliability profiles
- Exponential backoff on retry
- Failover to the next provider after exhausting retries
- Clear ownership of the failure-handling logic

This is the kind of production-minded decision a founding engineer makes early so the system does not fall over when a single provider has an outage.

## Document pipeline

The `document_pipeline` example owns:

- Schema for extracted fields
- Extraction logic (simulated here, real version would use an LLM or parser)
- Evaluation against labeled examples so regressions are caught

## 30 / 60 / 90 day framing

- **30 days**: Ship the first reliable orchestration path and schema. Get something in production with retries and a second provider.
- **60 days**: Add evaluation harness and basic observability. Make the failure modes explicit.
- **90 days**: Harden for the next engineer. Document trade-offs and hand off a system that does not require the original author to stay on call.
