---
description: Open this session's open-items list in the Claude Desktop file pane, or show it here
---

Open this session's open-items file for the user. Its path is given in the open-items context of this message.
If none was given, use the newest `.claude/open-items/*/open-items.md` under the session's starting working folder.

- In Claude Desktop, open it in the Files pane: call `mcp__ccd_view__show_pane` with `pane: "file"` and the
  file's absolute `path` (load the tool with ToolSearch first if it is deferred). Then reply with one line:
  the file as a markdown link and how many items are open.
- If that tool is not available, or it says the file could not be shown, read the file and reply with its items
  as a checklist, open ones first, and the file as a markdown link.

Change nothing in the file.
$ARGUMENTS
