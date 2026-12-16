# Purrmission Hello World

A tiny Python/Flask app for **Purrmission to Proceed**: learn to distinguish
evidence, enforcement, approval, and open risk without a complicated application.

Training repository: https://github.com/tammym-demos/purrmission-hello-world

## Run locally

Use Python 3.13. In PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000. Enter a name, or visit
http://127.0.0.1:5000/?name=Purrmission. Stop with Ctrl+C.
On macOS/Linux, use `python3` to create the environment and
`.venv/bin/python` for subsequent commands.

The development server binds only to loopback with debug disabled. This is not
a production deployment. There is no database, login, cloud resource, or secret.
Names must contain 1-80 characters after trimming; HTML is escaped by Jinja.

## Test

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

`requirements.txt` pins the direct Flask dependency. Transitive dependencies are
resolved at installation time, not locked by this starter. A fully resolved,
reviewed lock is a possible supply-chain follow-up exercise. To update Flask,
review the supported release, change its pin, reinstall, and rerun tests.
Do not treat a passing dependency check as a claim that every package is safe.

## Workshop map

See [the demo guide](docs/demo-guide.md) for all eight exercises and stop
conditions, and [the evidence packet](docs/release-evidence-packet.md) for the
first audition.

| Topic | Starting surface | Baseline boundary |
| --- | --- | --- |
| PTP-01 Release evidence | Verified `v0.1.0` prerelease, then Releases/Actions | Training fixture only; no deployment or protected approval |
| PTP-02 Secret protection | Repository security settings | No secret fixture or bypass included |
| PTP-03 Supply chain | Pinned requirements and PR dependency review | No intentionally vulnerable dependency |
| PTP-04 Code security | GitHub default CodeQL setup and real run results | No seeded vulnerability or guaranteed alert |
| PTP-05 Ownership and policy | CODEOWNERS and repository rules | Owner declaration is not enforcement |
| PTP-06 Workflow and environment gates | Workflow permissions and environment exercise | No deployment or environment configured |
| PTP-07 AI-assisted changes | Scoped greeting task, tests, PR review | No Copilot job submitted by setup |
| PTP-08 Operations and recovery | Actual findings, records, revert plan | No incident or recovery fabricated |

CI runs on pushes to `main` and on pull requests. Dependency review runs on pull
requests and depends on dependency graph availability. The release workflow is
manual. GitHub automatically configured default CodeQL scanning for Python and
Actions when this repository was created; there is no duplicate advanced CodeQL
workflow. Authored workflow actions are pinned to immutable commit SHAs; comments
identify the major or release resolved at setup time, not an automatic update.

Security-feature availability, Actions policy, rulesets, required reviewers,
and licensing must be verified in the actual organization. Repository creation
does not establish any of those controls. No organization or repository security
setting, required check, environment gate, or branch protection is configured by
these files.

### Verified setup snapshot: 2026-12-16

- [Initial CI](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49865118170):
  all five application tests passed on source commit `17c1581`.
- [Initial default CodeQL run](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49865122541):
  Python and Actions analysis jobs completed successfully. Completion alone is
  not a claim that the system is secure or that a merge gate exists.
- GitHub's repository API reported secret scanning and push protection enabled.
  These were inherited defaults, not settings changed by this setup. Recheck
  current settings before any demo; no synthetic-secret test has been performed.
- Local Python syntax and workflow checks passed. Local Flask installation was
  blocked by TLS handshake failures at `files.pythonhosted.org`; local app
  execution was not verified. An isolated `.venv` was prepared but still needs
  the documented dependency installation when package access is available.
- The separately authorized [training prerelease v0.1.0](https://github.com/tammym-demos/purrmission-hello-world/releases/tag/v0.1.0)
  was created from `2e67a39069df559bd00b949345ba20c71f4b0b1a` by
  [release run 49867294754, attempt 1](https://github.com/tammym-demos/purrmission-hello-world/actions/runs/49867294754).
  Its tag/run SHA, downloaded ZIP checksum, all 14 archived source files, and
  identical Actions-artifact/release contents were verified. See the completed
  [evidence packet](docs/release-evidence-packet.md).
- No deployment, environment, protected approval, ruleset, PR fixture, or
  Copilot submission was created. The first audition has not started.

## Accounts and scope

- Source commit author: `TammyMcClellan_mfmse`.
- Intended repository publication account and code owner: `tmcclell`.
  The Enterprise Managed User account cannot create this external-org repository.
- Intended Copilot account: `tmcclell`; verify the active account and entitlement
  in the selected Copilot app before use. Git author metadata and GitHub CLI
  login do not select Copilot billing or credits.
- Public content must remain sanitized. Do not record tokens, account menus,
  private URLs, unrelated files, or secret values.
- A new release, synthetic-secret test, security-setting change, approval,
  bypass, merge, deployment, or Copilot submission requires its own bounded
  owner authorization. Do not retry an uncertain consequential operation.
