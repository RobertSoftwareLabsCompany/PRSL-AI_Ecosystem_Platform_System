# Local Capability Runtime Architecture

- **Architecture:** RSL Platform Capability Architecture (RPCA)
- **Platform placement:** PRSL-AI Ecosystem Platform
- **Runtime profile:** Local-only / offline-capable
- **Implementation:** TypeScript prototype
- **Status:** Executable prototype; production conformance pending

## Purpose

Provide a platform-owned, capability-first execution boundary for approved PRSL-AI platform capabilities. The runtime executes registered implementations in the local process. It has no cloud client, remote adapter, network transport, hosted dependency, or remote execution path.

This runtime is a shared platform foundation. It does not absorb the identity, personal state, memory, policy authority, or lifecycle of independent products such as iRiel AI or Agent PRSL-AI.

## Runtime dependency direction

```text
Consuming system
      |
      v
System-owned capability contract
      |
      v
Consuming-system authorization
      |
      v
Local Capability Resolver / in-process registry
      |
      v
Local adapter interface
      |
      +--> Deterministic implementation
      +--> Non-AI implementation
      +--> Local AI implementation
      +--> Local hybrid implementation
```

Every adapter descriptor MUST declare schema version `1.2.0` and `locality: "local"`; the resolver validates both at registration. Remote and hybrid-network execution are not valid adapter modes. A hybrid implementation may combine local deterministic and local AI components, but it must remain entirely on-device or on the local host.

## Executable components

| Component | Source | Responsibility |
|---|---|---|
| Capability contracts | `src/architecture/core/contracts.ts` | Typed capability identity, versions, input/output validation, execution profile, authorization context, local adapter descriptors, and normalized failures |
| Local resolver and registry | `src/architecture/core/resolver.ts` | Snapshots definitions and adapters, rejects invalid/non-local descriptors, validates invocations, enforces authorization and consent, selects a compatible local implementation, and validates output |
| Replaceable adapter port | `CapabilityAdapter<TInput, TOutput>` | Keeps local implementation details behind a stable typed boundary |
| Runtime descriptor schema | `docs/standards/provider-adapter-contract.schema.json` | JSON Schema 1.2.0 mirrors the typed runtime descriptor and permits only `locality: "local"` |
| Deterministic local adapter | `src/architecture/adapters/deterministic-text-summary.ts` | Provides a reproducible local implementation with no network dependency |
| Runtime boundary tests | `tests/runtime/architecture-boundaries.test.ts` | Rejects network imports and common network APIs in adapter source and external imports in Core/adapters |
| Resolver tests | `tests/runtime/resolver.test.ts` | Verifies local execution, authorization denial, consent, invalid input/output, version mismatch, cancellation, immutable snapshots, duplicate IDs, malformed descriptors, and rejection of remote/hybrid descriptors |
| Adapter conformance tests | `tests/runtime/adapter-conformance.test.ts` | Exercises the same contract for a local AI-classified test double; it does not claim a real model is integrated |

The resolver owns an immutable in-memory registry snapshot for its lifetime. Registry discovery is descriptive only; it does not grant authorization. Registration is limited to adapters explicitly supplied by trusted local composition code. No dynamic module download or remote adapter discovery is supported.

## Local execution invariants

1. All registered adapters MUST declare local execution.
2. Remote and hybrid-network adapter descriptors MUST be rejected at registration.
3. Core contracts MUST NOT expose network permission or remote-processing permission fields.
4. Capability execution MUST NOT call cloud APIs or external network services.
5. Adapter source MUST NOT import network clients or invoke common network APIs.
6. No cloud account, remote identity provider, hosted database, or internet connection is required to construct or execute the runtime.
7. Authorization is evaluated by the consuming system before execution; discovery and registration never authorize invocation.
8. Restricted data is processed only by the local implementation selected under the consuming system's policy.
9. Input and output are validated against the capability-owned contract.
10. Cancellation is cooperative and adapters must honor the supplied `AbortSignal`.

## Run locally

Requires Node.js 20 or newer. Dependencies are development-only and are installed from the repository lock/configuration; runtime execution does not require an internet connection after the development dependencies are present.

```bash
npm install --ignore-scripts --no-audit --no-fund
npm run typecheck
npm test
npm run demo
```

The demo executes `text.summarization` through the deterministic local adapter and prints a normalized result.

## Security boundary and limitations

The source-level boundary tests prevent common accidental network dependencies; they are not a complete sandbox and cannot prove that arbitrary malicious JavaScript is unable to access operating-system networking. Only trusted, reviewed, locally packaged adapters may be registered. A deployment requiring a hard no-network guarantee MUST additionally enforce operating-system or process-level network denial. The runtime itself does not create that OS sandbox.

This is an executable repository prototype, not a production service or a security certification. It does not include persistent cross-process registry storage, dynamic plugin installation, credential retrieval, automatic fallback, retries, circuit breakers, or a production local AI engine. No production AI adapter is included. The AI conformance test uses a local test double only.

Production adoption requires approved contracts, full schema validation, real adapter conformance, platform-specific security/privacy/accessibility evidence, and validation in each target runtime.
