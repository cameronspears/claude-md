# Ship

`/ship` asks [Claude Code](https://code.claude.com/docs/en/skills) to release one task and check the live result. If that release breaks the site, Claude tries to roll it back. Read [what you authorize](SKILL.md) first.

## Install just the skill

Install [Kempt](https://github.com/cameronspears/kempt#try-it) and set up your project's release checks.

If you have an older copy, move that folder or link out of `~/.claude/skills` and keep it as a backup. The installer leaves existing copies alone.

From the root of this repository, run the following command.

```sh
./install.sh --ship-only
```

This links `~/.claude/skills/ship` to this folder and leaves your instructions alone. Keep the checkout in place. Review updates before pulling them because the link picks up changes immediately.

Start a new Claude Code session. When you're ready to publish, type `/ship` followed by one task. The skill needs your project's normal access to GitHub and your hosting provider. It stops if it can't verify the change.

[MIT license](LICENSE)
