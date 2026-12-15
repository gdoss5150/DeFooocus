# DeFooocus fork architecture

The compatibility script calls the local launcher. It does not change Git history or update the checkout. The image uses repository sources and Compose maps only the loopback host port. Keep model packages and generated outputs out of build contexts. Build from a clean git archive. For future integration evaluate a user-initiated prompt export first.

## Limits

The original stack uses old dependencies. GPU execution, image builds, model integrity, CUDA compatibility and remote integrations require separate review. Tests stub the launcher before any package or model download.

## Release review

Run the checks in [CONTRIBUTING.md](../CONTRIBUTING.md) from a clean checkout. Check the intended diff, permissions, third-party terms and release notes. Keep the current release available until the new revision passes the same checks. Revert the change by a new commit if it fails. A passing check never publishes a release or changes repository access.
