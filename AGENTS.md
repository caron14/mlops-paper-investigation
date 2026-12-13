# AGENTS.md — Instructions for LLMs working in this repository

This file is the authoritative set of instructions for this repository (`CLAUDE.md` only references it).
Always read `docs/taxonomy.md`, `docs/inclusion-criteria.md`, and `templates/paper.md` before starting work.

## 1. Scope (mandatory)

- Only **arXiv papers** are in scope. Do not register papers or articles from other sources.
- Only papers whose **main theme is MLOps**. Use the checklist in `docs/inclusion-criteria.md` as the criterion.
- Do not store PDFs themselves. Record only a link to `https://arxiv.org/abs/<arxiv_id>`.

## 2. Truthfulness (mandatory; no fabrication)

- Fetch and verify the arXiv abs page for `arxiv_id` / title / authors / year before writing them. Do not write values that cannot be confirmed.
- Describe a paper's claims, evaluation results, and numbers only within what can be confirmed from the abs page (and the full text if necessary). Mark unconfirmed items explicitly as "Not confirmed" and do not fill gaps by guessing.
- Do not register the same `arxiv_id` twice. Before adding a paper, search `papers/index.yaml` and everything under `papers/` to check for duplicates.

## 3. File conventions

- Location: `papers/<domain>/<arxiv-id-without-version>-<english-slug>.md`
  - Example: `papers/05-deployment-and-serving/2401.01234-model-registry-operations.md`
- Required frontmatter (YAML) fields: `arxiv_id`, `arxiv_version`, `title`, `authors`, `year`, `domain`, `tags`, `status`, `url`
- Use the fixed headings from `templates/paper.md` verbatim for the body (do not rename headings).
- `domain` must be exactly one of the 9 domains defined in `docs/taxonomy.md`. Put cross-cutting themes in `tags`.

## 4. Parallel investigation using subagents

- Follow the Wave structure in `docs/execution.md`: Scout (candidate search) -> Researcher (writing) -> Verifier (verification) -> Integrator (aggregation).
- **Only the integrator (main session) may edit the README.md paper list and `papers/index.yaml`.** Subagents write only their assigned paper files (see the permissions matrix in `docs/execution.md`).
- Generate aggregation output with `scripts/build_index.py` rather than editing by hand, and validate with `scripts/validate.py`.

## 5. Execution commands (OpenCode)

- `/mlops-investigate <target count per domain>` — launch the full parallel investigation (`.opencode/commands/mlops-investigate.md`)
- `/mlops-aggregate` — regenerate and validate index.yaml / the README paper list (`.opencode/commands/mlops-aggregate.md`)

## Language policy (mandatory)

- All text in this repository must be written in English only. This applies to every tracked file: AGENTS.md/CLAUDE.md, README prose, docs/, templates/, .opencode/ definitions, scripts (comments, docstrings, and messages), configuration files, and paper summaries.
- Do not leave Japanese (or other non-English) text in any tracked file. Render proper nouns that have no standard English form with their official English name or a romaji transliteration.
- Write unconfirmed information as "Not confirmed"; never fill gaps by guessing.
- Code identifiers, paths, commands, URLs, arXiv IDs, and original paper titles and author names remain unchanged.
- Gitignored working/ intermediates and __pycache__/ are out of scope.
