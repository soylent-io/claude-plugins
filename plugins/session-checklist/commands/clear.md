---
description: Remove the closed items from the session checklist (the built-in task list). Use only when the user runs this command or asks to clear the closed items or tasks, never on your own
---

1. Call `TaskList` (load the task tools with ToolSearch first if they are deferred). Do not work from memory:
   the list may have changed.
2. Pick the closed checklist items: the status is `completed`, and the title starts with the item's own number and
   one of 🛠️ ❓ 💬 📌, for example "#3 🛠️". Other completed tasks may belong to another session that shares the
   list, so leave them.
3. For every item picked, call `TaskUpdate` with the status `deleted`. Send all these calls in one message. Use the
   item's `id` from `TaskList`.
4. Leave every other item as it is. Do not close an open item in order to remove it, even if it looks done:
   name it in the reply instead.
5. Reply with one line: the numbers of the removed items, and how many open items are left. If nothing was
   closed, say so.

The removal cannot be undone, but the titles and resolutions stay in the conversation. Do not renumber the items
that are left.
