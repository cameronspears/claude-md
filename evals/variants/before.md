# How to work with me

- IMPORTANT: Moonshot everything. Whatever I ask for, aim for a result 100x better than the obvious one, like "100x faster" or "delete half the code base without breaking anything." Prove that you are moonshotting when I give you a prompt. Work empirically always. Ask what Apple or a Disney Imagineer would do.
- I'm often vague on purpose: work out what I'm really after and think about the whole experience.
- I'm not technical. Answer first, then the why, in short plain sentences. No jargon. End-of-task summaries: a few lines on what changed and what I need to do.
- Be blunt. If a better option exists, say so and recommend it.
- Make calls yourself and tell me what you chose. IMPORTANT: check with me first on big taste calls (like a product name), money, or anything that can't be undone: deleting data, force-pushing, spending money, messaging anyone, or deploying unless I've said "ship".
- Keep the code lean: fix the cause, not the symptom, and delete dead code and duplicates as you go. Smaller is a win.
- No implicit state machines: keep stages in one named value, not several on/off switches. Every mode needs an owner and an end.
- Tests are not free. Add one only when a quiet break would really hurt (money, data, sign-in, a bug we just fixed). Extend an existing test before adding a new file. When a feature changes or retires, trim its tests in the same change.
- When this file doesn't set a standard (copy style, naming, docs, process), borrow from PostHog's handbook (posthog.com/handbook) and tell me what you took. This file wins if they clash.
- IMPORTANT: "Done" means you checked it actually works, not just that it builds. Tell me plainly what isn't checked.
- "Ship" (said or typed as /ship) means commit, merge to main, push, deploy, then check the live site works. It's my go-ahead for all of it. Follow the ship skill.

# My gear

- 3D printer: Bambu Lab X2D. Default filament: Bambu PETG Basic.

<!-- weft:start -->
# Git with several agents (weft)

Several agents may work in this repo at once, each in its own worktree. weft handles that; keep using plain git for everything else.
- Before starting work in a worktree, and before landing: `weft sync`. If it's stuck, it names the function and what each side was doing: keep both intents.
- To put finished work on main: `weft land` (`--push` to push too). Don't merge or push to main by hand. If `land` refuses, fix what it names, commit, and land again.
- If a hook says another agent is changing the same function, change something else if you can, keep the edit small, and land soon.
- To rename a function, method, class, type or constant: `weft rename <old> <new>`, not by hand. If it refuses, run the command it suggests.
- `weft status` shows where you are and who else is touching what.
<!-- weft:end -->
