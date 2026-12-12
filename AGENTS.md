# Repository instructions

- Read `CONTRIBUTING.md`, `docs/contributing.md`, and `docs/design-system.md` before editing.
- Work branches target `develop`; only this repository's `develop` may target `master`.
  Never push directly to either long-lived branch or bypass required checks.
- Keep changes focused and preserve unrelated working-tree changes.
- Use Python 3.12+ and the standard library. Do not add dependencies without approval.
- Edit `build.py`, `home.py`, `brand.py`, or shared helpers for generated pages;
  regenerate HTML with `python3 build.py` and include the generated changes.
- Run `python3 check.py` and `git diff --check`; report exact results and skipped checks.
- Keep README and contributor documentation accurate when workflows change.
- Never execute PR-controlled code in `pull_request_target` workflows. Keep the
  branch-policy workflow metadata-only and use environment variables for event data.
- Do not weaken rulesets or branch-policy checks to make a PR pass.
- Do not commit, push, or change remote repository settings unless the user requests it.
