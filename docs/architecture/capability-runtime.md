# RPCA Capability Architecture

- **Architecture:** RSL Platform Capability Architecture (RPCA)
- **Platform placement:** A PRSL-AI Ecosystem Platform
- **Public document status:** Proposed architecture and publication boundary
- **Executable implementation:** Maintained in the private platform repository; not included here
- **Production conformance:** Not claimed

## Purpose

RPCA defines a platform-owned, capability-first architecture for selecting replaceable implementations behind stable system-owned contracts. It establishes boundaries between capability meaning, implementation technology, execution locality, and the authority of the consuming system.

This public document describes architecture only. Runtime source code, private adapters, runtime tests, executable examples, dependency manifests, build configuration, and implementation-specific security details are not published in this repository.

RPCA does not absorb the identity, personal state, memory, policy authority, consent authority, or lifecycle of independent products such as iRiel AI or Agent PRSL-AI. The consuming system remains responsible for authorization, purpose limitation, data classification, consent, and the decision to permit any data processing.

## Architectural dependency direction

```text
Consuming system
      |
      v
System-owned capability contract
      |
      v
Consuming-system policy and authorization
      |
      v
Capability resolution boundary
      |
      v
Replaceable implementation adapter
      |
      +--> Deterministic implementation
      +--> Non-AI implementation
      +--> Local AI implementation
      +--> Local hybrid implementation (local components only)
```

Discovery, registration, or availability never grants permission to execute. An implementation cannot authorize itself or expand the consuming system's permissions.

## Capability and modality model

A capability contract is expected to define:

- Stable capability identifier and contract version.
- Input/output schemas and bounded payload sizes.
- Required modality and optional features.
- Data classification and purpose constraints.
- Locality and resource constraints.
- Timeout, cancellation, and normalized failure semantics.
- Compatibility, deprecation, and migration policy.

The architecture can describe modality classes such as text, image, audio, video, and structured data. These are vocabulary and negotiation dimensions, not claims that a working adapter exists. Each modality and feature requires its own implementation, tests, and conformance evidence.

| Modality / feature | Public architectural status |
|---|---|
| Text | Defined as a contract modality; implementation status is not evidenced by this public repository |
| Image | Contract vocabulary only; implementation not claimed |
| Audio | Contract vocabulary only; implementation not claimed |
| Video | Contract vocabulary only; implementation not claimed |
| Structured data | Contract vocabulary only; implementation not claimed |
| Streaming, cancellation, structured output, tool invocation | Negotiated features; support must be verified per adapter |

## Locality and provider independence

The proposed local-first profile keeps execution independent of external providers and network availability. Software/model acquisition is a separate lifecycle from inference and requires its own integrity, provenance, licensing, storage, and authorization controls. Permission to acquire an artifact does not authorize remote processing.

A local execution label alone is not proof of privacy or security. Storage, process isolation, update channels, telemetry, artifact integrity, and operating-system enforcement require separate controls. Source-level checks are not a complete sandbox.

## Security and human-control invariants

1. The consuming system retains authority over identity, authorization, consent, data access, retention, export, deletion, and disclosure.
2. Discovery and registration are descriptive operations, not authorization.
3. Data is minimized to the documented purpose.
4. Model output and adapter output are untrusted until validated by the consuming system.
5. No implementation may silently fall back to remote processing.
6. Optional AI must not become a prerequisite for essential accessible functionality.
7. Accessibility and inclusion must be assessed across setup, consent, status, errors, degraded behavior, and recovery.
8. Personal identity, memory, and continuity remain owned by the product that defines them.

## Publication and evidence policy

The private platform repository is the source for executable implementation and runtime validation. This public repository is limited to approved architecture, specifications, standards, schemas, and decision records.

A public claim that a capability is implemented requires reviewable evidence explicitly approved for publication. A schema entry, directory name, architecture diagram, proposed standard, or documentation-validation pass is not runtime conformance evidence.

## Current non-claims

This document does not claim:

- A production capability resolver or orchestration runtime.
- A production AI engine or a working adapter for every listed modality.
- Persistent registry storage or dynamic adapter installation.
- An operating-system network sandbox.
- Automatic fallback, retries, or circuit breakers.
- Production security, privacy, accessibility, or inclusion certification.
- Institutional approval of this proposed architecture.
