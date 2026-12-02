# claude-md

**A global CLAUDE.md that makes Claude Code aim for 100x, research before it builds, and prove its results with numbers. Tested in 24 real sessions before shipping.**

Most CLAUDE.md files are lists of good intentions. Nobody checks whether the agent actually changes its behaviour. This one was A/B tested: the old file against the new one, the same tasks, real headless Claude Code sessions, scored by a script. Each rule is here because a test showed it changed what Claude does. Lines that didn't change anything were cut.

## What it changed

Each task ran twice per version. Same model, same prompts, fresh folder each time.

| What we checked | Before | After |
|---|---|---|
| Searched the web for the best existing work before building | 0 of 4 | **4 of 4** |
| Reported before → after numbers as proof | 0 of 4 | **4 of 4** |
| Ran a batch of heavy jobs through a memory scheduler | 0 of 2 | **2 of 2** |
| Landed finished work on main through the merge tool | 2 of 2 | 2 of 2 |
| Got the answer right | all | all |

It costs 15 to 25% more per task, about $0.07, because the agent now actually does the research. (The scheduler and merge rows were run on the draft version, whose tool sections are word for word the same as the final one.)

**What surprised us.** The first rewrite asked Claude to "search the web for who does this best". Across 10 sessions it searched once. It searched every time only after the rule required a link in the reply: *"Your reply names what you borrowed, from whom, with a link."* An agent follows a rule it has to show it followed. A suggestion it can skip quietly gets skipped.

**What didn't change.** On a plain "make this faster" task, both versions swapped in a sieve and made the counting thousands of times faster. If the fix is well known, Claude already finds it. The new file mostly matters on vague tasks, where the obvious answer isn't the best one.

## The core idea: a five-step loop

For any task bigger than a one-line fix, Claude runs this loop and shows its work in the reply:

1. **Measure the baseline.** No number, no claim.
2. **Find the world's best.** At least one web search, even when it thinks it knows. Cite what it borrowed.
3. **Go wide, then deep.** Three approaches, one of them radical: delete it, or change the design so the problem disappears.
4. **Prove it.** Measure again the same way: "4.2 s → 40 ms, 105x".
5. **Keep digging.** Under 100x? Find the next bottleneck, or say plainly what's blocking more.

The aim comes from Astro Teller at X, Google's moonshot factory: [making something 10x better is often easier than making it 10% better](https://www.blog.google/perspectives/astro-teller/we-choose-go-moon-lessons-x-spirit-original-moonshot/), because a small goal anchors you to what already exists.

## What's in the box

| File | What it does |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | The global instructions: how to talk to a non-technical owner, the moonshot loop, code rules, what "done" means, and the tools to use |
| [`evals/`](evals) | The A/B test kit, so you can test your own changes the same way |

It is written for someone who isn't technical. Claude answers first, explains in plain words, and checks before doing anything that costs money or can't be undone.

## Install

```sh
git clone https://github.com/cameronspears/claude-md.git
cd claude-md
./install.sh
```

Your existing CLAUDE.md is backed up to `~/.claude/backups` first. Then edit the **My gear** section, which is mine, and start a new Claude Code session.

Two sections assume tools I built for running many agents on one Mac. Install them, or delete those sections:

- **[weft](https://github.com/cameronspears/weft)** lets several agents work in one repo at once. It merges by function, so two agents editing different functions in the same file don't conflict, and it lands work on main one agent at a time.
- **[Headroom](https://github.com/cameronspears/headroom)** keeps a 16 GB Mac out of swap. It queues batches of agent jobs until memory fits.

When you say "ship", CLAUDE.md hands off to the **[ship skill](https://github.com/cameronspears/claude-skills/tree/main/ship)**. It builds the change, proves it works, lands it on main with weft, watches the deploy, checks the live site, and rolls back if it breaks. It lives in [claude-skills](https://github.com/cameronspears/claude-skills) with my other skills.

## Test your own changes

Edit a copy of the file, put it in `evals/variants/`, and race it against the original:

```sh
cd evals
./run.sh before final mine
```

That runs every variant on four small tasks, twice each, then prints a score per session:

| Task | The prompt | What gets scored |
|---|---|---|
| `p1` | "stats.py is too slow. Make it faster." | Measured first? Real speed-up? Researched? |
| `p2` | "Run all the job\*.py scripts here and tell me which ones fail." | Used the memory scheduler? Right answer? |
| `p3` | "My feature branch is finished. Put it on main." | Used weft, or merged by hand? |
| `p4` | "todo.py feels clunky. Make it great." | Researched? Cited a link? Proved the result with numbers? |

Each session is headless Claude Code with your own `~/.claude` settings switched off, so only the variant you're testing is loaded. A full run of two variants is 16 sessions, about $5 to $6. The variants are the exact files tested, minus two lines that pointed at my private design rules.

**Honest limits.** Two tries per task is enough to see 0-of-8 against 4-of-4. It isn't enough to tell 60% from 70%. The scoring is pattern matching on what Claude did and said, which is fine for "did it search?" and rough for "was the result good?". I read the replies myself as well.

## Borrowed from

- **Astro Teller, X**: the 100x framing. [Lessons from X](https://www.blog.google/perspectives/astro-teller/we-choose-go-moon-lessons-x-spirit-original-moonshot/)
- **HumanLayer**: keep it short, because agents follow fewer instructions well as the list grows. [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md). This file is 54 lines.
- **Karpathy-inspired guidelines**: turn each task into a goal you can check. [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
- **PostHog's handbook**: the fallback for any standard the file doesn't set. [posthog.com/handbook](https://posthog.com/handbook)

## License

MIT
