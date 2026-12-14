# T3 dispatch

Follow the current host instructions for available providers, capabilities, isolation, cancellation, links and watches. Use `~/.agents/reference/models.md` for role selection and settings.

- For delegated tasks with a request ID, include the task and round. Record identifiers needed to resume a pending task in its existing record.
- For a separate checkout, make sure the base commit contains the worker's dependencies. Use a shared checkout only for read-only or strictly disjoint work.
- For a new review round, use a fresh reviewer with the original scope, later decisions and prior findings. Stop superseded work before replacing it.
- Match incoming check results to the reviewed head. In a stack, track the PR whose result controls the next step.
