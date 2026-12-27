---
description: Remove ticked items from this session's open-items list, or only those older than an age (30m, 12h, 3d)
argument-hint: "[Nm|Nh|Nd]"
---

Run this, with the session's open-items file as `<file>`:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/open_items.py" clear "<file>" $ARGUMENTS
```

The file's path is given in the open-items context of this message. If none was given, use the newest
`.claude/open-items/*/open-items.md` under the session's starting working folder.

It removes ticked (`- [x]`) items, all of them or with an age argument only those older than that; open items stay. Reply with its
output line. If it reports a bad age, show the error and do nothing else.
