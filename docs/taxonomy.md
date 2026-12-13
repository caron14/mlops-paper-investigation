# Domain definitions (taxonomy)

Each paper has exactly one primary domain, and its location is `papers/<domain>/`.
The primary domain is decided by "which operational issue in the MLOps lifecycle the paper's main contribution addresses."
Cross-cutting themes (survey, case-study, etc.) are represented with `tags`, not directories.

| dir | Domain | Operational issues addressed | Out-of-scope boundary examples |
|---|---|---|---|
| `01-foundations` | Foundations and Frameworks | Surveys, lifecycle definitions, reference architectures, maturity models | Papers biased toward a specific stage (place them in the corresponding domain) |
| `02-data-and-features` | Data and Feature Management | ML data pipeline operations, data versioning and lineage, data quality gates, Feature Store operations | Generic data infrastructure papers with no ML operations context |
| `03-training-and-experiments` | Training and Experiment Management | Experiment tracking, reproducibility, training orchestration, hyperparameter operations | Proposals of training algorithms themselves (where improving accuracy is the main aim) |
| `04-pipeline-automation` | Pipeline Automation and Continuous Training | CI/CD/CT, workflow automation, retraining triggers, automation such as AutoMLOps | Items that are only AutoML search methods and do not touch on operational automation |
| `05-deployment-and-serving` | Deployment and Serving | Model registries, packaging, deployment strategies, serving operations | Model-side methods only, such as model lightweighting |
| `06-monitoring-and-observability` | Monitoring and Observability | Performance monitoring, operationalizing drift detection, alerts, connection to the retraining loop | Classical drift detection papers concerned only with detection accuracy |
| `07-governance-security-compliance` | Governance, Security, and Compliance | Audit and compliance gates, lineage management, security/privacy operations, operationalizing responsible AI | Items that are only recommendations about ethical principles, with no operational methods |
| `08-platform-infrastructure` | Platform Infrastructure | ML platform infrastructure, cloud-native / Kubernetes / IaC, scaling operations | Generalities about generic infrastructure, other than accounts of using a particular service |
| `09-llmops` | LLMOps | Version management for LLMs/RAG, prompt operations, evaluation operations, operations and serving of LLM pipelines | Improving the performance of the LLM application itself (no operations contribution) |

## Tag list (cross-cutting themes)

`survey`, `case-study`, `industry`, `maturity-model`, `sustainability`, `cost-optimization`,
`edge`, `cloud-native`, `reproducibility`, `responsible-ai`, `automated-retraining`,
`feature-store`, `model-registry`, `drift-detection`, `llm-evaluation`, `rag-operations`

## Creating or changing domains

- Create a new domain in this file only when "there are multiple papers of the same kind and they cannot be represented with tags."
- Do not change the name of a domain once papers have been placed in it (if changing it, also move all files and update the frontmatter at the same time).
