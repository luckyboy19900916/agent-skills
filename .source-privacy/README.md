# Source privacy

After every fresh clone run `python3 .source-privacy/install.py`. Git does not transfer local hook configuration. Commit with `git private-commit -m "message"` or `python3 .source-privacy/commit.py`. Both identities are anonymous and both dates use America/Los_Angeles while preserving real instants. Noncompliant commits and outgoing history are rejected.

Checks cover staged paths and content, messages, every outgoing ref, supported archives and LFS payloads. Keep personal material and secrets outside tracked files. Hooks detect known patterns; review new content and install the guard on every writing clone. GitHub web edits and intentional hook bypass need separate controls.

Known-identifier fingerprints use HMAC-SHA-256. The private 32-byte key lives only in `~/.config/source-privacy/key` on approved host accounts and must never enter Git. A new host must receive the key through a private channel before installing these guards.
