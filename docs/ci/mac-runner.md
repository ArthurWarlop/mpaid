# The reference Mac as a self-hosted runner

A pull request that can change a score (a pass, the fusion or the image loader) is evaluated on
`val` on my Mac, the reference machine every number in this repository comes from. The job is
`detection` in `.github/workflows/ci.yml`; what it does is in `docs/PLAN.md` §6 and
`scripts/ci_detection.py`. It runs on a self-hosted GitHub Actions runner with the label
`mac-mps`. This page sets that runner up, once.

## What the runner can reach

The runner runs as my user account, so a job can read and write what I can: the data root, the
score cache and the rest of my home folder. Two rules keep it to this repository's own code:

- The `detection` job runs only for branches of this repository (its `if:` checks
  `head.repo.full_name`). A fork's pull request that changes detection fails `ci-ok`, and its
  change has to come in from a branch here.
- A fork can still edit the workflow in its own pull request, so fork workflows must not run
  without my approval: step 1 below. Never add a `pull_request_target` trigger to a workflow
  that runs on this runner.

## Setup

Run these in Terminal on the Mac, as my own user, in a shell where `uv --version` and
`echo $MPAID_DATA_ROOT` both work (if the second prints nothing, the data root is the default
`~/mpaid-data`).

1. **Require approval for fork workflows.** On GitHub: the repository's *Settings > Actions >
   General*, section *Approval for running fork pull request workflows from contributors*: choose
   the strictest option, *Require approval for all outside collaborators* (GitHub's wording
   varies), then *Save*.

2. **Download the runner.** Open *Settings > Actions > Runners > New self-hosted runner*
   (<https://github.com/ArthurWarlop/mpaid/settings/actions/runners/new>), pick *macOS* and
   *ARM64*, and run the commands of its *Download* block. They create `~/actions-runner`, download
   the current runner and check its SHA-256.

3. **Register it**, with the token shown in the page's *Configure* block (valid for an hour):

   ```bash
   cd ~/actions-runner
   ./config.sh --url https://github.com/ArthurWarlop/mpaid --token TOKEN_FROM_THE_PAGE \
     --name mpaid-mac --labels mac-mps --work _work --unattended
   ```

   GitHub adds the labels `self-hosted`, `macOS` and `ARM64` itself. `config.sh` saves the current
   `PATH` in `~/actions-runner/.path`, which is how jobs find `uv`.

4. **Give jobs the data root** (only if it is not the default `~/mpaid-data`):

   ```bash
   echo "MPAID_DATA_ROOT=$MPAID_DATA_ROOT" >> ~/actions-runner/.env
   ```

5. **Run it as a service**, so that it starts at login:

   ```bash
   cd ~/actions-runner && ./svc.sh install && ./svc.sh start && ./svc.sh status
   ```

   The runner page on GitHub should now list `mpaid-mac` as *Idle*.

## Day to day

- A detection job waits in the queue while the Mac is asleep or offline, and runs when it is back.
  Scores already in the cache take seconds; images not yet cached are run on the Mac (DDA scores
  about 7 images a second), so I evaluate a change with `make eval` before pushing it.
- The job needs the weights of the passes it scores in the data root
  (`uv run python scripts/fetch_weights.py`), as `make eval` does.
- Jobs on this runner run one at a time (concurrency group `mac-mps`), so they never write the
  score cache together.
- `~/actions-runner/_diag/` holds the runner's logs.

## Removing it

```bash
cd ~/actions-runner && ./svc.sh stop && ./svc.sh uninstall
./config.sh remove --token TOKEN_FROM_THE_RUNNERS_PAGE
```

The token comes from the runner's page under *Settings > Actions > Runners* (*Remove*). Then
delete `~/actions-runner`.
