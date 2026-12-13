# Researcher prompt template

The Orchestrator fills in the placeholders `{{...}}` and passes the prompt to a Subagent.
`{{ASSIGNMENTS}}` is a fixed list of "arxiv_id and output path" pairs (for example: 3 items).

```text
You are a Researcher Subagent.
First read AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md, templates/paper.md.

Target domain: {{DOMAIN}}
Assigned papers (IDs and output paths are fixed. Do not change, add, or delete them):
{{ASSIGNMENTS}}
- Example: 2401.01234 -> papers/{{DOMAIN}}/2401.01234-model-registry-operations.md

For each paper:
1. Fetch https://arxiv.org/abs/<id> and confirm the title, authors, year, version, and abstract.
   If necessary, you may also fetch the full text (the HTML version, etc.).
2. Apply the checklist in docs/inclusion-criteria.md.
   If the paper does not meet it, do not create a file; report the rejection reason.
3. If it meets it, write it using the headings of templates/paper.md as they are, based only on confirmed facts.
   If a number or evaluation result cannot be confirmed in the abstract or full text, write "Not confirmed". Do not guess.
4. Set the frontmatter domain to {{DOMAIN}} and the status to "candidate".

The only files you may edit are the output paths above.
Editing README.md, papers/index.yaml, AGENTS.md, etc. is prohibited.

Return format:
| arxiv_id | decision (written/rejected) | output path | rejection reason (only when rejected) |
```

## Batch composition

- Use 3 papers per agent as the baseline, and replenishment from reserve candidates may be assigned to the same agent.
- In domains with a high rejection rate, reduce the batch to 2 papers to avoid returns and reassignments.
