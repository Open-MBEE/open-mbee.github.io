# Branch workflow and administrator setup

Target workflow: work branch → `develop` → `main`. `main` is the intended production
GitHub Pages source. The repository currently deploys `master`; `develop` was
created from `master` on December 12, 2026. Adding these files does not rename
branches or activate server-side protection.

## Rollout

An administrator must complete the following in order. The authenticated account
used to prepare these files had maintain access, not admin access.

1. Review and merge the workflow PR into `develop`, then release it through an
   approved `develop` → `master` PR before enabling required checks. Do not push
   directly to either branch. This installs the trusted branch-policy workflow
   on the release branch before protection is activated.
2. Rename the default branch from `master` to `main` in GitHub settings. Verify
   the default branch is `main`, update open PR targets and external automation,
   and update GitHub Pages to deploy `main` at `/`. Preserve `www.openmbee.org`.
   Verify the published site before continuing.
3. Keep the existing `develop` branch; do not recreate or reset it. If `main` has
   commits missing from `develop`, synchronize them through a PR into `develop`.
   Keep merge commits enabled and disable automatic deletion of head branches
   so release merges retain `develop`.
4. Open a work PR to `develop` and confirm the `check` job runs. Open a release PR
   from `develop` to `main` and confirm `check` and `branch-policy` run. The latter
   uses trusted base-branch workflow code and never checks out PR code.
5. Import `.github/rulesets/develop.json` and `.github/rulesets/main.json` in
   Settings → Rules → Rulesets, or create them through the REST API below.
   Confirm both are active and have no bypass actors. Check the required check
   names against actual runs; the templates bind them to the GitHub Actions app.
6. Verify direct pushes, force pushes and deletions are blocked for both branches;
   use GitHub's rules inspection rather than destructive trial pushes. Verify a
   feature → main PR and a fork develop → main PR fail `branch-policy`, while
   same-repository develop → main passes. Close verification PRs when finished.
7. Retarget existing feature PRs to `develop`. Contributors should fetch, rename
   local `master` to `main` where appropriate and update its upstream to
   `origin/main`; preserve any local changes first.

For administrators using the authenticated GitHub CLI (create once; inspect
existing rulesets before running to avoid duplicates):

```sh
gh auth status
gh api repos/Open-MBEE/open-mbee.github.io/rulesets
gh api --method POST repos/Open-MBEE/open-mbee.github.io/rulesets --input .github/rulesets/develop.json
gh api --method POST repos/Open-MBEE/open-mbee.github.io/rulesets --input .github/rulesets/main.json
```

## Enforcement and maintenance

The rulesets require PRs, one approval, resolved threads and up-to-date website
checks; they block deletion and force pushes. The main ruleset also requires
`branch-policy` to enforce the source repository and branch. Branch names alone
are not an identity check. Docs and AGENTS.md guide contributors; the active
server rulesets are what block merges and pushes.

Review workflow changes carefully: required check names are not an immutable
security boundary against collaborators who can change workflows. Organization
rulesets with centrally managed required workflows can provide stronger control
if needed. No administrator bypass is configured in these templates.

All changes, including urgent fixes, go through `develop`. Merge release PRs
with a merge commit rather than squash or rebase so `develop` remains an ancestor
of `main`. Before the next release, bring any missing `main` commits back into
`develop` through a PR so the strict up-to-date check can pass. The legacy `master` push trigger and policy guard are retained during
migration and can be removed after the rename and deployment are verified.
