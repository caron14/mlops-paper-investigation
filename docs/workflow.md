# Paper addition workflow (procedure for a single run)

For parallel runs, `docs/execution.md` is authoritative. This file is the procedure for adding a single paper.

1. Check the mandatory requirements and checklist in `docs/inclusion-criteria.md`.
2. Fetch the arXiv abs page and confirm the `arxiv_id`, title, authors, year, and version.
3. Check for duplicate `arxiv_id` values in `papers/index.yaml` and under `papers/`.
4. Decide on one primary domain according to the boundary examples in `docs/taxonomy.md`.
5. Copy `templates/paper.md` to create `papers/<domain>/<arxiv-id>-<slug>.md`, and fill in the frontmatter and body.
6. Regenerate `papers/index.yaml` and the README paper list with `python3 scripts/build_index.py`.
7. Verify duplicates, required fields, and link consistency with `python3 scripts/validate.py`.
