# soylent-io Claude Code plugins

A Claude Code plugin marketplace.

```bash
claude plugin marketplace add soylent-io/claude-plugins
claude plugin install open-items@soylent-io
```

Update with `claude plugin marketplace update soylent-io && claude plugin update open-items@soylent-io`,
then restart the session.

| Plugin | What it does |
|---|---|
| [open-items](#open-items) | Per-session list of the questions Claude asked you, ticked off as they are answered |

## open-items

Keeps one Markdown checklist per session:

```
<working folder>/.claude/open-items/<session-id>/open-items.md
```

```markdown
# Open items

session: b1e464c2-1c92-4732-8593-e2aaf1e9f8e1
cwd: /Users/me/work
started: 2026-12-26 11:59

- [x] Move the open-items files into each session's working folder?  _(asked 12-26 12:00)_
- [ ] Package it as a plugin?  _(asked 12-26 12:02)_
```

### How it works

| Hook | Does |
|---|---|
| `SessionStart` | Creates the file and tells Claude its path and the rules below. |
| `PostToolUse` on `AskUserQuestion` and `mcp__ccd_turn__wrap_up` | Appends each question asked (the question dialog, the Desktop next-step box) as `- [ ]`, skipping duplicates. |
| `UserPromptSubmit` | Shows Claude the items still open, so it sees what you ticked. |

- Questions Claude asks in plain text are not detected by a hook: Claude appends them itself.
- Tick an item by changing it to `- [x]`, or tell Claude which ones are done. Claude ticks items once they are resolved.
- The working folder is taken when the session starts; a later `cd` does not move the file.
  The session's path is kept in `~/.claude/open-items/<session-id>.path`.
- In Claude Desktop the file opens in the file pane, since it is inside the session's folder.

### Setup

Keep the files out of git, once per machine:

```bash
mkdir -p ~/.config/git && echo '.claude/open-items/' >> ~/.config/git/ignore
```

Needs `python3` on `PATH`. No configuration.

Old lists are not deleted: remove `.claude/open-items/<session-id>/` and its `.path` file when you no longer need them.
