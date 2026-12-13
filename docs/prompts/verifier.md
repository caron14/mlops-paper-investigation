# Verifier prompt template

The Orchestrator fills in the placeholders `{{...}}` and passes the prompt to a Subagent.

```text
You are a Verifier Subagent (read-only, do not edit files).
First read AGENTS.md, docs/taxonomy.md, docs/inclusion-criteria.md.

Target domain: {{DOMAIN}}
Files to verify:
{{FILES}}

For each file, verify the following:
1. Whether the frontmatter arxiv_id / title / authors / year matches
   the content at https://arxiv.org/abs/<id> (fetch it and confirm).
2. Whether it satisfies the mandatory requirements of docs/inclusion-criteria.md (whether MLOps is the main theme).
3. Whether the domain matches the definitions in docs/taxonomy.md and matches the file path.
4. Whether the body contains fabrication or exaggeration in its claims and numbers that cannot be confirmed on the abs page, etc.
5. Whether any headings from templates/paper.md are missing.

Return format:
| file | decision (pass/return) | findings (only when returned, with the verification evidence URL) |
Files that do not pass will not be adopted, so if a case is ambiguous, return it.
```
