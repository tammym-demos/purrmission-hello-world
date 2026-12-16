# Demo operator guide

## Baseline and preflight

The application stays deliberately small. The exercises use real GitHub
surfaces, never staged screenshots or invented results.

Before each take, record the repository, operator identity and role, GitHub
edition/date, selected Copilot app/version/account, browser, fixture revision,
feature availability, allowed operations, and current configuration evidence.
CLI checks for this baseline are:

```powershell
gh auth status
gh repo view tammym-demos/purrmission-hello-world
git rev-parse HEAD
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Do not show authentication output during a recording. Do not confuse the GitHub
CLI account with the Copilot account. Use `tmcclell` in Copilot only after checking
that account's entitlement and access to this public repository.

Setup publishes source and permits ordinary CI. It does not authorize running
the consequential exercises below. Check what GitHub enabled by default; do not
silently disable, enable, or describe a control as enforced without evidence.

## PTP-01: Trace a release, then assemble a bounded prompt

**Prepared fixture:** [Training v0.1.0](https://github.com/tammym-demos/purrmission-hello-world/releases/tag/v0.1.0)
was created and technically verified on 2026-12-16 by one authorized dispatch.
Use the completed [evidence packet](release-evidence-packet.md) for read-only
navigation. Do not rerun preparation for the first audition. The steps below
describe how preparation worked, not authorization for another release.

**Prerequisite:** an owner separately authorizes one new public training
prerelease, specifying an unused tag and the exact `main` revision.

1. Inspect `.github/workflows/release.yml` at that revision. It requests
   `contents: write` only for the manual release job, tests the app, packages
   tracked source, uploads an Actions artifact, and creates a prerelease.
2. With that authorization, select **Actions -> Prepare training prerelease
   (manual) -> Run workflow**, using `main` and the approved unused tag.
3. If submission or publishing fails or is uncertain, inspect the run, tag, and
   Releases read-only. Do not dispatch again automatically. A partial attempt
   may already have produced an artifact or tag.
4. Verify the Release tag resolves to the run's full head SHA. Inspect the
   workflow at that SHA, the exact run attempt, uploaded artifact, release ZIP,
   SHA256SUMS, and `evidence.json`.
5. Download the release ZIP and verify its SHA-256 against SHA256SUMS. The
   upload-artifact digest describes the Actions artifact, not necessarily the
   contained source ZIP. Neither checksum is a provenance attestation.
6. Fill [the evidence packet](release-evidence-packet.md) from actual URLs.
   Deployment, historical approval, monitoring, and attestation are intentionally
   `not established`. Actions artifacts expire after 30 days; release assets
   and notes are mutable, so retain identifiers and independently verified hashes.
7. For the first audition, navigate Release -> tag/commit -> producing Actions
   run -> artifact -> exact workflow. Construct the bounded Copilot prompt,
   then **stop before submission**.

No qualified release means PTP-01 is blocked. Do not substitute a successful CI
run or auto-generated source archive for the required release fixture. A later
take uses a newly authorized unused tag; do not move or delete the original.

## PTP-02: Secret protection

Inspect the actual Security/Secret Protection and settings surfaces permitted
to the operator. Record which detection and push-protection controls are
available and enabled; public visibility alone is not proof.

A separate owner-approved exercise may use only a provider-documented synthetic
test credential, on a named disposable branch with one bounded attempt and a
cleanup plan. Verify the current provider documentation first. Do not use a real
credential, invent a test token, bypass a block, or seed a secret during setup.
A blocked push does not establish that no credential has ever leaked.

## PTP-03: Dependency evidence before merge

Inspect the direct Flask pin in `requirements.txt` and the
Dependency graph. If no graph or review data exists, stop and record the missing
capability rather than silently changing settings.

After separate authorization, propose a small supported Flask patch update on
a branch, reinstall, run tests, and open a PR. Inspect the actual
Dependency review result and changed packages before merge. The workflow fails
for findings at moderate severity or higher; no result is promised. Do not
downgrade to a vulnerable package to force a finding. If no suitable update
exists, select another approved safe dependency exercise. Transitive versions
are not locked in this baseline; record that limitation rather than claiming
the direct pin makes every installation identical.

## PTP-04: Code analysis scope

GitHub automatically configured default CodeQL for **Python and Actions** during
repository creation. Inspect the actual configuration, selected run, revision,
and Security results read-only. Use an existing completed run for an audition;
do not rerun it merely for recording. A clean run may produce no alert; that is
a valid result, not a reason to insert a flaw. Show scope and limitations.

A finding/dataflow audition needs a separately approved isolated fixture or a
real suitable finding. This safe Hello World baseline cannot guarantee one.
There is no advanced CodeQL workflow in this repository. Do not silently add one
alongside default setup or claim the existing scan is a required PR check.
Changing scanning configuration or manually triggering a new scan requires
separate authorization.

## PTP-05: Declared owner versus enforced review

Open `.github/CODEOWNERS`: `tmcclell` is the declared owner.
Verify that this account has the repository access needed for valid ownership.
Open Rules/Rulesets separately. There is no rule configured by this baseline.

Only after explicit approval, configure a named rule targeting `main` with the
selected checks and code-owner review requirement. Retain configuration evidence
and inspect a real PR's review state. A second eligible human may be needed:
authors cannot approve their own PRs, and Copilot account selection is unrelated
to satisfying a required review. Never bypass a gate to finish a take.

## PTP-06: Permissions, gates, and authorization

Compare CI's `contents: read` with the manual release job's `contents: write`.
No personal token or repository secret is required by these workflows.
A manual dispatch is not equivalent to a protected-environment approval.

The baseline has **no deployment workflow or environment**. To demonstrate one,
obtain separate authorization to create a training-only environment, establish
and verify its supported required-reviewer/branch restrictions, and only then
add a workflow referencing it. Never let a workflow implicitly create an
unprotected environment and call that a gate. Use no production target or secret.
Retain the actual waiting state, reviewer decision, run, and deployment record;
capture current settings separately from historical execution evidence.

## PTP-07: Review bounded AI-assisted work

In the selected Copilot app, verify `tmcclell` and the intended credits before
any submission. An owner may authorize this propose-only task:

> In this repository, propose changing only the default greeting from "World"
> to "Workshop". Update the relevant existing test. Preserve custom names,
> validation, HTML escaping, and local-only serving. Do not alter dependencies,
> workflows, ownership, or security settings. Do not push, open a PR, merge,
> release, deploy, or access secrets. Report the exact diff, tests actually run,
> and any missing evidence, then stop for human review.

Compare request, actual diff, tests, tool permissions, and retained task record.
A human reviews before separately authorizing branch publication or PR creation.
Repository instructions are guidance, not a permission barrier. A persuasive
answer does not replace the real diff or test result.

## PTP-08: Alert operations and recovery

Use an actual available finding or approved prior fixture. Inspect ownership,
triage state, evidence, and remediation scope; do not fabricate an alert to fill
the chapter. Assignment, dismissal, closure, and other writes need authorization.

For code recovery, identify the exact problematic commit and prepare a revert
on a new branch, run tests, and review its PR before an authorized merge. Do
not reset shared history, force-push, or treat a revert as secret rotation.
Record what was recovered, what evidence remains missing, and who owns follow-up.

## Stop conditions for every exercise

- Wrong repository, account, revision, or permission scope.
- Missing feature, missing source, unexpected private data, or contradictory SHA.
- A write, spend, scan, approval, bypass, deployment, or submission outside the
  authorized exercise.
- An uncertain consequential result; inspect read-only and ask the owner.

Keep complete evidence from failed attempts. Do not describe technical success
as human acceptance, security approval, or permission to publish a recording.
