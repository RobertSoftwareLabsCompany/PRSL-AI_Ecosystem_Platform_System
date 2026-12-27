# Documentation and Specification Gap Register

## 1. Purpose

This register records what the PRSL-AI Ecosystem Platform repository specifies, what is implemented and validated, and which decisions or evidence remain outside the repository's authority. It does not claim that software components, runtime security controls, legal rights, or operational processes are implemented merely because their documentation exists.

## 2. Status definitions

| Status | Meaning |
|---|---|
| Specified — approval pending | Technical structure and evidence criteria are documented; an authorized authority must approve |
| Architecture assessment complete — deployment validation pending | Architecture-level analysis is complete; actual environment evidence and runtime tests remain |
| Policy documented — legal approval pending | Policy model and publication intent are documented; rights-holder/legal review remains |
| Partially addressed | Some requirements are documented, but specification, implementation, or validation work remains |
| Validated | The exact named test/review ran and its evidence is linked |
| Open — implementation | Inspectable implementation evidence is absent |
| Open — operational evidence | Actual ownership, deployment, monitoring, or process evidence is absent |

## 3. Documented foundations

| Area | Current state | Evidence |
|---|---|---|
| Canonical entities and relationships | Documented | [Ecosystem Architecture](../architecture/ecosystem-architecture.md) |
| Ownership and dependency direction | Documented | [Dependency Rules](../architecture/dependency-rules.md) |
| Platform responsibility areas | Cataloged; implementation not verified | [Component Catalog](../architecture/component-catalog.md) |
| Constitutional invariant | Documented | [Constitutional Principles](constitutional-principles.md) |
| ADP governance | Proposed taxonomy, lifecycle, metadata, review, and conformance model; institutional acceptance pending | [ADP Standards Governance Charter](../standards/adp-standards-governance.md) |
| Threat modeling | Platform-specific architecture threat assessment and control verification matrix documented | [Platform Threat Assessment](../security/platform-architecture-threat-assessment.md) |
| Intellectual property | Publication, permissions, contributor rights, copyright, trademark, and third-party policy documented | [IP and Publication Policy](../legal/intellectual-property-and-publication-policy.md) |
| Assurance traceability | Machine-readable status and evidence paths | [Assurance Register](assurance-register.json) |
| AI and provider independence | Proposed capability-first standard, replaceable adapter descriptor, ADR, and artifact-level tests published; institutional approval and production conformance remain open | [RSL AI-Agnostic and Provider-Agnostic Architecture Standard](../standards/provider-independence-standard.md) |

## 4. Targeted gap disposition

### G-01 — ADP standards authority

- **Priority:** Critical
- **Status:** Specified — approval pending
- **Completed work:** Defined ADP Standards governance without inventing an acronym expansion; established document classes, normative language, lifecycle, required metadata, review roles, conformance rules, change control, and Domain Registry relationship.
- **Primary artifact:** [ADP Standards Governance Charter](../standards/adp-standards-governance.md).
- **External approval only:** Confirm the expansion of ADP if one exists; identify the responsible RSL architecture authority and delegated roles; approve the charter; designate a standards steward and exception authority.
- **Closure evidence:** An explicit accepted decision with authority, approved charter version, effective date, and steward designation.
- **Do not do:** Guess the ADP expansion or treat this proposed charter as accepted.

### G-05 — Platform architecture threat assessment and security evidence

- **Priority:** High
- **Status:** Architecture assessment complete — deployment validation pending
- **Completed work:** Documented assets, system ownership, trust boundaries, threat actors, attack surfaces, threat scenarios, required control architecture, residual-risk constraints, and environment-specific evidence requirements.
- **Primary artifact:** [Platform Architecture Threat Assessment](../security/platform-architecture-threat-assessment.md).
- **Verification artifact:** [Threat Control Verification Matrix](../security/threat-control-verification-matrix.md).
- **External/environment evidence only:** Provide actual deployed products/releases, topology, data flows, provider/adapter inventory, key/authorization configuration, CI/release evidence, executed tests, named control owners, incident-response route, and authorized residual-risk decisions.
- **Closure evidence:** Reviewed deployment-specific threat model and data-flow diagrams, executed control tests, vulnerability disposition, and named risk/response ownership.
- **Do not do:** Claim penetration testing, production control deployment, or security certification from architecture documentation.

