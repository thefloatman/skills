# <Feature>: <Flow>

**Feature:** <feature> (`<KEY>`)
**Flow:** <who does what, from start to end, in one line>
**Related:** <specs, DRs, design page>

```mermaid
flowchart LR
  start([<entry point>]) --> step1[<step>] --> done([<outcome>])
  step1 -- <failure> --> err([<error shown>])
```

---

## <KEY>-001 <What the user can do or sees>

- **Level:** unit | integration | e2e
- **Priority:** P1 | P2 | P3
- **Status:** active | deprecated (TICKET<NNN>: <why>)
- **Tickets:** TICKET<NNN>
- **Automated:** pending | manual (<why>) | `<test file>::<KEY>-001 <name>`
- **Needs:** none | <what must run: `postgres container`, `full stack + browser`>
- **Preconditions:** <state, data, signed-in user>

**Steps**

1. <action>

**Expected**

- <observable result>
