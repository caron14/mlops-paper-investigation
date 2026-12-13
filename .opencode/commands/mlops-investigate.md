---
description: Launch Subagents at maximum parallelism to investigate and register MLOps papers (arXiv only)
---

Execute a parallel investigation of MLOps papers, strictly following the Wave structure in docs/execution.md.
$1 is the "target count per domain" (5 if blank). Act as the Orchestrator in the main session, and do not delegate this command to a child session.

Procedure:
1. According to the Scout assignment table in docs/execution.md, launch 18 Scouts (general subagents equivalent to mlops-scout) simultaneously: 9 domains x 2 angles. Give each Scout a self-contained prompt with the assignment parameters filled in from the template in docs/prompts/scout.md, and the target (adoption candidates $1 + at least 3 reserves).
2. Wait for all Scout returns, aggregate them into working/runs/<run-id>/candidates.yaml, and deduplicate and make adoption decisions (only the Orchestrator creates the ledger).
3. Batch adoption candidates into groups of 3 papers per agent, and launch Researcher subagents in parallel. Fix the assignment IDs and output paths in the ledger, and have each Researcher write only its assigned portion according to docs/prompts/researcher.md. When a paper is rejected, replenish it with a reserve candidate.
4. Have Verifier subagents verify the completed writing in parallel, grouped by domain (docs/prompts/verifier.md). Reassign returned items for up to 2 rounds.
5. Finally, run aggregation equivalent to /mlops-aggregate (scripts/build_index.py + scripts/validate.py), and report the results (counts per domain, and rejection and return counts).
