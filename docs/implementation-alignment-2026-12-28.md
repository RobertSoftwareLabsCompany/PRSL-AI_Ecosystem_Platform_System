# iRiel AI implementation alignment — 2026-12-28

Every iRiel AI update is reflected here and in the public repository, so
performance can be tracked and no gaps stay pending. Planned capabilities
are engineering commitments: our duty is to make them real, not to document
them as unimplemented.

## Contextual iApps (2026-12-28)

- All iApps share one on-device context: moment of day, language/culture
  chosen by the person, open/due-soon/overdue records, per-iApp counts.
- Records relate across iApps by shared words and same day.
- Lists order by relevance: overdue, due soon, recent; done last.
- Context never reads memory without permission, never suggests questions,
  and never authorizes execution by itself. Recognition is intelligence;
  execution needs the person, orchestrated by iRiel AI through Maestro
  Resonance and iShortcuts in conversation.
- iRiel AI commit: a8dbcf8cd774e90405adea42af0d5aaa7a449af0 (153 tests).
