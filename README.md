# claude-md

Give [Claude Code](https://code.claude.com/docs/en/memory) a set of [instructions](CLAUDE.md) that ask it to show what a person should notice, test the original problem and verify the result.

## Install

```sh
git clone https://github.com/cameronspears/claude-md.git
cd claude-md
./install.sh
```

If your existing `~/.claude/CLAUDE.md` differs, the installer backs it up in `~/.claude/backups` before replacing it. Review **My gear** and the Mac settings before starting a new session.

If you have a hard link to your old rules, you can still read them through that link. If the backup or the final move fails, `--with-ship` leaves Ship as it was before you ran the installer.

| What you want | Command |
| --- | --- |
| Instructions only | `./install.sh` |
| Instructions and the [Ship skill](ship) | `./install.sh --with-ship` |
| Ship only, keeping your own instructions | `./install.sh --ship-only` |

Ship is optional. It gives Claude a procedure for publishing a change and checking the live result. Read [what it does](ship/SKILL.md) first. The installer links the skill to this checkout. Keep the folder in place. If you have an existing skill, [back it up before switching](ship#install-just-the-skill).

The instructions use [Kempt](https://github.com/cameronspears/kempt) when several agents share a Git repository and [Headroom](https://github.com/cameronspears/headroom) for heavy jobs on a Mac. If you don't use these tools, remove their sections and references from your copy. Ship requires Kempt.

## What the earlier 24 trials measured

I gave Claude the same tasks in fresh folders with different instructions. Each task ran twice per version. The table covers the original [test versions](evals/variants). I haven't repeated the trials with the combined installer or the current version of Kempt.

| Check | Before | After |
| --- | --- | --- |
| Looked up prior work before building | 0 of 4 | 4 of 4 |
| Reported a before and after measurement | 0 of 4 | 4 of 4 |
| Used the scheduler for a batch of jobs | 0 of 2 | 2 of 2 |
| Used the merge tool to land a branch | 2 of 2 | 2 of 2 |

“Before” uses [the old rules](evals/variants/before.md). “After” uses [the final version](evals/variants/final.md) for research and reporting and [the draft](evals/variants/draft.md) for scheduling and merging. The original scorer counted arrows as measurements and accepted a function already present on the starting branch. Treat these as historical observations. They cannot establish that the current rules improve outcomes. The extra research cost about $0.07 more per task in these trials. Two tries per task can show a missed step. They tell you little about how often Claude will get it right on other work.

## Check your changes

Run `sh tests/install.sh` to check the installer with temporary home folders. It doesn't call Claude or use your settings.

Run `python3 -B tests/test_score.py` to check the scorer without calling a model. See the [comparison protocol](evals/README.md) for the blinded experiment and limits of the paid runner. Use `sh sync.sh` to compare the shared verification rule with your installed copy without copying personal instructions.

## Sources

I borrowed the 100× goal from [Astro Teller at X](https://www.blog.google/perspectives/astro-teller/we-choose-go-moon-lessons-x-spirit-original-moonshot/), the advice to keep instructions short from [HumanLayer](https://www.humanlayer.dev/blog/writing-a-good-claude-md), and the writing style from [PostHog](https://posthog.com/handbook).

[MIT license](LICENSE)
