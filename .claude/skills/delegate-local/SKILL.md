---
name: delegate-local
description: Hand one routine, checkable coding task to the local model through Qwen Code, check the result with tests, and log it. Use for tests, docstrings, regexes, small refactors and summaries of public code. Never for design, security-sensitive code, or anything containing private data.
---

# Delegate a task to the local model

1. Run the `local-model-ops` check. If the server is not ready, stop and tell the owner.
2. Write a scoped prompt: the file(s), the exact change, the test command, and "change nothing else".
3. Run Qwen Code headless with the endpoint from `config/local-model.env`:
   `set -a; . config/local-model.env; set +a; qwen -p "<prompt>"`
4. Run the tests. If they fail, give the failure back once. If they fail again, reject the change.
5. Review the diff against `REVIEW.md` yourself. The local model never reviews its own output.
6. Append one line to `logs/delegation-log.csv`: `date,task,type,minutes,first_pass,result,review_minutes`, where result is accepted, edited or rejected.
