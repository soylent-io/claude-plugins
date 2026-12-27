# soylent-io Claude Code plugins

A Claude Code plugin marketplace.

```bash
claude plugin marketplace add soylent-io/claude-plugins
claude plugin install open-items@soylent-io
```

Update with `claude plugin marketplace update soylent-io && claude plugin update open-items@soylent-io`,
then run `/reload-plugins` in running sessions.

| Plugin | What it does |
|---|---|
| [open-items](plugins/open-items/README.md) | Per-session list of the questions Claude asked you and the work it left for you, ticked off when done |
