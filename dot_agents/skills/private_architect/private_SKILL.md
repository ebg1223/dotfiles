---
name: architect
description: >-
  Design an interface or resolve a consequential choice about state ownership, public contracts, concurrency, migration or recovery. Use for explicit architecture requests. Skip routine changes that follow an established pattern.
---

# Architect

1. Start from real callers and constraints. Identify the gap, the owner of each changed fact and the failure that matters. Check unknowns in code or primary sources before asking the user.
2. Sketch the smallest workable interface. Trace a caller through the data model, including retries, concurrent writers, compatibility and rollback as applicable. Use [design red flags](references/design-red-flags.md) to test the design.
3. Compare independent proposals when requested or when competing designs carry consequential tradeoffs that a second perspective can resolve. Use the architect pair in `~/.agents/reference/models.md` and the [candidate brief](references/runner-prompt.md). If independent coverage is unavailable, state the gap. Never present a second session on one family as a different family.
4. Choose the design that best meets the same constraints. Explain decisive tradeoffs and any missing evidence. Use the [rationale template](references/rationale-template.md) for a durable decision. Ask only for unresolved product, scope or permission decisions.
5. For a design request, deliver the design. When implementation is also requested, verify against the sketch. Revisit the premise if the same workaround recurs, ownership changes or evidence contradicts the design. Record consequential deviations in the existing decision record.
