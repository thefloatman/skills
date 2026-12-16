# Lite: the short path

flow follows this file when `AGENTS.md` says `Flow: lite`. Two gates (the plan, the diff), one
commit on `main`. Start no subagent, also where a skill named here offers one. Write no spec,
decision record, diagram or `docs/qa/` case. Thread, marker, questions and stops: as in flow.

## Steps

1. **Start.** Uncommitted changes on `main`: stop and show them; never stash or discard. Resuming a
   work branch (flow step 1 asked): go to step 2, or to step 4 when the work is already built.
   Otherwise by request:
   - **Ticket:** `pm-ticket-pick` with its ID.
   - **Small change:** no ticket. Update `main` as pm-ticket-pick does, then
     `git switch -c <type>/<slug>`.
   - **Idea:** read the code first, then ask at most one round of questions, each with a recommended
     answer. Still open after it: choose, and say so in the ticket preview.
     - Too big for one ticket (several components that ship separately, or a migration): say why
       and ask `Full flow for this idea`, `Make it smaller`, `Stop`. Full flow: go to flow step 3;
       never change the setting. Smaller: propose the first slice as the idea.
     - Update `main`, `git switch -c lite/<slug>`. Write one draft to
       `<scratchpad>/lite/<slug>.md` (story, criteria, technical notes, labels) and run
       `pm-ticket-creation` with it as its drafts file: it previews, then files one ticket.
       `Stop`: back to `main`, delete the branch. Its size check fails: the same, then ask the
       too-big question above; never file sub-tickets.
     - Rename the branch to the ticket's branch name and **start** the ticket. A ticket kept as a
       file is never committed on its own: it goes in with the work.
2. **Plan gate.** Show a short plan: criteria, files, steps, checks. Ask `Yes` / `No`. Edit no
   project file before the yes. No with a note: change the plan, ask again. No: a small change
   with nothing built goes back to `main` and its branch is deleted (`git branch -d`); a ticket, or
   a branch with changes or commits, keeps its branch. Stop.
3. **Build.** Run `implement` steps 1-5, never its commit, with the plan as approved input and this
   build rule:
   - Code: test first. For each criterion write a test, see it fail for the expected reason, write
     the least code that passes, tidy up.
   - No code (docs, design): check each criterion by hand and note how.
   Wrong plan: back to step 2 with the reason.
4. **Diff gate.** Stage the changed files by name. Write the commit message as `implement` step 6
   says. Show `git diff --cached main`: in Plannotator when available, else its `--stat` and the
   diff in the chat. Give the result of the checks, each criterion with its evidence, the commit
   message, and that `Approve` also closes the ticket (kept as a file: show that edit, it joins the
   commit). Ask `Approve`, `Change`, `Drop`. Annotations count as `Change`.
5. **Act.**
   - `Approve`: the yes for the commit, the merge and the close. Ticket kept as a file: **close** it
     and stage it. Run `floatman:commit` with that yes. Then `git switch main`,
     `git merge --ff-only <branch>`, `git branch -d <branch>`. Other platforms: **close** now.
   - `Change`: apply the note, run the checks, back to step 4.
   - `Drop`: leave the branch, its changes and the ticket as they are; say so. Stop.
   - A git step or a hook fails: stop and show it, keep the branch.
6. **Push.** Show the commits ahead of the remote and ask `Yes` / `No`. No remote: skip.

End with: the commit on `main`, the ticket, pushed or not. Delete the marker.
