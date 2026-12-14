# Feature

1. Trace the current user path, affected callers and data owner. Check missing facts directly. Use `research` for questions that need external evidence.
2. Identify the riskiest behavior and how to exercise it. Use the design criteria in `work` for unresolved choices. Ask only about material decisions the user must make.
3. Implement the smallest complete path first. Verify it on the real surface before repeating the pattern. Extend in independently verifiable steps.
4. Run the affected path yourself, plus relevant tests, typechecks and lint. If a surface is unavailable, run the remaining checks and explain the exact gap.

Report the changed behavior, important choices, verification and remaining limits. Follow the requested delivery scope.
