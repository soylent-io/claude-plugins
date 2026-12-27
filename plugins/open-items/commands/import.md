---
description: Add the questions and remaining work still open in this conversation to the session's open-items list
---

Go through this whole conversation and add to this session's open-items file everything still open:

- questions you asked the user, in the question dialog, the next-step box or plain text, that were not answered;
- decisions you left to the user that they have not made;
- work you told the user remains for them or for later (a check, a follow-up, a manual step) that is not done.

The file's path is given in the open-items context of this message. If none was given, use the newest
`.claude/open-items/*/open-items.md` under the session's starting working folder.

Rules:

- Read the file first. Skip items already in it, ticked or not.
- Skip anything answered, decided or done later in the conversation. When unsure, add it.
- Append each item at the end as one line: `- [ ] <question or task>  _(imported)_`, worded so it is clear without the conversation.
- Change nothing else in the file.

Then reply with the items you added, or say there was nothing to add.
$ARGUMENTS
