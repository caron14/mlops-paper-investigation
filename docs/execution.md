# Design of execution instructions for parallel investigation (execution)

The investigation has the main session (Orchestrator) launch Subagents in a Wave structure at maximum parallelism,
and centralizes only aggregation in the main session, thereby increasing the count while preventing file conflicts and duplicate registration.

## 1. Roles

| Role | Responsibility | Write permissions |
|---|---|---|
| Orchestrator / Integrator | Main session | Everything (ledgers, `papers/index.yaml`, README paper list) |
| Scout | Subagent (read-only) | None. Returns only a candidate list as structured text |
| Researcher | Subagent | Only the assigned paper files |
| Verifier | Subagent (read-only) | None. Returns only judgment results as structured text |

The definitions in OpenCode are `.opencode/agents/mlops-{scout,researcher,verifier}.md`,
and the startup command is `.opencode/commands/mlops-investigate.md` (`/mlops-investigate <target count per domain>`).
**Run the command in the main session** (in some environments a child session cannot launch a grandchild Subagent,
and aggregation writes are concentrated in the main session, so do not set `subagent: true`).

## 2. Wave structure

```text
Wave 0  Scaffold   Orchestrator prepares the scaffold and ledgers (completed: the initial files of this repository)
Wave 1  Scout      Launch 18 Scouts in full parallelism: 9 domains x 2 angles
Wave 1.5 Assignment  Orchestrator deduplicates candidates, makes adoption decisions, and creates the ledger (working/)
Wave 2  Researcher Launch in parallel in batches of 3 papers per agent (assignment IDs and output paths are fixed in the ledger)
Wave 3  Verifier   Verify in parallel, one domain per agent (handled by a different agent from the writer)
Wave 4  Repair     Reassign returned items in parallel (up to 2 rounds)
Wave 5  Aggregate  Orchestrator aggregates and verifies with build_index.py / validate.py (serial)
```

The principle of parallelization is to allow dependencies only between Waves, and to decompose work within a Wave into tasks that do not interfere with each other.

## 3. Wave 1: Scout assignment (domain x angle)

Explore one domain from two angles, "direct terms (A)" and "method terms (B)," to increase recall. Duplicates are removed in Wave 1.5.

| domain | Angle A (direct terms) | Angle B (method terms) |
|---|---|---|
| 01-foundations | `MLOps survey` / `machine learning operations lifecycle` | `MLOps reference architecture` / `ML maturity model` / `MLOps framework` |
| 02-data-and-features | `feature store operations` / `ML data pipeline` | `data versioning ML` / `data quality pipeline` / `feature pipeline automation` |
| 03-training-and-experiments | `experiment tracking` (in an ML operations context) / `reproducible training pipeline` | `training orchestration` / `hyperparameter management operations` |
| 04-pipeline-automation | `continuous training` / `CI/CD/CT ML pipeline` | `ML workflow orchestration` / `automated retraining trigger` |
| 05-deployment-and-serving | `model serving deployment` / `model registry` | `model deployment strategies` / `inference serving operations` / `edge ML deployment` |
| 06-monitoring-and-observability | `model monitoring production` / `ML observability` | `drift detection operations` / `performance degradation monitoring` / `monitoring retraining loop` |
| 07-governance-security-compliance | `ML governance` / `model audit compliance` | `model lineage` / `ML security operations` / `responsible AI operations` |
| 08-platform-infrastructure | `MLOps platform` / `cloud-native ML platform` | `Kubernetes ML platform` / `ML infrastructure as code` / `ML cost optimization platform` |
| 09-llmops | `LLMOps` / `large language model operations` | `RAG pipeline operations` / `prompt version management` / `LLM evaluation operations` |

Each Scout returns candidates verified on the abs page, aiming for "adoption candidates = the target count, reserves = at least 60% of the target count."
The more reserves there are, the more easily they can replenish rejections by Researchers without going through Wave 1.5.

