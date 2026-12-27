#!/usr/bin/env python3
"""open-items plugin. Per-session open-items file: <session cwd>/.claude/open-items/<session_id>/open-items.md.

The path is fixed at the first hook call and kept in ~/.claude/open-items/<sid>.path,
so a later cd does not move it.

Modes (argv[1]):
  start   SessionStart: create file, tell Claude its path and the rules.
  tool    PostToolUse on AskUserQuestion / wrap_up: append the questions asked.
  prompt  UserPromptSubmit: repeat the rule and show the items still open (user may have ticked some).
"""
import json
import os
import re
import sys
from datetime import datetime

INDEX = os.path.expanduser("~/.claude/open-items")
OPEN_RE = re.compile(r"^\s*- \[ \] (.*)$")


def path_for(sid, cwd):
    ptr = os.path.join(INDEX, f"{sid}.path")
    try:
        with open(ptr) as f:
            return f.read().strip()
    except FileNotFoundError:
        pass
    base = cwd or os.path.expanduser("~")
    path = os.path.join(base, ".claude", "open-items", sid, "open-items.md")
    os.makedirs(INDEX, exist_ok=True)
    with open(ptr, "w") as f:
        f.write(path)
    return path


def ensure(path, data):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(
                f"# Open items\n\nsession: {data.get('session_id')}\n"
                f"cwd: {data.get('cwd', '')}\n"
                f"started: {datetime.now():%Y-%m-%d %H:%M}\n\n"
            )


def open_items(path):
    try:
        with open(path) as f:
            return [m.group(1) for m in map(OPEN_RE.match, f) if m]
    except FileNotFoundError:
        return []


def append(path, items):
    with open(path) as f:
        existing = f.read()
    stamp = f"{datetime.now():%m-%d %H:%M}"
    new = []
    for q in items:
        q = " ".join(q.split())
        if q and f"] {q}" not in existing:
            new.append(f"- [ ] {q}  _(asked {stamp})_\n")
    if new:
        with open(path, "a") as f:
            f.writelines(new)


def context(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def main():
    mode = sys.argv[1]
    data = json.load(sys.stdin)
    sid = data.get("session_id")
    if not sid:
        return
    path = path_for(sid, data.get("cwd"))
    ensure(path, data)

    if mode == "start":
        context(
            "SessionStart",
            f"This session's open-items file is {path}; link it as a markdown link when you mention it. "
            "Questions you ask via AskUserQuestion or wrap_up's ask are added to it automatically. "
            "When you ask the user a question or leave them a decision in plain text, append it yourself "
            "as `- [ ] <question>`. When you tell the user something remains for them or for later "
            "(a check, a follow-up, a manual step), append it as `- [ ] <task>` before you end the turn. "
            "When an item is answered or resolved, change it to `- [x]`. "
            "The user may tick items too: treat `- [x]` as done.",
        )
    elif mode == "tool":
        name = data.get("tool_name", "")
        inp = data.get("tool_input") or {}
        if name == "AskUserQuestion":
            qs = [q.get("question", "") for q in inp.get("questions", [])]
        else:
            qs = [inp.get("ask", "")]
        append(path, qs)
    elif mode == "prompt":
        items = open_items(path)
        text = (
            f"Open-items file: {path}. Append questions and remaining work you leave to the user "
            "as `- [ ]`; mark `- [x]` once resolved."
        )
        if items:
            text += "\nStill open:\n" + "\n".join(f"- {i}" for i in items)
        context("UserPromptSubmit", text)


if __name__ == "__main__":
    main()
