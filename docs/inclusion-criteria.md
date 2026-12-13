# Inclusion criteria

## Mandatory requirements (register only items satisfying all of them)

1. **It is an arXiv paper**: its existence can be confirmed at `https://arxiv.org/abs/<id>`, and it is accessible to anyone.
2. **MLOps is the main theme**: the paper's main contribution is a method, framework, system, or survey concerning lifecycle operations (building, serving, monitoring, and improving) of ML systems.
3. **It is not a duplicate**: the same `arxiv_id` does not already exist in `papers/index.yaml`.

## Checklist (judge using the title and abstract on the abs page)

- [ ] Is the contribution target "operations of the ML pipeline/platform," rather than "the learning/inference accuracy of the model itself"?
- [ ] Is an operational stage (data -> training -> deployment -> monitoring -> improvement), or an operational issue cutting across stages, stated explicitly?
- [ ] Is it not merely an application case (only using ML for some domain's prediction task)?

## Exclusion examples

- Proposals of new neural network structures/architectures (including those that only mention deployability)
- Prediction models for individual domains such as medicine or finance, with no contribution of operational methods
- Merely "using" tools such as MLflow, where the operational method itself is not the contribution
- Conferences, journals, corporate blogs, and white papers other than arXiv (out of scope even if open access)
- Pure detection-algorithm papers, such as drift detection, that do not connect to an operations loop (the target of `06` is limited to operationalized monitoring systems)

## Example search queries (starting point for Scout)

Search arXiv by combining the following, and apply the checklist above on the abs page.
Mechanical collection can also use `scripts/arxiv_search.py` (arXiv API) (see `docs/execution.md`). Its results are only candidates; adopt them only after verification on the abs page and judgment against the checklist above.

- Overall: `all:"MLOps"`, `all:"ModelOps"`, `all:"machine learning operations"`, `all:"ML pipeline" operations`
- By domain: `feature store`, `continuous training`, `model monitoring`, `model registry`, `experiment tracking`,
  `ML governance`, `LLMOps`, `large language model operations`, `model serving deployment`, etc.
  (for the recommended query for each domain, see the Scout assignment table in `docs/execution.md`)

## About licensing

Publication on arXiv means that anyone can read the paper, but redistribution licenses differ from paper to paper.
This repository avoids this problem because it does not bundle paper bodies or PDFs and records only links.
