# Contributing

## Branch workflow

Use `feature/*`, `fix/*`, or `docs/*` branches based on `develop`. Open work PRs
against `develop`, including urgent fixes. Release through a PR from this
repository's `develop` branch into `main`. Do not push directly to either
long-lived branch, force-push them, or delete them.

Both branches require one approving review, resolved review conversations and
passing website checks with the branch up to date. New commits dismiss stale
approvals. `main` additionally requires the `branch-policy` check. A fork branch
named `develop` is not an accepted release source. Use merge commits for release
PRs so subsequent releases preserve shared ancestry; keep `develop` after merging.
Do not enable automatic deletion of the release source branch.

Until the administrator completes [workflow setup](docs/branch-workflow.md),
`master` remains the deployed branch and these protections are not yet active.

## Edit and verify

Follow [website editing guidance](docs/contributing.md) and the
[design system](docs/design-system.md). Use Python 3.12 or newer; no dependencies
need installation. Edit generator sources and include regenerated HTML.

```sh
python3 build.py
python3 check.py
git diff --check
```

In your PR, explain the change, link relevant issues, and record exact checks and
any skipped checks. For visible changes, check narrow screens and keyboard
navigation. Keep changes focused and preserve unrelated work.
