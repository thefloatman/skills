# Jira adapter

Operations and concepts: [tickets.md](tickets.md). `Ticket platform: jira`.

Jira is reached only through the claude.ai Atlassian MCP connector (`mcp__claude_ai_Atlassian__*`).
Never use a Jira CLI, curl or the REST API directly.

## Setup (every session)
1. **load-mcp** the Atlassian tools ([harness.md](../../commit/reference/harness.md)).
2. Only `authenticate` is listed: the connector is not signed in. Run it, give the user the
   link it returns, and wait until they say they signed in. Then load the tools again.
   Connector failed to connect: tell the user and stop.
3. Read from `AGENTS.md` `## Task Tracking`: `Jira cloud ID`, `Jira project` (key) and the story
   epics. Cloud ID missing: `getAccessibleAtlassianResources`, ask which site if several, and tell
   the user to add the line.

Tool names below are the connector's at the time of writing. A name is missing: look for the Atlassian tool
closest to `<verb>` and use it. Every call takes `cloudId`.

## Concepts

| Concept | Jira |
|---|---|
| ID | Issue key, e.g. `PROJ-123`. Keep its case in branch names (`feature/PROJ-123-slug`). |
| `type:` | Label `type:<x>`, which picks the branch prefix. Issue type `Bug` for `type:bug`, else `Task` (`Story` for `type:feature` if the project has it). |
| `story:` | The parent epic. `AGENTS.md` maps each story name to an epic key. |
| components | Labels. |
| `in-progress` | Status category `In Progress`. |
| `blocked` | Label `blocked`, or a status named `Blocked`. |
| Open / closed | Status category not `Done` / `Done`. |

## Operations

| Operation | Tool and arguments |
|---|---|
| **list-open** | `searchJiraIssuesUsingJql`, JQL `project = <KEY> AND statusCategory != Done ORDER BY created ASC`, fields `summary,status,labels,issuetype,parent,created`. Follow the next-page token until done. |
| **list-closed** | Same, JQL `project = <KEY> AND statusCategory = Done ORDER BY updated DESC`, at most 100. |
| **show** | `getJiraIssue` with the key. |
| **comments** | `getJiraIssue`; comments are in `fields.comment`. |
| **next-number** | `searchJiraIssuesUsingJql`, JQL `project = <KEY> AND summary ~ "TICKET*" ORDER BY created DESC`, field `summary`; max of `TICKET(\d+)` at the start of `summary` over all pages, plus 1. |
| **create** | `createJiraIssue`: `projectKey`, `issueTypeName`, `summary` (title), `description` (Markdown body), and in additional fields `labels` (the `type:` and `subset:` labels, components) and `parent` (the story's epic key). Refused: create without them, then **label-add** and `editJiraIssue` with `parent`. |
| **edit** | `editJiraIssue`, fields `summary` and/or `description`. |
| **comment** | `addCommentToJiraIssue`, Markdown body. |
| **label-add** / **label-rm** | **show** for the current `labels`, then `editJiraIssue` with the full new list. |
| **start** | `getTransitionsForJiraIssue`; take the transition whose target status category is `In Progress`. None, or several that fit: ask the user. Then `transitionJiraIssue`. |
| **close** | **comment**, then the transition whose target status category is `Done`, same way as **start**. The transition asks for a resolution or other fields: ask the user. |
| **sync** | Nothing: Jira writes are live. Push only git. |

Writes are live and visible to the team at once: the preview and yes the skills ask for come first.

## As Claude
The connector acts as the user's own Atlassian account; there is no identity switch.
Start every comment Claude writes with `[Claude] `, and say once per session that writes show under
the user's name.

## Setup (pm-init-project)
1. Run the session setup above.
2. `getVisibleJiraProjects`: ask which project (key and name), per [ask.md](../../commit/reference/ask.md).
3. Stories: for each `story:` name, ask for its epic key, or `TBD`. Never create epics on your own.
4. Never create issues during setup.

## AGENTS.md block
pm-init-project writes this under `## Task Tracking`:

```markdown
Ticket platform: jira
Jira site: <site>.atlassian.net
Jira cloud ID: <cloud-id>
Jira project: <KEY>

- Tickets are Jira issues, reached through the Atlassian MCP connector. Claude's writes show
  under the user's account; Claude's comments start with `[Claude] `.
- `type:`, `subset:` and component values are Jira labels. `story:` is the parent epic:
  {{story_epics}}
- Branches and spec folders keep the issue key's case: `feature/PROJ-123-short-slug`.
```
