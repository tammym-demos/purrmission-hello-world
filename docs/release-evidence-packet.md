# PTP-01 release evidence packet

**Fixture state: NOT PREPARED.** This template is not evidence that a release,
deployment, approval, scan, or attestation exists. Fill it only from verified
sources after separately authorized fixture preparation.

| Question | Finding / source |
| --- | --- |
| Repository | https://github.com/tammym-demos/purrmission-hello-world |
| Release URL, ID, tag, prerelease state | not established |
| Tagged commit URL and full SHA | not established |
| Producing workflow URL at that SHA | not established |
| Run URL, ID, attempt, actor, trigger, result, head SHA | not established |
| Actions artifact ID, URL, digest, expiration | not established |
| Release asset ID, URL, independently verified ZIP SHA-256 | not established |
| Selected revision's checks and exact results | not established |
| Issue/task, PR, reviewed diff, decision | not established |
| Current environment configuration and capture date | not established |
| Deployment-time approval/protection evidence | not established |
| Deployment record | not established |
| Attestation | not established |
| External monitoring / service outcome | not established |
| Human decision, open risk, owner | not established |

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
