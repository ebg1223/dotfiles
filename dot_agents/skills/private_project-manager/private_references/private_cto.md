# CTO reviews

Use the [CTO model](../../../reference/models.md) for every review. The project manager owns follow-through. Count a review only when the independent CTO returns findings.

## Automatic check-ins

For complex or multi-stage projects, dispatch the first review now. Use the host's native scheduler to run the following prompt every 30 minutes while active. Fill in the project and brief location once.

> Review [project] automatically using [CTO brief]. If the project has paused or ended, disable this schedule. If a CTO review is in flight, skip this tick. Otherwise dispatch a fresh read-only CTO with the latest project evidence, then record the response and any course correction. Leave the existing schedule in place.

In T3, use `schedule_task` with `bindToCurrentThread: true` and `schedule: {"type":"interval","everyMs":1800000}`. The scheduled turn calls `delegate_task` with the CTO target. Save the schedule ID, verify it is enabled and report the next run. Update the same schedule on resume. Disable it on pause, cancellation or completion.

Check that reviews actually return. Investigate missed runs and repair the schedule. If scheduling is unavailable, disclose the gap and initiate reviews at milestones yourself. If the CTO is unavailable, report the missing review. A self-check cannot authorize a merge.

## Review brief

Ensure reviews cover the approach, first working result and final outcome. Bring the review forward if scope grows or successive fixes create new exceptions, move the failure elsewhere or require repeated reinterpretation of the goal. A current review can cover a milestone. For a simple fix needing only merge approval, run one final review without a recurring schedule.

Send the original request, current definition of done, plan and evidence. Include a short history of what each recent fix or clarification resolved and what surfaced next.

Give the CTO the absolute path to the [standing brief](cto-reviewer.md), or inline it if inaccessible. For merge approval, include the exact revision and verification results.

Weigh the findings before dependent work proceeds. Record the decision and why. Tell the developer about consequential changes.
