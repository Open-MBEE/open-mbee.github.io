# Branch workflow and administrator setup

Use work branch → `develop` → `master`. This repository retains `master` as its
production branch and GitHub Pages source at `/`, with domain `www.openmbee.org`.
No rename to `main` or Pages branch migration is needed. `develop` was created
from `master` on December 12, 2026.

## Rollout

Ruleset files are templates; committing them does not activate server-side
protection. Activation requires administrator access. The account used to prepare
these files had maintain access, not admin access.

1. Review and merge workflow changes into `develop`, then release them through an
   approved `develop` → `master` PR before enabling required checks. Do not push
   directly to either branch. This installs the trusted branch-policy workflow
   on the release branch before protection is activated.
2. Keep the existing `develop` branch; do not recreate or reset it. If `master`
   has commits missing from `develop`, synchronize them through a PR into
   `develop`. Keep merge commits enabled and disable automatic deletion of head
   branches so release merges retain `develop`.
3. Before testing, have an administrator verify that an applicable Actions event
   policy explicitly allows `pull_request_target` for this repository's
   `.github/workflows/branch-policy.yml` workflow. GitHub's default policy can
   block that event in public repositories; inspect Settings → Actions → Policies
   and any applicable organization policies. See [GitHub's event policy
   documentation](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target#default-policy-for-pull_request_target).
   Keep this exception scoped to the metadata-only workflow. It uses trusted
   base-branch code, requests only read access, and never checks out or executes
   PR code. Website checks continue to use `pull_request`.
   Open a work PR to `develop` and confirm `check` passes. Open a release PR from
   `develop` to `master` and confirm both `check` and `branch-policy` pass on the
   current PR before importing the rulesets. If `branch-policy` is missing or
   blocked, stop and resolve the event policy first; do not activate the required
   check or remove it from the ruleset to work around the failure.
4. An administrator imports `.github/rulesets/develop.json` and
   `.github/rulesets/master.json` in Settings → Rules → Rulesets, or creates them
   through the REST API below. Confirm both are active and have no bypass actors.
   Check required check names against actual runs; the templates bind them to
   the GitHub Actions app. If an earlier main-targeting template was imported,
   update that ruleset to target `refs/heads/master` instead of creating a duplicate.
5. Verify direct pushes, force pushes and deletions are blocked for both branches;
   use GitHub's rules inspection rather than destructive trial pushes. Verify a
   feature → master PR and a fork develop → master PR fail `branch-policy`, while
   same-repository develop → master passes. Close verification PRs when finished.
6. Retarget existing feature PRs to `develop`. Keep local `master` tracking
   `origin/master`. Preserve local changes before switching branches.

For administrators using the authenticated GitHub CLI (create once; inspect
existing rulesets before running to avoid duplicates):

```sh
gh auth status
gh api repos/Open-MBEE/open-mbee.github.io/rulesets
gh api --method POST repos/Open-MBEE/open-mbee.github.io/rulesets --input .github/rulesets/develop.json
gh api --method POST repos/Open-MBEE/open-mbee.github.io/rulesets --input .github/rulesets/master.json
```

## Enforcement and maintenance

The templates require PRs, one approval, resolved threads and up-to-date website
checks; they block deletion and force pushes. The master ruleset also requires
`branch-policy` to enforce the source repository and branch. Branch names alone
are not an identity check. Docs and AGENTS.md guide contributors; active server
rulesets are what block merges and pushes.

Review workflow changes carefully: required check names are not an immutable
security boundary against collaborators who can change workflows. Organization
rulesets with centrally managed required workflows can provide stronger control
if needed. No administrator bypass is configured in these templates.

All changes, including urgent fixes, go through `develop`. Merge release PRs
with a merge commit rather than squash or rebase so `develop` remains an ancestor
of `master`. Before the next release, bring any missing `master` commits back
into `develop` through a PR so the strict up-to-date check can pass.
