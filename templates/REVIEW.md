# Review checklist

The review agents and the owner check every diff against this list. A change from the local worker gets the same review.

## Correctness
- [ ] The change does what plan.md says, and nothing else.
- [ ] Every acceptance criterion it touches has a test, and the tests fail without the change.
- [ ] Error cases are handled or explicitly out of scope.

## Safety
- [ ] No secrets, private terms, client data or personal data in code, tests, fixtures or commit messages.
- [ ] Input from outside the program is validated.
- [ ] No new network calls, dependencies or permissions without an ADR.

## Maintainability
- [ ] Names say what things are; no dead code.
- [ ] Docs and CONTEXT.md terms match the code.

## Process
- [ ] The author did not approve their own change.
- [ ] The verify report passes and is linked.
