import {
  DeterministicTextSummaryAdapter,
  textSummaryDefinition,
} from "../src/architecture/adapters/deterministic-text-summary.js";
import { CapabilityResolver } from "../src/architecture/core/resolver.js";

const runtime = new CapabilityResolver(
  [textSummaryDefinition],
  [new DeterministicTextSummaryAdapter()],
);

const result = await runtime.execute({
  requestId: "local-demo-001",
  capabilityId: textSummaryDefinition.id,
  contractVersion: textSummaryDefinition.contractVersion,
  input: {
    text: "The capability runtime executes locally. It does not require a cloud service.",
  },
  profile: {
    requiredFeatures: {
      modalities: ["text"],
      structuredOutput: true,
    },
    allowedImplementationKinds: ["deterministic"],
  },
  authorization: {
    decision: "allow",
    purpose: "local runtime demonstration",
    consentGranted: true,
    dataClassification: "internal",
  },
});

process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
