# Glossary

<!-- Format adapted from Matt Pocock's domain-modeling skill (https://github.com/mattpocock/skills, MIT). -->

The words this project uses for its own concepts. Code, specs, tickets and test cases use these
terms; the names under _Avoid_ are not used.

Rules: one or two sentences per term, saying what it is, not how it is built. Bold another term
when a definition uses it. Only terms of this project, no general programming words. Group terms
under `###` headings when clusters form.

## Terms

**Build rule**:
The domain-specific way a **Domain implement skill** tells `implement` to build, e.g.
red-green-refactor for code. Without one, `implement` checks each acceptance criterion by hand.
_Avoid_: strategy, mode

**Domain implement skill**:
`eng-implement`, `design-implement`, `qa-implement`, `docs-implement` or `pm-implement`: a skill that
runs `implement` with its **Build rule**. Loops call these, never `implement` directly.
_Avoid_: implement variant
