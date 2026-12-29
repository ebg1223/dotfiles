---
name: council
description: Convene independent perspectives when the developer requests Council or a council score, or Project Manager escalates a consequential decision.
---

# Council

Answer one question where independent perspectives could change the decision. The developer can call Council directly. The PM convenes it on their own initiative or at the CTO's recommendation. Use it sparingly for hard-to-reverse choices, competing approaches, unresolved disagreement or persistent failures after reassessing the premise.

## One independent round

Give three fresh, read-only delegates the same neutral question, goal, constraints, options and primary evidence. Launch them in parallel without sharing prior recommendations or each other's answers. Use the models the developer named. If they named none, ask once before launching. If they named fewer than three, reuse one in a fresh session. Report coverage gaps.

Assign each a different perspective suited to the decision. Examples include failure and recovery, simplicity and maintenance, and compatibility across user roles and clients. Include this brief with each assignment.

> Evaluate the whole decision from your assigned perspective. Recommend a course of action, cite evidence, identify the strongest objection to your recommendation and name the cheapest check that could change your mind. Stay read-only. Do not delegate or post externally.

## Synthesize

Verify decisive claims. Lead with the recommendation and tradeoff, then explain agreement, disagreement and any material minority objection. Weight evidence over votes. Identify what would resolve remaining uncertainty and who owns the next decision.

Only score on request. For `council N`, tell reviewers what to assess, collect independent scores out of 10 before revealing the target, then report each model's score against N. Mark missing scores as unknown.

End after synthesis. Route authorized implementation fixes and rechecks through [Review Loop](../review-loop/SKILL.md). Council grants no merge permission.
