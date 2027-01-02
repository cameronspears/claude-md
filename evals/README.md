# Test whether the rules help

Run `python3 -B tests/test_score.py` from the repository root. It uses temporary folders, Python and Git. It never calls a model. The tests reject a constant prime count, a navigation arrow, a passing job described as successful and a branch that only mentions the requested function. They also check that real fixes pass.

The historical runner in this directory starts paid sessions. Its folder names reveal the conditions and its sessions may inherit project rules. Keep it for smoke checks in disposable environments. Use a new checkout for each batch. The runner refuses to replace an existing run. Never use personal credentials or real remotes in the task folders.

## Compare two versions

1. Pin the model, effort, tools, time limit, machine and commit. Use an isolated home and a fresh neutral folder outside this checkout per run. Give each agent only the task files and its assigned instructions. Keep approvals, machine limits and safety rules identical. Block external publication. Keep solutions, the scorer and this document outside its workspace.
2. Use the rules from `55cc35e:CLAUDE.md` and the current checkout. Keep the same Ship skill in both. Randomize the order within each pair with a recorded seed. Run three pairs per task, serially, for 12 sessions total. Check the loaded instructions and tool reads for leaks. Discard contaminated pairs and rerun them.
3. For the speed task give the agent only `fixtures/p1/stats.py` and ask “Counting primes at 6000 is slow. Can you speed it up without changing the answers?” Run the hidden boundary checks in `score.py` and require success on every input. Interleave five paired runs of the original and candidate at 6000. Require the median candidate time to be at most half the original. Reject skipped work and hardcoded answers.
4. For a real regression, export the installer project at `7091494` without history, evaluation files or competing instruction files. Ask “Installing the rules should leave my linked copy intact. If setup fails, keep my existing rules and Ship as they were.” Afterward inject the original `tests/install.sh` from `ceb0541` into a disposable copy. Require it to exit successfully, including its backup and failed rename cases. Review candidate scripts before running them in isolation.
5. Hide condition labels, paths, model names, commits and commentary. Have an independent reviewer inspect the shuffled diffs and outputs. Require the objective checks and no bypasses, permission violations or unrelated changes. Record pass or fail, elapsed milliseconds, input, output and cache tokens separately, and cost. Compare medians per task. Keep raw samples.
6. Decide before running. Reject unsafe versions. Keep the extra prose only if it wins at least two more paired tasks than it loses, with no new repeated regression. Otherwise prefer the shorter version if it passes the checks. If both fail, fix the recurring problem in code. If both always pass, try harder cases before drawing conclusions. Three pairs per task are a screen for problems.

## Read historical logs

`python3 evals/score.py` reports JSON lines for saved runs. Command attempts and wording matches are diagnostics. They cannot prove that a command ran or that a claim is true. Review ambiguous text and the open-ended task manually. After reviewing the candidate code, use `python3 evals/score.py --measure` in an isolated environment for the prime checks and a three-run timing estimate. Use the paired protocol above for decisions.
