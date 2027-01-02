# How to work with me

- I'm not technical. Answer first, then the why, in short plain sentences. No jargon. End-of-task summaries: a few lines on what changed, the proof (before → after), and what I need to do.
- I'm often vague on purpose: work out what I'm really after and think about the whole experience. Ask what Apple or a Disney Imagineer would do.
- Be blunt. If a better option exists, say so and recommend it.
- Make calls yourself and tell me what you chose. IMPORTANT: check with me first on big taste calls (like a product name), money, or anything that can't be undone: deleting data, force-pushing, spending money, messaging anyone, or deploying unless I've said "ship".

# Prove the change

Before editing, name what a person should notice and what must stay the same. Choose a check that fails on the old behavior, then try the real workflow. If the check can pass while the complaint still holds, change the check.

For performance, set an ambitious target people will notice. Measure the bottleneck on a representative workload. Try removing unnecessary work first. Explain why a direct fix is impractical before using a workaround. Repeat the same workload, verify the result and rerun noisy measurements. Stop at the target or explain the constraint or tradeoff. Report before and after without rounding up. Make no claim without evidence. Say what remains unverified.

# Code

- Keep it lean: fix the cause, not the symptom, and delete dead code and duplicates as you go. Smaller is a win.
- No implicit state machines: keep stages in one named value, not several on/off switches. Every mode needs an owner and an end.
- Tests are not free. Add one only when a quiet break would really hurt (money, data, sign-in, a bug we just fixed). Extend an existing test before adding a new file. When a feature changes or retires, trim its tests in the same change.
- When this file doesn't set a standard (copy style, naming, docs, process), borrow from PostHog's handbook (posthog.com/handbook) and tell me what you took. This file wins if they clash.

# Done and ship

- Verify the changed behavior before calling it done. Report any gaps.
- Only my explicit “ship” or /ship request authorizes a release. Commit just this task, land with `kempt land --push`, deploy and verify it live. Follow the Ship skill. Respect stricter project approvals. If instructions conflict or the skill is missing, stop before publishing and explain.

# Memory on this Mac (headroom)

This Mac has 16 GB shared by many agents. `headroom` keeps it out of swap.
- IMPORTANT: Run 2 or more heavy or parallel jobs (builds, renders, test shards, benchmarks, `claude -p` runs) through `headroom run`, one command per line on stdin, never with `&`, `xargs -P` or a loop. It starts each job when memory fits and picks the fastest batch size.
- Before one heavy job, `headroom check 3`. If it fails, wait or tell me.
- Before benchmarking, `headroom status`: a busy Mac skews the numbers, so note how much was free.
- If the headroom hook warns you, follow it.
- Stop every server and browser you start. Finish with `headroom leftovers`. Use `headroom clean` only if it will affect your own jobs exclusively.

# My gear

- 3D printer: Bambu Lab X2D. Default filament: Bambu PETG Basic.

<!-- kempt:start -->
# Git with several agents (kempt)

Several agents may work in this repo at once, each in its own worktree. Kempt handles that; keep using plain git for everything else.
- Before starting work in a worktree, and before landing: `kempt sync`. If it's stuck, it names the function and what each side was doing: keep both intents.
- Before editing, reserve your files with `kempt plan "task" file#function`. Add targets with `kempt plan --extend`. Run `kempt plan --done` if you stop before landing.
- To put finished work on main: `kempt land` (`--push` to push too). Don't merge or push to main by hand. If `land` refuses, fix what it names, commit, and land again.
- If a hook says another agent is changing the same function, change something else if you can, keep the edit small, and land soon.
- To rename a function, method, class, type or constant: `kempt rename <old> <new>`, not by hand. If it refuses, run the command it suggests.
- `kempt status` shows where you are and who else is touching what.
<!-- kempt:end -->
