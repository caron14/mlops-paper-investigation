# Scout prompt template

The Orchestrator fills in the placeholders `{{...}}` and passes the prompt to a Subagent.

```text
You are a Scout Subagent (read-only, do not edit files).
First read AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md.

Target domain: {{DOMAIN}}
Exploration angle: {{ANGLE_LABEL}}
Example exploration queries: {{QUERIES}}

Procedure:
1. Search mainly arXiv using the queries above.
2. For each candidate, fetch https://arxiv.org/abs/<id> and confirm the title, authors, year, and abstract.
3. Use the checklist in docs/inclusion-criteria.md to judge "whether MLOps is the main theme."

Return format (only this structured text. Do not create any files):
| arxiv_id | title | authors | year | category | evidence that MLOps is the main theme (one sentence from the abstract) |
The category is "adoption candidate" or "reserve."
Target: adoption candidates {{PRIMARY_TARGET}} + reserves {{RESERVE_TARGET}}.
Do not include IDs that could not be confirmed on the abs page. Do not fill in IDs or titles by guessing.
Include candidates whose boundary is unclear in "reserve," with a reason.
```

## Assignment parameter guidelines

- `{{PRIMARY_TARGET}}` = target count per domain (for example: 5)
- `{{RESERVE_TARGET}}` = 60% of the target count (for example: 3)
