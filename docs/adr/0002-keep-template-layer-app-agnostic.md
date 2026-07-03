# Keep the inherited template layer (`src/workflow/`) app-agnostic

`src/workflow/` is vendored from the OpenMS streamlit-template and is merged from
the `template/main` remote periodically. App-specific behaviour must **not** be
added to those files; it lives in the app layer (`src/Workflow.py`, `content/`,
`src/*.py`). Otherwise every template sync produces conflicts and the shared
framework accumulates one app's concerns.

Concretely: report-generation preconditions such as "is `Rscript` present?" are
guarded in `Workflow.execution()` (app layer, with an app-appropriate "install R
/ use Docker" message), **not** in `CommandExecutor.run_command()`. A `try/except`
that caught a missing executable and logged a PTXQC/R-specific message was removed
from `CommandExecutor.py` for this reason — it was both redundant with the
`execution()` guard and a source of divergence from `template/main`.

## Consequences

- Precondition checks and user-facing error messages belong in the app layer.
- Changes under `src/workflow/` should be limited to what can be upstreamed to the
  template; keep these files diff-clean against `template/main` where possible.
