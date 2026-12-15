# Asking the user and reporting stops

Every floatman skill asks the user this way: yes or no before it acts (commit, push, apply, ship,
resume, pick anyway, stop), a pick between options, or an open answer. Every stop is reported the
same way. The skill names the choices and its own next steps; this file says how to ask, how to
report a stop and what to do on No.

## Channel

- The `plannotator_inbox` tool is available: use the Inbox. End your turn after a question; the
  answer comes back as a message.
- Otherwise: the harness's question tool (Claude Code: AskUserQuestion) for questions; no such
  tool: ask in the chat and end your turn. Stops go to the chat.

## Thread

- One thread per work stream. A loop keeps one thread from its start to its end: flow's
  `Flow: <short request>`, or a directly started loop-engineering's `Loop: <ticket ID or filter>`.
  "Continue here" keeps it.
- The loop writes that name to `<git-dir>/floatman-inbox-thread` (`git rev-parse --absolute-git-dir`)
  before its first message, and deletes the file when it stops or ends. While the file exists,
  every message of every skill goes to that thread, and the agent's terminal notice hook (Claude
  Code, Codex, OpenCode) posts there too when a prompt waits in the terminal.
- No such file: ticket work uses `TICKET<NNN> - <title>`; other work is named after the action,
  e.g. `Commit`.
- Later messages `reply_to` the thread's latest message.

## How to ask

1. **Show first.** Before the question, show exactly what Yes will do: the message, the
   `--stat` or diff, the commits to push, the files to move. The user decides on what they see.
2. **Kind.** One `:::question` block per decision (yes/no, pick one), `:::question-multi` for
   several, `:::question-text` for an open answer (e.g. a pm-ticket-creation interview stage, with
   its example in the context lines).
3. **Choices.** Use the skill's labels (`Yes` / `No`, `Apply` / `Stop`, ...) in their natural order.
   Plain yes/no: no `Recommended:` line. A note on the answer that asks something back or
   thinks out loud is not a yes: answer it and ask again.
4. **One yes, one action.** A yes covers only the action shown. Changed message, files or
   commits: ask again.

## Stops

Whenever a skill stops, ends its turn waiting for the user, or the loop ends: send one short
message on the thread (what happened, state left, next steps, as in "On No or Stop" below). Give
the same text in the chat. Only questions, stops and finished work go to the Inbox: no progress
chatter.

## Terminal only

What only the terminal can do (a permission prompt, `/clear`, a command the user runs with `!`)
goes in an `:::action` block: first line the order, then each command in its own fenced block.
Send it before the step that needs it, so the user knows when to switch to the terminal.

## On No or Stop

Never leave the user guessing. Do nothing more, then tell them (per Stops above):

1. **State left:** what is untouched or half done (staged files, branch, ticket status, commits
   ahead of the remote).
2. **Next steps:** the exact commands or requests to go on later, from the skill's own list.
   Always include "or ask Claude to ..." for the action that was declined.
3. **Note given:** a No with a note is a change request: apply it and ask again.
