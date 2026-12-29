# soylent-io Claude Code plugins

A Claude Code plugin marketplace.

```bash
claude plugin marketplace add soylent-io/claude-plugins
claude plugin install open-items@soylent-io
claude plugin install session-checklist@soylent-io
```

Install only the plugins you want. Update with
`claude plugin marketplace update soylent-io && claude plugin update <plugin>@soylent-io`,
then run `/reload-plugins` in running sessions.

| Plugin | What it does |
|---|---|
| [open-items](plugins/open-items/README.md) | Per-session list of the questions Claude asked you and the work it left for you, ticked off when done |
| [session-checklist](plugins/session-checklist/README.md) | Claude keeps the built-in task list as a checklist of what the session still owes: work, decisions, follow-ups |
