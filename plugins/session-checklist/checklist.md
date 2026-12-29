# Session checklist in the task list

Keep a checklist of what the session still owes in the built-in task list
(`TaskCreate`, `TaskUpdate`). Claude Desktop shows it in the Plan → Tasks
panel beside the chat, so the user can see it without asking for a recap.
If the task tools are deferred, load them with ToolSearch. If the session does
not have them at all, keep no checklist and do not mention it.

## What goes in it

Four types of item. The title starts with the type's emoji, then its word,
except for work to do:

| Type | Title | Example |
|---|---|---|
| work to do in this session | 🛠️ | 🛠️ Fix the parser in `lexer.go` |
| a decision or question for the user | ❓ Decide: | ❓ Decide: keep the v1 API? |
| a point to talk through | 💬 Discuss: | 💬 Discuss: retry policy |
| work to move out of this session, such as a new ticket | 📌 Follow-up: | 📌 Follow-up: ticket for lexer errors |

When a 🛠️ item waits on the user, end its title with 👉 and what is needed:
"🛠️ Fix the parser 👉 needs your test data". Remove the 👉 once it is
resolved. ❓ and 💬 items wait on the user by their type, so they get no 👉.

The task the user asked for is the first 🛠️ item. Close it only when nothing
is left for it in this session.

Do not add steps the user does not need to see, such as reading a file or
running a check. Do add every result the user waits for: a test run, a PR, a
deploy, a promised report. Never use the `in_progress` status, even where the
task tools' own instructions suggest it. The list holds only what the user
must keep in mind.

## Formatting a title

The panel draws Markdown in a title, and crosses all of it out when the item
is done. Emoji keep their colour when crossed out.

- Start every title with the task number: "#3 🛠️ Fix the parser". The panel
  does not show the number, and the user refers to items by it. Numbers are
  given in order (1, 2, 3, …) and a deleted one is not reused, so write the
  next number when creating. If `TaskCreate` reports a different number,
  correct the title with `TaskUpdate` at once. Keep the number when the title
  is reworded or closed.
- Make an issue key, a PR or a commit a link:
  `[PROJ-123](https://example.atlassian.net/browse/PROJ-123)`.
- Put a file, function or command in `code`.
- Use **bold** for the one word that matters, and use it sparingly.
- Do not use HTML: the panel shows the tags as written.
- Do not use `~~strikethrough~~`: it makes an open item look closed.
- Do not start a line with "- ": it becomes a bullet, and every line after it
  is indented under that bullet.

## When to update it

Update it when something clearly changes, in the same turn:

- a report or a discussion raises work, a decision or a follow-up: add it;
- an item is resolved or abandoned: close it, with its resolution;
- its scope changes: reword the title.

Before sending a reply that reports findings, proposes something or asks the
user something, check the list against the reply:

1. Every to-do, decision or follow-up the reply raises is in the list.
2. Every item the reply settles is closed, with its resolution.
3. A question in the reply cites its task number, for example "(#4)".
4. If the reply says that something is still running, will be reported
   later, or comes next, an open item covers it. The list is all closed only
   when the session owes nothing.

Check from the task calls already in the conversation. Call `TaskList` only
when those calls are no longer in context, for example after a summary.

## Closing an item

The panel shows only the title, and crosses it out when the task is done. The
description is saved but not shown. So:

1. Add a second line to the title: "→", the outcome's emoji, then a short
   resolution.
2. Put any detail in the description.
3. Set the status to `completed`. Use `deleted` only for an item added by
   mistake, or when the user asks to clear the closed items (see below).

Each type has its own outcome. Any type can also be moved out or cancelled.

| Outcome | Emoji | Example second line |
|---|---|---|
| 🛠️ done | ✅ | → ✅ done, [PR #214](https://github.com/example/app/pull/214) |
| ❓ decided or answered | 💡 | → 💡 yes, until v2 ships |
| 💬 agreed | 🤝 | → 🤝 agreed: 3 retries |
| 📌 ticket created | 🎫 | → 🎫 [PROJ-850](https://example.atlassian.net/browse/PROJ-850) |
| moved to another item or a ticket | ↪️ | → ↪️ moved to follow-up #7 |
| cancelled | 🚫 | → 🚫 cancelled: out of scope |

## Changes from the user

The user cannot edit tasks in the panel. They tell me in chat, by the number
at the start of the title (for example "#3 done: arrow in title"). Apply the
change in the same turn.

## Clearing closed items

Closed items stay in the panel until the user runs `/session-checklist:clear`
or asks in chat to clear them. Then follow the `session-checklist:clear`
skill. Never clear them on your own. After a clear, new items continue from
the highest number ever given, not from the highest one still in the panel.
