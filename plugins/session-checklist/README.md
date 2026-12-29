# session-checklist

Install in one step (Claude Code 2.1.275 or later), or see the [marketplace README](../../README.md):

```
/plugin install session-checklist --marketplace soylent-io/claude-plugins
```

Claude keeps a checklist of what the session still owes in Claude Code's built-in
[task list](https://code.claude.com/docs/en/interactive-mode.md), so you can see it without asking for a recap.
Claude Desktop shows it beside the chat, in the Plan → Tasks panel; the terminal shows it with Ctrl+T.

```
#1 🛠️ Fix the parser in `lexer.go`
   → ✅ done, PR #214
#2 ❓ Decide: keep the v1 API?
#3 🛠️ Test the import 👉 needs your test data
#4 📌 Follow-up: ticket for lexer errors
```

### What is in the list

| Item | Means |
|---|---|
| 🛠️ | work to do in this session; 👉 at the end says what it needs from you |
| ❓ Decide: | a decision or question for you |
| 💬 Discuss: | a point to talk through |
| 📌 Follow-up: | work to move out of this session, such as a new ticket |

- Each title starts with the item's number. Refer to items by it in chat: "#2 yes, until v2 ships".
  You cannot edit the list in the panel.
- A closed item is crossed out and gets a second line with its outcome.
- Claude's own small steps, such as reading a file, are not listed.

### How it works

A `SessionStart` hook gives Claude the rules in [checklist.md](checklist.md) when a session starts, after `/clear` and
after the conversation is compacted, so the rules are not lost in a long session.

In a session that was already running when you installed the plugin, `/reload-plugins` adds only the command. Claude gets
the rules there after `/clear` or `/compact`; resuming the session does not load them.

### Commands

| Command | Does |
|---|---|
| `/session-checklist:clear` | Removes the closed items. Open items stay, and numbers are not reused. Tasks that are not checklist items stay too. You can also ask in chat. |

### Setup

- Newer models have the task tools turned off by default. Turn them on in `~/.claude/settings.json`:

  ```json
  { "env": { "CLAUDE_CODE_ENABLE_TODO_TOOLS": "1" } }
  ```

- Claude Desktop does not open the Plan panel by itself. To open it with one key, set a key for "Toggle plan" in
  Settings → Keyboard shortcuts.

### Together with open-items

[open-items](../open-items/README.md) keeps the questions and remaining work left to you in a Markdown file that you
can tick yourself. This plugin shows Claude's work as well, but in the built-in task list. Both can be used together;
questions for you are then in both lists.
