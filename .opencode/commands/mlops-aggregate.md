---
description: Regenerate papers/index.yaml and the README paper list from the paper files, verify them, and report the results
---

You are the aggregation lead (Orchestrator). Run the following.

1. Run `python3 scripts/build_index.py` to regenerate papers/index.yaml and the paper list in README.md (the region between the <!-- PAPER-LIST --> markers). Do not hand-edit.
2. Run `python3 scripts/validate.py` and fix any validation errors.
3. Report the counts per domain and the total, together with the validation results.