In Wave 1.5, in addition to Scout results, candidates can be supplemented mechanically with `scripts/arxiv_search.py` (arXiv API, standard library only).
Example: `python3 scripts/arxiv_search.py --domain 05-deployment-and-serving --angle A --max-results 50`; for all 18 queries, use `--all-presets`.
The output is `working/arxiv-search/results.json` (gitignored), and registered IDs have `existing: true`.
The default request interval is 3 seconds (with exponential-backoff retries on 429/503) -- fetching is done serially, while selection, writing, and verification are parallelized.

## 4. Write permission matrix (core of conflict prevention)

| File | Scout | Researcher | Verifier | Orchestrator |
|---|---|---|---|---|
| `papers/<domain>/<id>-<slug>.md` (assigned items only) | - | Yes | - | Yes |
| `papers/index.yaml` | - | - | - | Yes (generated) |
| `README.md` paper list | - | - | - | Yes (generated) |
| `working/runs/<run>/` ledger | - | - | - | Yes |
| Everything else | - | - | - | Yes |

Researchers are assigned domains, IDs, and output paths that are mutually disjoint in the ledger, so they do not conflict even in parallel.

## 5. How instructions are passed (3 layers)

1. **Persistent layer**: `AGENTS.md` / `docs/taxonomy.md` / `docs/inclusion-criteria.md` / `templates/paper.md`
   (all Subagents read these first. `.opencode/agents/mlops-*.md` define references to them and permissions)
2. **Startup layer**: `.opencode/commands/mlops-investigate.md` (argument `$1` = target count per domain)
3. **Assignment layer**: a self-contained prompt to the Subagent. The templates are the placeholders (`{{DOMAIN}}`, `{{ARXIV_IDS}}`, `{{OUTPUT_PATHS}}`, etc.) in `docs/prompts/{scout,researcher,verifier}.md`, which the Orchestrator fills in and passes.
   Because a subsession takes no context back with it, make the prompt alone clear about "which files to read, how to verify, the output format, and what is prohibited."

Skeleton of the prompt for Researchers:

```text
You are a Researcher Subagent. First read AGENTS.md, docs/taxonomy.md,
docs/inclusion-criteria.md, templates/paper.md.
Target domain: {{DOMAIN}}
Assigned papers (arxiv_id and output paths are fixed. Do not change them):
- {{ARXIV_ID}} -> papers/{{DOMAIN}}/{{FILENAME}}
For each ID, fetch https://arxiv.org/abs/{{ARXIV_ID}} to verify it, and
write it following the template only if it meets the inclusion criteria. If it does not meet them, do not create a file; report the rejection reason instead.
Do not edit README.md or papers/index.yaml. Report in the format of doc/prompts/researcher.md.
```

## 6. Ledgers (working/runs/<run-id>/, outside Git management)

Only the Orchestrator writes to them; they are used for state management across Waves.

- `candidates.yaml`: Scout candidates (id, title, authors, year, domain, proposed tags, adopted/reserve/rejected and reason)
- `assignments.yaml`: Researcher assignments (batch number, list of assigned IDs, output paths, status)
- `verifications.yaml`: Verifier judgments (pass / returned, with reason)

## 7. Quality gates and failure handling

- Researcher rejects a paper under the inclusion criteria -> replenish from reserve candidates within the same Wave (if replenishment is not possible, report the shortfall for that portion)
- Verifier returns a paper -> reassign only the relevant file to a different Researcher to fix (up to 2 rounds; keep any excess in the ledger as adoption deferred)
- Duplicate `arxiv_id` detected (validate.py) -> adopt the later one, and the integrator removes the duplicate file
- Before aggregation, always run `python3 scripts/validate.py` and inspect required fields, duplicates, and agreement between domain and file path

## 8. Levers to maximize the count

- Parallelize exploration by domain x angle into 18 parallel searches to reduce missed candidates
- Secure reserve candidates of at least 60% of the adoption slots, so losses from rejections can be replenished immediately
- Fix Researcher batches at 3 papers (assignment overhead is large at 1 paper per person, and verification accuracy tends to fall above 5 papers)
- Parallelize Verifiers by domain as well, so writing and verification proceed at the same time
- Script aggregation and verification to minimize the Orchestrator's serial work
