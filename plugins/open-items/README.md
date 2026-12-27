# open-items

Install: see the [marketplace README](../../README.md).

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
| `UserPromptSubmit` | Time-stamps items added by hand, reminds Claude of the rule and shows the items still open, so it sees what you ticked. |

- Questions Claude asks in plain text, and work it leaves for you or for later (a check, a follow-up, a manual step),
  are not detected by a hook: Claude appends them itself.
- Tick an item by changing it to `- [x]`, or tell Claude which ones are done. Claude ticks items once they are resolved.
- The working folder is taken when the session starts; a later `cd` does not move the file.
  The session's path is kept in `~/.claude/open-items/<session-id>.path`.
- In Claude Desktop the file opens in the file pane, since it is inside the session's folder.

### Commands

`/open-items:import` has Claude go through the conversation so far and add the questions and remaining work
that are still open, skipping resolved ones and items already in the list. Use it in a session that was running
before the plugin was installed or loaded: hooks only see what happens after the plugin loads.

`/open-items:clear [Nm|Nh|Nd]` removes ticked items, all of them or with an age only those older than it
(open items stay):
`/open-items:clear 30m`, `/open-items:clear 12h`, `/open-items:clear 3d`. Age is taken from each item's stamp;
an item not stamped yet counts as new.

### Compared with the built-in task list

Claude Code's [task list](https://code.claude.com/docs/en/interactive-mode.md) (TaskCreate/TaskUpdate, formerly TodoWrite; Ctrl+T)
tracks a different thing. Nothing built in records Claude's questions.

| | open-items | Built-in task list |
|---|---|---|
| Tracks | Questions Claude asked you, decisions and remaining work left to you | Steps of Claude's own work |
| Added by | Hooks (question dialog, next-step box); Claude for plain-text questions and remaining work | Claude |
| You can tick items | Yes: edit the file, or tell Claude | Not documented: ask Claude |
| Stored | Markdown file in the session's working folder | `~/.claude/tasks/` |
| Scope | One list per session | Per session; shared across sessions with `CLAUDE_CODE_TASK_LIST_ID` |
| Enabled | When the plugin is installed | By default only on older models; on newer ones set `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` |

Both can be used together.

### Setup

Keep the files out of git, once per machine:

```bash
mkdir -p ~/.config/git && echo '.claude/open-items/' >> ~/.config/git/ignore
```

Needs `python3` on `PATH`. No configuration.

Old lists are not deleted: remove `.claude/open-items/<session-id>/` and its `.path` file when you no longer need them.
