# Grilling and the glossary

How floatman interviews the user until nothing is left to guess, and keeps the project's language
in one glossary. Asking itself follows [ask.md](ask.md); harness capabilities (**bold**):
[harness.md](harness.md).

Adapted from Matt Pocock's `grilling` and `domain-modeling` skills
(https://github.com/mattpocock/skills, MIT).

## Rounds

1. **Tree.** Map the topic as a tree of decisions: each decision opens the ones that depend on it.
2. **Frontier.** The open decisions whose prerequisites are settled. A question that depends on
   another still open belongs to a later round.
3. **Round.** Ask the whole frontier in one message: one `:::question` block per decision (ask.md),
   numbered `Q1`, `Q2`, ..., each with its choices and a `Recommended:` line, worded so "yes"
   takes the recommendation. No Inbox: the harness's question tool (Claude Code: AskUserQuestion,
   at most 4 per call: the most fundamental first, the rest next round), else numbered in the chat.
4. **Facts are yours, decisions are theirs.** A question that needs a fact (code, docs, tickets,
   tools): look it up with **delegate-read** (`haiku`, `sonnet` for code) before the round; never
   ask the user what you can read.
5. **Recompute** the frontier after each answer and ask the next round.
6. **Done** when the frontier is empty: every branch visited, every fact looked up, nothing
   assumed. Summarize the decisions and act only after the user confirms the summary.

## Glossary

`docs/GLOSSARY.md` under the floatman folder holds the project's own terms (format in the
template: [GLOSSARY.md](../../pm-init-project/templates/docs/GLOSSARY.md)).

- **Read it** before grilling, planning or naming tests.
- **Challenge clashes:** the user uses a term against its glossary meaning: say so and ask which
  is meant.
- **Sharpen fuzzy words:** an overloaded term ("account": customer or user?): propose one precise
  term as a question in the round.
- **Check against the code:** the user says how something works and the code disagrees: show
  `file:line` and ask which is right.
- **Write resolved terms** right away: definition in one or two sentences, what it is, not how
  it is built; other names under `Avoid`. Only terms of this project, never general programming
  words.

## Decision records worth writing

Offer a DR (any kind in `AGENTS.md`) only when all three hold; otherwise skip it:

1. Hard to reverse: changing your mind later costs real work.
2. Surprising without context: a later reader would ask "why this way?".
3. A real trade-off: there were real options and one was picked for reasons.
