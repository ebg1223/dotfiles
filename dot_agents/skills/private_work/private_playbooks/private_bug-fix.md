# Bug fix

1. Reproduce the symptom on the affected surface. If intermittent, isolate the conditions and instrument the path. Record a concrete failure or the limit of what you could reproduce.
2. Test competing explanations against runtime evidence. Identify the mechanism and check for the same defect elsewhere in scope.
3. Fix the cause. Use the design criteria in `work` if the repair requires a new contract or ownership decision. Include the reproduction and evidence in any delegate brief.
4. Run the original reproduction again. When a regression test is practical, verify that it fails before the fix and passes after it. Cover distinct failure modes.

Report what failed, why, the remedy and the decisive before and after evidence. Flag anything still unproven.
