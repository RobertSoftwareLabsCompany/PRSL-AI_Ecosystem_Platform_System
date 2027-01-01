# ADR-0001: RPCA Local-First Capability Architecture

- **Status:** Proposed
- **Date:** 2026-12-25
- **Decision owner:** RSL architecture authority (designation and approval pending)
- **Scope:** Robert Software Labs systems adopting the standard; initial repository scope is A PRSL-AI Ecosystem Platform

## Context

Provider independence alone is insufficient. A system may avoid vendor lock-in and still become dependent on a specific model, model family, AI technique, inference engine, or proprietary AI runtime.

Robert Software Labs requires AI-agnostic and provider-agnostic architecture with local execution. The RSL Platform Capability Architecture (RPCA) is the proposed platform-level architecture for implementing this decision; its executable implementation is maintained separately in the private platform repository. System capabilities, domain contracts, identity, policy, memory, continuity, and lifecycle must remain independent of the intelligence implementation and platform resource that supplies it. Cloud execution, remote processing, network-backed adapters, hosted services, and external service dependencies are excluded.

## Options considered

1. **Provider-specific implementation:** bind core contracts to vendor APIs or proprietary SDKs. Rejected because it creates vendor and model lock-in.
2. **One generic AI completion interface:** normalize every capability into a single prompt/completion API. Rejected because it collapses distinct capabilities and modalities into an inadequate abstraction.
3. **Capability-first local adapters:** define domain-owned capability contracts and permit deterministic, non-AI, local AI, or local hybrid implementations behind replaceable local adapters. Selected because it preserves semantic boundaries, privacy, offline operation, and implementation choice.

## Decision

**Proposed:** adopt capability-first, AI-agnostic, provider-agnostic, local-first architecture. Domain/application code depends on system-owned capability ports. Implementations are selected at an explicit local composition/resolution boundary and remain isolated behind replaceable local adapters.

Cloud, remote execution, network transports, hosted services, external provider SDKs, remote fallback, and network-based discovery are outside the architecture. Model or software acquisition is a separate, explicit lifecycle and does not grant runtime network access.

The proposed requirements and local adapter descriptor are defined in [RSL AI-Agnostic and Provider-Agnostic Architecture Standard](../../standards/provider-independence-standard.md) and [RSL Local Adapter Contract Schema](../../standards/provider-adapter-contract.schema.json).

No AI paradigm, model, model family, operating system, hardware vendor, database, programming language, runtime, or deployment topology is selected by this ADR.

## Consequences

### Positive

- Capability meaning remains stable across deterministic, non-AI, and local AI implementations.
- Model-specific names, SDKs, prompts, and payloads remain outside the core.
- Operating-system and hardware APIs remain isolated behind replaceable adapters.
- Execution remains local and does not require cloud accounts, remote services, or network availability.
- Test suites can use deterministic fakes without network access or paid inference calls.
- Data portability, privacy, consent, and removal requirements become reviewable.

### Negative / trade-offs

- Capability contracts and local adapters require design and maintenance.
- A universal abstraction cannot preserve every implementation-specific feature; feature negotiation and documented limitations are required.
- Different local implementations may vary in quality, latency, memory, compute, energy, and output behavior.
- Replacement requires compatibility, migration, and comparative tests; an adapter boundary does not guarantee identical behavior or zero-cost portability.
- Local model acquisition, storage, integrity, resource governance, and device compatibility require separate controls.

## Impact review

- **Accessibility and inclusion:** installation, setup, degraded behavior, consent, and recovery must not create avoidable barriers.
- **Privacy and data:** data minimization, explicit consent, local processing, secure storage, export, and deletion are required.
- **Security and authorization:** discovery and local registration do not grant permission; the consuming system retains authorization authority.
- **AI independence:** model names, architectures, and proprietary AI contracts are excluded from core domain interfaces.
- **Provider independence:** platform-specific dependencies are confined to local adapters.
- **Compatibility and migration:** capability contracts and adapter descriptors are versioned; breaking changes require migration guidance.

## Implementation and validation

- Publish the proposed local-first AI-agnostic and provider-agnostic standard.
- Version the local adapter descriptor schema.
- Maintain executable source, runtime tests, and build configuration only in the private platform repository.
- Add full JSON Schema instance validation and dependency/naming scans to private CI.
- Add capability contract suites, deterministic fakes, feature-negotiation tests, and adapter conformance tests in private CI.
- Demonstrate replacement of a local implementation without changes to core capability contracts.
- Do not claim runtime conformance in public documentation until authorized evidence has been reviewed and approved for publication.

## Related decisions

- [Platform Boundaries](../../architecture/platform-boundaries.md)
- [Dependency and Ownership Rules](../../architecture/dependency-rules.md)
- [Integration Contracts](../../integration/integration-contracts.md)
