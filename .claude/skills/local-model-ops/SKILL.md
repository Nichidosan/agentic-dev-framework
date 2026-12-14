---
name: local-model-ops
description: Check, start or stop the local model server before local work. Use before delegate-local and when the owner asks about the local model's state.
---

# Local model server

- **Check:** `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/v1/models`. 200 = ready. 503 = still loading; wait and check again, up to 5 minutes. No answer = not running.
- **Start:** tell the owner to run `scripts/start-local-model.sh` (it binds to 127.0.0.1 only). Do not start it yourself unless the owner asked in this session.
- **Memory:** before starting, other large model servers (for example a model running in a VM) must be stopped; two do not fit together on a 36 GB machine.
- **Stop:** the owner stops it with Ctrl-C in its terminal.
