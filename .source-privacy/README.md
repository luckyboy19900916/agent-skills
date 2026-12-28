# Source privacy

For every new or migrated writing clone of this trusted repository, run `python3 .source-privacy/onboard.py --install` from the intended writer account, then require `python3 .source-privacy/onboard.py` to pass before registering it for release. The onboarding check refuses unknown hooks, validates the installed policy and effective writer identity, and runs a positive and negative commit-message probe without creating a commit. Git does not transfer local hook configuration. Commit with `git private-commit -m "message"` or `python3 .source-privacy/commit.py`. Both identities are anonymous and both dates use America/Los_Angeles while preserving real instants. Noncompliant commits and outgoing history are rejected.

Checks cover staged paths and content, messages, every outgoing ref, supported archives and LFS payloads. Keep personal material and secrets outside tracked files. Hooks detect known patterns; review new content and install the guard on every writing clone. GitHub web edits and intentional hook bypass need separate controls.

Known-identifier fingerprints use HMAC-SHA-256. The private 32-byte key lives only in `~/.config/source-privacy/key` on approved host accounts and must never enter Git. A new host must receive the key through a private channel before installing these guards.

For a non-writing HEAD audit, run `python3 .source-privacy/privacy.py audit --read-only HEAD`. In a pre-push simulation, pass the normal update records to `python3 .source-privacy/privacy.py push --read-only`. This prevents implicit Git object fetches. Missing prerequisites or a nonzero exit are not approvals.

This check is one onboarding prerequisite, not permission enforcement: the release service must use a trusted validator and enforce its own Git permissions. Normal Git commit hooks do not protect stash or archive creation.

Run the installer only from reviewed source: it executes the repository-provided installer and validator as the writer. Git LFS must be available in the writer environment. If onboarding refuses unknown/global hooks, resolve the existing hook chain before installing rather than overriding it automatically.

### Agent Skills release pilot

The checked-in template has no deployment target. Only the independently
reviewed installation may pin REPO (an absolute Path) and ORIGIN (the SSH
URL). Keep deployment values out of the candidate repository.

The installed `agent-skills-release-check FULL_COMMIT_SHA` checks the exact
candidate and complete history against the current GitHub main. It uses a
separately installed validator and policy, fails closed on a changed remote
tip, and never pushes by default. The companion
`agent-skills-release FULL_COMMIT_SHA` runs the same gate and only then pushes
that exact commit to Agent Skills main, without force, tags, or recursive
submodule uploads. It verifies the final remote tip. The pilot does not
remove existing direct GitHub write access; enforcement remains limited to
publishers that use this command.

`receive_gate.py` is the receiving-side prototype for a separately controlled
Git server. Its integration test uses an ordinary Git push (not the release
wrapper) and proves rejected content never enters the receiving object store.
It is not installed on GitHub, and does not give this pilot exclusive write
access there.

The iMac pilot has a local staging repository. Use
`agent-skills-stage FULL_COMMIT_SHA` to submit a candidate. The publisher
only accepts the exact commit currently accepted by staging, then runs
its own check again before any GitHub push. Ordinary pushes to staging
trigger its receiving check; existing direct GitHub write access is unchanged.

In the iMac working clone, ordinary `git push origin main` now only delivers to
the local staging repository. `git fetch origin` still reads GitHub. Use
`agent-skills-release FULL_COMMIT_SHA` for a checked GitHub release.