### G-09 — Intellectual property and public-repository terms

- **Priority:** High
- **Status:** Policy documented — rights-holder/legal approval pending
- **Completed work:** Documented the stated public-visible/proprietary/source-available intent; summarized current RSL-PL 1.1 permissions without changing the license; separated copyright, software/documentation, trademarks, third-party materials, and contributions; added notice files and a third-party inventory structure.
- **Primary artifact:** [Intellectual Property and Public Publication Policy](../legal/intellectual-property-and-publication-policy.md).
- **External approval only:** Verify chain of title and authority; obtain qualified legal review of RSL-PL 1.1 and public/forking terms; select contributor rights mechanism; verify trademark ownership/registration and governing law; complete third-party license compatibility review.
- **Closure evidence:** Recorded rights-holder confirmation, approved license and contributor terms, verified trademark/legal details, completed third-party inventory, and approval record.
- **Do not do:** Claim enforceability, ownership, registration, or license compatibility without evidence.

### G-10 — AI and provider independence conformance

- **Priority:** Critical
- **Status:** Local-only runtime prototype implemented; production conformance pending
- **Completed work:** Capability-first typed contracts, policy-aware resolution, immutable local adapter descriptors, deterministic offline adapter, local-only resolver, network-boundary source tests, authorization and conformance tests, and a runnable local demonstration.
- **Primary artifact:** [RSL AI-Agnostic and Provider-Agnostic Architecture Standard](../standards/provider-independence-standard.md).
- **Executable implementation:** [Local Capability Runtime Architecture](../architecture/capability-runtime.md), `src/architecture/core/`, `src/architecture/adapters/`, and `examples/local-capability.ts`.
- **Approval pending:** RSL architecture authority acceptance of the standard and ADR; assignment of the standards steward and exception authority.
- **Implementation remaining:** Persistent local registry if required by the approved lifecycle; full JSON Schema instance validation; production local AI adapters; replacement tests across independent local implementations; and deployment-specific security, privacy, and accessibility evidence.
- **Closure evidence:** Accepted standard and ADR; successful runtime and schema conformance tests; real local adapter evidence; demonstrated implementation replacement without core contract changes; reviewed portability, privacy, accessibility, and exit evidence.
- **Do not do:** Claim cloud execution, remote adapters, production readiness, deployed AI integration, automatic failover, or security certification from prototype code and tests alone.

## 5. Other gaps retained

### G-02 — Platform Core specification

- **Status:** Partially addressed — proposal published; approval and runtime implementation remain open.
- **Artifact:** [Platform Core Specification](../architecture/platform-core-specification.md).
- **Remaining:** Accept or revise the proposal, select runtime and descriptor contract, implement in the designated software repository, and validate executable behavior.

### G-03 — Domain Registry specification

- **Status:** Partially addressed — proposal and schema published; governance approval and instance conformance remain open.
- **Artifacts:** [Registry specification](../standards/domain-registry-specification.md), [JSON Schema](../standards/domain-registry.schema.json).
- **Remaining:** Approve namespace/publication rules, designate steward, populate reviewed records, and validate real instances against the approved schema.

### G-04 — Identity and authorization

- **Status:** Partially addressed — logical contract and testable requirements published; complete identity and authorization implementation remains open.
- **Artifact:** [Identity and Authorization Contract](../security/identity-and-authorization-contract.md).
- **Remaining:** Approve trust model and implement the owning-system authorization boundary. This local capability runtime consumes authorization decisions; it does not become the identity authority.

## 6. Closure discipline

Close a gap only when its stated evidence exists. Keep architecture approval, source implementation, executed tests, deployment evidence, and operational ownership as separate claims.
