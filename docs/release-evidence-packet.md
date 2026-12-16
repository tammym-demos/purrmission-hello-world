# PTP-01 release evidence packet

**Fixture state: PREPARED AND TECHNICALLY VERIFIED, 2026-12-16.**
The owner requested release-fixture preparation before the audition. One manual
dispatch created the public training prerelease below. This is not a deployment,
protected-environment approval, audition acceptance, or recording authorization.

This packet was completed after release creation. The tag remains at the
released source revision; later documentation on `main` does not change it.
The archived README and packet describe the earlier, unprepared state because
they are part of that preserved source snapshot.

| Question | Finding / source |
| --- | --- |
| Repository | https://github.com/tammym-demos/purrmission-hello-world |
| Release URL, ID, tag, prerelease state | [Training v0.1.0](https://github.com/tammym-demos/purrmission-hello-world/releases/tag/v0.1.0); release ID `485240060`; tag `v0.1.0`; published prerelease, not draft; published `2026-12-16T18:05:43Z` |
| Tagged commit URL and full SHA | [2e67a39069df559bd00b949345ba20c71f4b0b1a](https://github.com/tammym-demos/purrmission-hello-world/commit/2e67a39069df559bd00b949345ba20c71f4b0b1a); actual Git tag ref resolves directly to this commit |
| Producing workflow URL at that SHA | [release.yml at the tagged commit](https://github.com/tammym-demos/purrmission-hello-world/blob/2e67a39069df559bd00b949345ba20c71f4b0b1a/.github/workflows/release.yml); global `contents: read`, release job `contents: write`; no environment reference |
| Run URL, ID, attempt, actor, trigger, result, head SHA | [Run 49867294754](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49867294754); attempt `1`; actor and triggering actor `tmcclell`; `workflow_dispatch`; `success`; head SHA equals the tagged commit above |
| Actions artifact ID, URL, digest, expiration | [Artifact 17032082232](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49867294754/artifacts/17032082232); name `hello-world-2e67a39069df559bd00b949345ba20c71f4b0b1a`; API-reported archive digest `sha256:1d20beb1dfb52b32d33bc798e0aae6436dad4f946450071ed801861f575a7df8`; expires `2027-01-15T18:05:39Z` |
| Release asset ID, URL, independently verified ZIP SHA-256 | [hello-world.zip](https://github.com/tammym-demos/purrmission-hello-world/releases/download/v0.1.0/hello-world.zip); asset ID `891755148`; 14,479 bytes; downloaded ZIP SHA-256 `bf3d40c7ca4152908ddae003ebd60712d992bb4ac524fdf2cb82c6c888a7b8c6` |
| Selected revision's checks and exact results | [Python tests](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49865489272): `success`; [Analyze (actions) and Analyze (python)](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49865489120): both `success`; [release](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49867294754/job/153667811898): `success`, including all five application tests. Required-check enforcement is not established by these results. |
| Issue/task, PR, reviewed diff, decision | Owner requested fixture preparation in the setup conversation. Source arrived through direct commits; no linked issue, PR review, or merge-approval record is established. Inspect [the source history at the tag](https://github.com/tammym-demos/purrmission-hello-world/commits/v0.1.0). |
| Current environment configuration and capture date | [Repository environments API](https://api.github.com/repos/tammym-demos/purrmission-hello-world/environments) returned `total_count: 0` on `2026-12-16`; current configuration snapshot only |
| Deployment-time approval/protection evidence | not established |
| Deployment record | not established |
| Attestation | not established |
| External monitoring / service outcome | not established |
| Human decision, open risk, owner | Owner authorized one training prerelease; `tmcclell` performed the dispatch. Fixture can supply the read-only PTP-01 navigation; no audition has started and no protected approval or production-readiness decision is established. Artifact expiry, mutable release assets, and the missing fields above remain limitations. |

## Verification performed

1. Read the actual tag ref and confirmed its SHA equals the producing run's
   head SHA, not merely the editable release notes or target-commit field.
2. Downloaded the release ZIP, [SHA256SUMS.txt](https://github.com/tammym-demos/purrmission-hello-world/releases/download/v0.1.0/SHA256SUMS.txt),
   and [evidence.json](https://github.com/tammym-demos/purrmission-hello-world/releases/download/v0.1.0/evidence.json).
   The independently calculated ZIP SHA-256 equals both recorded values.
3. Downloaded the confirmed Actions artifact without rerunning anything.
   Its ZIP, checksum file, and evidence JSON are byte-identical to the
   corresponding three release assets.
4. Compared all 14 archived source files with the actual Git tree at the tagged
   commit. The entry set, every file's bytes, and the ZIP's Git commit comment
   match. The source archive contains no subsequent evidence-packet edits.
5. Verified the run logs report five passing tests and the release API reports
   a published prerelease, not a deployment.

The Actions artifact digest describes its enclosing archive. It is not the
source ZIP digest above. The reported artifact digest was read from GitHub;
the independent byte/hash checks concern the extracted files and release ZIP.
Neither hash establishes provenance attestation, human review, enforcement,
runtime behavior, or absence of vulnerabilities.

## First-audition navigation

1. Open the Release, then its tag and commit.
2. Open the producing run and compare the full head SHA.
3. Open its artifact and the selected ZIP/checksum assets.
4. Open the workflow **at the tagged commit**, not the newer `main` tip.
5. Use this packet to construct the prompt below, retaining the missing fields.
6. Stop before submitting to Copilot. Do not dispatch or publish again.

## Bounded Copilot comparison prompt

For the first 90-second audition, construct this prompt but do not submit it.
A later submission requires separate authorization and confirmation of the
Copilot account and available credits.

```text
Review only the release evidence packet pasted below.

[PASTE COMPLETED PACKET WITH VERIFIED SOURCES]

Return a concise table: question, established/not established, source,
exact finding, limitation or contradiction.

Compare the Release tag SHA, run head SHA, exact workflow revision,
artifact/asset identity and hashes, selected checks, and retained change record.
Distinguish current environment configuration from deployment-time approval.
Keep deployment, approval, attestation, and monitoring "not established" when
no source establishes them. A digest is not a provenance attestation.

Do not browse beyond the supplied packet, modify files, run shell commands,
submit work, release, deploy, approve, dismiss, bypass, or access secrets.
If a source is unavailable or contradictory, stop and flag it for human review.
Do not invent a missing field or treat passing evidence as an all-clear.
```
