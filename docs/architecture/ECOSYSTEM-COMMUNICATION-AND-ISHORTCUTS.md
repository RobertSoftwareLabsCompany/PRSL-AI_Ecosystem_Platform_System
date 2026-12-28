# Ecosystem Communication and iShortcuts Architecture

**Organization:** Robert Software Labs  
**Internal architectural baseline:** v.RSL_iAMR1  
**Public foundation reference:** vAFRSLI1  
**Status:** Active internal architectural direction  
**Scope:** PRSL-AI Ecosystem and integrated systems

## 1. Purpose

Define a common communication model so every ecosystem system can cooperate without competing for ownership, authority, or identity.

The ecosystem is composed of peer systems with distinct responsibilities. Equality means that no system acquires ownership of another system's internal state or authority merely because it participates in shared communication. It does not mean that all systems have identical responsibilities or permissions.

## 2. iShortcuts

iShortcuts is the transversal ecosystem mechanism responsible for:

- **Messaging:** governed delivery and routing of messages, events, requests, responses, notifications, and handoffs between authorized systems.
- **Workflow automation:** discovery, coordination, triggering, tracking, and handoff of approved workflows.
- **Capability discovery:** discovering capability descriptions, contracts, compatibility, availability, and execution requirements, then exposing that information to authorized consumers such as iRiel AI.

iShortcuts is not a standalone product, an independent peer system, or the owner of the capabilities it discovers or invokes. Its component registry remains separate as an implementation and traceability inventory.

## 3. Peer communication model

All participating systems communicate through iShortcuts using explicit, versioned contracts. The model is peer-oriented: iShortcuts provides communication and handoff services but does not become a central authority. This is a logical architecture, not a claim that every adapter or transport is already implemented.

Systems must not implement uncontrolled all-to-all coupling. Producers publish versioned contracts; consumers discover and consume only the interfaces they are authorized to use.

## 4. Responsibility and authority boundaries

| Concern | Responsible owner |
|---|---|
| Message transport, routing, delivery metadata, workflow coordination, capability discovery | iShortcuts |
| Capability semantics and execution | Capability-owning system |
| Identity and trust decisions | Identity Core / IdentityTrust |
| Policy, permission, and consent decisions | Designated owning authorities |
| iRiel intelligence routing and orchestration | Maestro Resonance within iRiel AI |
| Privacy controls and disclosure boundaries | iPrivacy / owning privacy authority |
| Technical protection | iSecurity / owning security authority |
| Accessibility and inclusion | Each system, under ecosystem-wide requirements |

**Discovery is not authorization.** A capability being listed, visible, compatible, or reachable does not grant permission to execute it.

**Handoff is not completion.** The target owner must report the result under its own result contract.

iShortcuts must not impersonate an identity authority, policy engine, consent authority, capability owner, or product-specific orchestrator.

## 5. iRiel AI boundary

iRiel AI may use iShortcuts to receive ecosystem messages, discover available capabilities, and coordinate approved workflows. iRiel retains its own Core System, authorities, personal state, and product lifecycle.

Maestro Resonance remains part of iRiel AI. iShortcuts can provide capability metadata and route an authorized handoff to the iRiel boundary; Maestro and the responsible iRiel authorities determine orchestration and authorization.

The iRiel AI Core System remains on-device. The architecture does not introduce Cloud Core, Cloud Identity, Cloud Memory, or Cloud Continuity. There is no silent remote fallback for identity, context, memory, policy, planning, routing decisions, or canonical state. External adapters, where explicitly authorized, are bounded operations and never become the Core.

iConnections remain optional and must not be prerequisites for iRiel AI's own core functions.

## 6. Contracts and traceability

Every cross-system message or workflow handoff must declare, as applicable:

- Stable message or invocation identity.
- Producer and intended consumer identities.
- Contract and schema version.
- Capability or workflow reference.
- Purpose and minimum required context.
- Authorization and consent references (not credentials).
- Correlation and causation identifiers.
- Expiry, replay, retry, idempotency, and cancellation semantics.
- Result and failure semantics.
- Audit metadata with data minimization.

The message envelope carries references and scoped data; it does not transfer ownership of the referenced capability, identity, memory, or state.

## 7. Registry composition

The current inventories are distinct:

- Presence Mode: 238 identifiers across 15 categories.
- iShortcuts: 12 separately registered components.

The combined traceability composition is **250 catalogued entries** (238 + 12). This is an aggregate reporting total, not a merged registry, not a new 16th Presence category, and not proof that all entries are implemented or production-ready. Each registry retains its own schema, lifecycle, tests, and maturity evidence.

## 8. Governance and unresolved decisions

The internal architectural identification for this repository is v.RSL_iAMR1. It is an internal traceability reference, not a user-facing Platform version. It remains distinct from the historical Architectural Foundation identifier vAFRSLI1.

Governance decisions D-01 through D-07 remain **open**. This document does not decide, close, or reinterpret them. Their authoritative descriptions and owners must remain in the governance decision register.

Changes to ownership, authority, trust, privacy, security, identity, or Core execution boundaries require explicit governance decisions. No implementation may resolve a governance conflict silently.

## 9. Conformance expectations

A conforming integration must demonstrate:

1. Versioned producer/consumer contracts.
2. No transfer of ownership or authority through message delivery.
3. Discovery separated from authorization.
4. Handoff separated from target completion.
5. Bounded context and data minimization.
6. Explicit timeout, retry, cancellation, replay, and failure behavior.
7. No all-to-all coupling or mandatory unrelated-system dependency.
8. No silent remote fallback for iRiel Core responsibilities.
9. Accessibility, inclusion, privacy, and security requirements enforced by the owning systems.
10. Traceable evidence against v.RSL_iAMR1.

A registry entry or documentation statement alone is not implementation evidence.
