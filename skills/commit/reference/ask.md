# Asking the user yes or no

Every floatman skill that needs the user's yes before it acts (commit, push, apply, ship, resume,
pick anyway, stop) asks this way. The skill names the choices and its own next steps; this file
says how to ask and what to do on No.

## How to ask

1. **Show first.** Before the question, show exactly what Yes will do: the message, the
   `--stat` or diff, the commits to push, the files to move. The user decides on what they see.
2. **Channel.**
   - The `plannotator_inbox` tool is available: `send_message` on this work's thread (else a new
     thread named after the action, e.g. `Commit`) with one `:::question` block per decision.
     End your turn; the answer comes back as a message.
   - Otherwise: AskUserQuestion.
3. **Choices.** Use the skill's labels (`Yes` / `No`, `Apply` / `Stop`, ...) in their natural order.
   Plain yes/no: no `Recommended:` line. A note on the answer that asks something back or
   thinks out loud is not a yes: answer it and ask again.
4. **One yes, one action.** A yes covers only the action shown. Changed message, files or
   commits: ask again.

## On No or Stop

Never leave the user guessing. Do nothing more, then tell them:

1. **State left:** what is untouched or half done (staged files, branch, ticket status, commits
   ahead of the remote).
2. **Next steps:** the exact commands or requests to go on later, from the skill's own list.
   Always include "or ask Claude to ..." for the action that was declined.
3. **Note given:** a No with a note is a change request: apply it and ask again.
