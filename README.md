# soylent-io Claude Code plugins

```bash
claude plugin marketplace add soylent-io/claude-plugins
claude plugin install open-items@soylent-io
```

## open-items

Keeps a per-session list of open items in
`<session folder>/.claude/session-todos/<session-id>/open-items.md`.

- Questions Claude asks (question dialog, next-step box) are added as `- [ ]` automatically;
  Claude adds questions it asks in plain text itself.
- Tick an item by changing it to `- [x]`, or tell Claude to; Claude ticks items once resolved.
- On each prompt Claude is shown the items still open.

Add `.claude/session-todos/` to your global git ignore (`~/.config/git/ignore`).
Needs `python3`.
