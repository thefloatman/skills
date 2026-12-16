# Flow: Choose full or lite for a project

**Feature:** flow (`FLW`)
**Flow:** the user picks `Full` or `Lite` in `/floatman:pm-init-project`, and sees, keeps or switches it later in `/floatman:pm-upgrade-project`; the choice is the `Flow:` line in `AGENTS.md`
**Related:** TICKET016, [spec](../../specs/lite/product.md)

```mermaid
flowchart LR
  init(["/floatman:pm-init-project"]) --> ask{{Full or Lite}}
  up(["/floatman:pm-upgrade-project"]) --> line{"Flow: in AGENTS.md"}
  line -- none --> miss[reported missing, counts as full] --> ask
  line -- full or lite --> show[current setting shown] --> ask
  ask -- Full --> full["Flow: full"]
  ask -- Lite --> lite["Flow: lite"]
```
*Both skills ask the same question and write the same line. No other file changes with the choice.*

---

## FLW-009 Init asks for full or lite and writes the line

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET016
- **Automated:** `scripts/check_skills.py::FLW-009 init asks for full or lite and writes the line`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- `skills/pm-init-project/templates/AGENTS.md` has the line `Flow: {{flow}}`.
- `skills/pm-init-project/SKILL.md` offers `Full` and `Lite` and fills `{{flow}}`.

## FLW-010 Upgrade reports a missing line and can switch the setting

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET016
- **Automated:** `scripts/check_skills.py::FLW-010 upgrade reports a missing line and can switch the setting`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- `skills/pm-upgrade-project/SKILL.md` checks the `Flow:` line and marks no line as `missing`.
- It shows the current setting and offers `Full` and `Lite`.

## FLW-011 The README explains full, lite and how to switch

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET016
- **Automated:** `scripts/check_skills.py::FLW-011 the README explains full, lite and how to switch`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- One README paragraph names `Flow: full`, `Flow: lite` and `pm-upgrade-project`.
- That paragraph has no percentage and no token count.

## FLW-012 Pick Lite in init, then switch in upgrade

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET016
- **Automated:** manual (P3)
- **Preconditions:** two empty git repos, floatman installed

**Steps**

1. Run `/floatman:pm-init-project` in both repos with the same answers, but `Full` in one and `Lite` in the other.
2. Compare the file lists (`git ls-files`) and the two `AGENTS.md` files.
3. In the lite repo run `/floatman:pm-upgrade-project`, pick `Full` and apply the fix.
4. Delete the `Flow:` line, commit, and run `/floatman:pm-upgrade-project` again.

**Expected**

- Step 2: same files; `AGENTS.md` differs only in `Flow: full` and `Flow: lite`.
- Step 3: the question shows `lite` as the current setting; afterwards the line says `Flow: full`, once.
- Step 4: the check table lists `Flow:` as `missing`, and both `Full` and `Lite` are offered.
