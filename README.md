# MLOps Paper Investigation

MLOps を主テーマとする **arXiv 論文のみ**（オープンアクセス）を調査し、要約を整理・蓄積するリポジトリ。
本リポジトリは LLM（Claude Code / OpenCode 等）が参照・編集することを前提として設計されている。指示の正は `AGENTS.md`。

## 対象範囲

- MLOps（MLの運用・ライフサイクル管理）が主テーマの論文のみ。モデルの精度向上が主目的の論文は対象外（詳細は `docs/inclusion-criteria.md`）。
- 発行元は **arXiv のみ**。arXiv 以外（会議・ジャーナル・ブログ等）は対象外。
- PDF 本体は同梱せず、arXiv ページへのリンクと要約のみを記録する。

## 領域（primary domain）

論文は MLOps ライフサイクル順の9領域に分類する。定義・境界例は `docs/taxonomy.md`。

| dir | 領域 |
|---|---|
| `01-foundations` | 総論・フレームワーク |
| `02-data-and-features` | データ・特徴量管理 |
| `03-training-and-experiments` | 学習・実験管理 |
| `04-pipeline-automation` | パイプライン自動化・継続学習 |
| `05-deployment-and-serving` | デプロイ・推論提供 |
| `06-monitoring-and-observability` | 監視・可観測性 |
| `07-governance-security-compliance` | ガバナンス・セキュリティ・準拠 |
| `08-platform-infrastructure` | 基盤・プラットフォーム |
| `09-llmops` | LLMOps（生成AI運用） |

## 調査の実行方法

OpenCode では `/mlops-investigate <1領域あたりの目標件数>`（例：`/mlops-investigate 5`）で、Subagent を最大限並列化した調査を実行する。
役割分担・Wave 構成・書き込み権限は `docs/execution.md`、検証と一覧更新は `/mlops-aggregate` コマンドを参照。

## 論文リスト

<!-- PAPER-LIST:START -->
登録論文数: **47件**

### 01. 総論・フレームワーク (`01-foundations`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2024 | A Multivocal Review of MLOps Practices, Challenges and Open Issues | Beyza Eken 他 | [2406.09737](https://arxiv.org/abs/2406.09737) | [詳細](papers/01-foundations/2406.09737-mlops-practices-multivocal-review.md) |
| 2024 | An Analysis of MLOps Architectures: A Systematic Mapping Study | Faezeh Amou Najafabadi 他 | [2406.19847](https://arxiv.org/abs/2406.19847) | [詳細](papers/01-foundations/2406.19847-mlops-architectures-mapping-study.md) |
| 2023 | MLOps Spanning Whole Machine Learning Life Cycle: A Survey | Fang Zhengxin 他 | [2304.07296](https://arxiv.org/abs/2304.07296) | [詳細](papers/01-foundations/2304.07296-mlops-whole-lifecycle-survey.md) |
| 2022 | Machine Learning Operations (MLOps): Overview, Definition, and Architecture | Dominik Kreuzberger 他 | [2205.02302](https://arxiv.org/abs/2205.02302) | [詳細](papers/01-foundations/2205.02302-mlops-overview-definition-architecture.md) |
| 2018 | Characterizing machine learning process: A maturity framework | Rama Akkiraju 他 | [1811.04871](https://arxiv.org/abs/1811.04871) | [詳細](papers/01-foundations/1811.04871-ml-process-maturity-framework.md) |

### 02. データ・特徴量管理 (`02-data-and-features`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2025 | FeatInsight: An Online ML Feature Management System on 4Paradigm Sage-Studio Platform | Xin Tong 他 | [2504.00786](https://arxiv.org/abs/2504.00786) | [詳細](papers/02-data-and-features/2504.00786-featinsight-feature-management.md) |
| 2023 | Auto-Validate by-History: Auto-Program Data Quality Constraints to Validate Recurring Data Pipelines | Dezhan Tu 他 | [2306.02421](https://arxiv.org/abs/2306.02421) | [詳細](papers/02-data-and-features/2306.02421-auto-validate-by-history.md) |
| 2023 | Managed Geo-Distributed Feature Store: Architecture and System Design | Anya Li 他 | [2305.20077](https://arxiv.org/abs/2305.20077) | [詳細](papers/02-data-and-features/2305.20077-managed-geo-distributed-feature-store.md) |
| 2023 | Moving Fast With Broken Data | Shreya Shankar 他 | [2303.06094](https://arxiv.org/abs/2303.06094) | [詳細](papers/02-data-and-features/2303.06094-moving-fast-broken-data.md) |
| 2021 | Managing ML Pipelines: Feature Stores and the Coming Wave of Embedding Ecosystems | Laurel Orr 他 | [2108.05053](https://arxiv.org/abs/2108.05053) | [詳細](papers/02-data-and-features/2108.05053-feature-stores-ml-pipelines.md) |

### 03. 学習・実験管理 (`03-training-and-experiments`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2025 | Towards Continuous Experiment-driven MLOps | Keerthiga Rajenthiram 他 | [2503.03455](https://arxiv.org/abs/2503.03455) | [詳細](papers/03-training-and-experiments/2503.03455-continuous-experiment-driven-mlops.md) |
| 2024 | MLXP: A Framework for Conducting Replicable Experiments in Python | Michael Arbel 他 | [2402.13831](https://arxiv.org/abs/2402.13831) | [詳細](papers/03-training-and-experiments/2402.13831-mlxp-replicable-experiments.md) |
| 2022 | Enabling Reproducibility and Meta-learning Through a Lifelong Database of Experiments (LDE) | Jason Tsay 他 | [2202.10979](https://arxiv.org/abs/2202.10979) | [詳細](papers/03-training-and-experiments/2202.10979-lifelong-experiment-database-reproducibility.md) |
| 2020 | dagger: A Python Framework for Reproducible Machine Learning Experiment Orchestration | Michela Paganini 他 | [2006.07484](https://arxiv.org/abs/2006.07484) | [詳細](papers/03-training-and-experiments/2006.07484-dagger-experiment-orchestration.md) |
| 2019 | Improving Reproducible Deep Learning Workflows with DeepDIVA | Michele Alberti 他 | [1906.04736](https://arxiv.org/abs/1906.04736) | [詳細](papers/03-training-and-experiments/1906.04736-deepdiva-reproducible-deep-learning-workflows.md) |

### 04. パイプライン自動化・継続学習 (`04-pipeline-automation`、6件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Event-Driven ML Pipeline Orchestration for Manufacturing: An AWS Industry Experience | Zhengyang \Cissy\ Gu 他 | [2610.06890](https://arxiv.org/abs/2610.06890) | [詳細](papers/04-pipeline-automation/2610.06890-event-driven-ml-pipeline-orchestration.md) |
| 2024 | An Efficient Model Maintenance Approach for MLOps | Forough Majidi 他 | [2412.04657](https://arxiv.org/abs/2412.04657) | [詳細](papers/04-pipeline-automation/2412.04657-efficient-model-maintenance-mlops.md) |
| 2023 | Modyn: Data-Centric Machine Learning Pipeline Orchestration | Maximilian Böther 他 | [2312.06254](https://arxiv.org/abs/2312.06254) | [詳細](papers/04-pipeline-automation/2312.06254-modyn-pipeline-orchestration.md) |
| 2023 | The Pipeline for the Continuous Development of Artificial Intelligence Models -- Current State of Research and Practice | Monika Steidl 他 | [2301.09001](https://arxiv.org/abs/2301.09001) | [詳細](papers/04-pipeline-automation/2301.09001-continuous-development-ai-pipeline.md) |
| 2022 | On Continuous Integration / Continuous Delivery for Automated Deployment of Machine Learning Models using MLOps | Satvik Garg 他 | [2202.03541](https://arxiv.org/abs/2202.03541) | [詳細](papers/04-pipeline-automation/2202.03541-cicd-automated-deployment-mlops.md) |
| 2019 | Continuous Integration of Machine Learning Models with ease.ml/ci: Towards a Rigorous Yet Practical Treatment | Cedric Renggli 他 | [1903.00278](https://arxiv.org/abs/1903.00278) | [詳細](papers/04-pipeline-automation/1903.00278-ease-ml-ci-continuous-integration.md) |

### 05. デプロイ・推論提供 (`05-deployment-and-serving`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2024 | On the Impact of Black-box Deployment Strategies for Edge AI on Latency and Model Performance | Jaskirat Singh 他 | [2403.17154](https://arxiv.org/abs/2403.17154) | [詳細](papers/05-deployment-and-serving/2403.17154-black-box-deployment-edge-ai.md) |
| 2022 | TinyMLOps: Operational Challenges for Widespread Edge AI Adoption | Sam Leroux 他 | [2203.10923](https://arxiv.org/abs/2203.10923) | [詳細](papers/05-deployment-and-serving/2203.10923-tinymlops-edge-operations.md) |
| 2020 | Serverless inferencing on Kubernetes | Clive Cox 他 | [2007.07366](https://arxiv.org/abs/2007.07366) | [詳細](papers/05-deployment-and-serving/2007.07366-serverless-inferencing-kubernetes.md) |
| 2017 | TensorFlow-Serving: Flexible, High-Performance ML Serving | Christopher Olston 他 | [1712.06139](https://arxiv.org/abs/1712.06139) | [詳細](papers/05-deployment-and-serving/1712.06139-tensorflow-serving.md) |
| 2016 | Clipper: A Low-Latency Online Prediction Serving System | Daniel Crankshaw 他 | [1612.03079](https://arxiv.org/abs/1612.03079) | [詳細](papers/05-deployment-and-serving/1612.03079-clipper-prediction-serving.md) |

### 06. 監視・可観測性 (`06-monitoring-and-observability`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2025 | MLOps Monitoring at Scale for Digital Platforms | Yu Jeffrey Hu 他 | [2504.16789](https://arxiv.org/abs/2504.16789) | [詳細](papers/06-monitoring-and-observability/2504.16789-mlops-monitoring-at-scale.md) |
| 2023 | AlerTiger: Deep Learning for AI Model Health Monitoring at LinkedIn | Zhentao Xu 他 | [2306.01977](https://arxiv.org/abs/2306.01977) | [詳細](papers/06-monitoring-and-observability/2306.01977-alertiger-model-health-monitoring.md) |
| 2022 | A monitoring framework for deployed machine learning models with supply chain examples | Bradley Eck 他 | [2211.06239](https://arxiv.org/abs/2211.06239) | [詳細](papers/06-monitoring-and-observability/2211.06239-monitoring-framework-deployed-models.md) |
| 2021 | Amazon SageMaker Model Monitor: A System for Real-Time Insights into Deployed Machine Learning Models | David Nigenda 他 | [2111.13657](https://arxiv.org/abs/2111.13657) | [詳細](papers/06-monitoring-and-observability/2111.13657-sagemaker-model-monitor.md) |
| 2021 | Towards Observability for Production Machine Learning Pipelines | Shreya Shankar 他 | [2108.13557](https://arxiv.org/abs/2108.13557) | [詳細](papers/06-monitoring-and-observability/2108.13557-observability-production-ml-pipelines.md) |

### 07. ガバナンス・セキュリティ・準拠 (`07-governance-security-compliance`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Operationalizing Responsible AI in MLOps and ML Production: A Systematic Literature Review | Hinduja Nirujan 他 | [2611.06961](https://arxiv.org/abs/2611.06961) | [詳細](papers/07-governance-security-compliance/2611.06961-operationalizing-responsible-ai-mlops.md) |
| 2026 | SecMLOps: A Comprehensive Framework for Integrating Security Throughout the MLOps Lifecycle | Xinrui Zhang 他 | [2601.10848](https://arxiv.org/abs/2601.10848) | [詳細](papers/07-governance-security-compliance/2601.10848-secmlops-lifecycle-security.md) |
| 2025 | Atlas: A Framework for ML Lifecycle Provenance & Transparency | Marcin Spoczynski 他 | [2502.19567](https://arxiv.org/abs/2502.19567) | [詳細](papers/07-governance-security-compliance/2502.19567-atlas-ml-provenance-transparency.md) |
| 2025 | \"Show Me You Comply... Without Showing Me Anything\": Zero-Knowledge Software Auditing for AI-Enabled Systems | Filippo Scaramuzza 他 | [2510.26576](https://arxiv.org/abs/2510.26576) | [詳細](papers/07-governance-security-compliance/2510.26576-zk-software-auditing-ai.md) |
| 2021 | SoK: Machine Learning Governance | Varun Chandrasekaran 他 | [2109.10870](https://arxiv.org/abs/2109.10870) | [詳細](papers/07-governance-security-compliance/2109.10870-ml-governance-sok.md) |

### 08. 基盤・プラットフォーム (`08-platform-infrastructure`、6件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2024 | Accelerated Cloud for Artificial Intelligence (ACAI) | Dachi Chen 他 | [2401.16791](https://arxiv.org/abs/2401.16791) | [詳細](papers/08-platform-infrastructure/2401.16791-acai-ml-platform-reproducibility.md) |
| 2023 | Scalable End-to-End ML Platforms: from AutoML to Self-serve | Igor L. Markov 他 | [2302.14139](https://arxiv.org/abs/2302.14139) | [詳細](papers/08-platform-infrastructure/2302.14139-scalable-end-to-end-ml-platforms.md) |
| 2022 | Edge Impulse: An MLOps Platform for Tiny Machine Learning | Shawn Hymel 他 | [2212.03332](https://arxiv.org/abs/2212.03332) | [詳細](papers/08-platform-infrastructure/2212.03332-edge-impulse-tinyml-platform.md) |
| 2022 | Singularity: Planet-Scale, Preemptive and Elastic Scheduling of AI Workloads | Dharma Shukla 他 | [2202.07848](https://arxiv.org/abs/2202.07848) | [詳細](papers/08-platform-infrastructure/2202.07848-singularity-ai-workload-scheduling.md) |
| 2021 | Apache Submarine: A Unified Machine Learning Platform Made Simple | Kai-Hsun Chen 他 | [2108.09615](https://arxiv.org/abs/2108.09615) | [詳細](papers/08-platform-infrastructure/2108.09615-apache-submarine-ml-platform.md) |
| 2019 | FfDL: A Flexible Multi-tenant Deep Learning Platform | K. R. Jayaram 他 | [1909.06526](https://arxiv.org/abs/1909.06526) | [詳細](papers/08-platform-infrastructure/1909.06526-ffdl-multitenant-deep-learning-platform.md) |

### 09. LLMOps (`09-llmops`、5件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2025 | Enhancing reliability in AI inference services: An empirical study on real production incidents | Bhala Ranganathan 他 | [2511.07424](https://arxiv.org/abs/2511.07424) | [詳細](papers/09-llmops/2511.07424-reliability-ai-inference-production-incidents.md) |
| 2025 | Making Prompts First-Class Citizens for Adaptive LLM Pipelines | Ugur Cetintemel 他 | [2508.05012](https://arxiv.org/abs/2508.05012) | [詳細](papers/09-llmops/2508.05012-prompts-first-class-adaptive-llm-pipelines.md) |
| 2025 | RAGOps: Operating and Managing Retrieval-Augmented Generation Pipelines | Xiwei Xu 他 | [2506.03401](https://arxiv.org/abs/2506.03401) | [詳細](papers/09-llmops/2506.03401-ragops-pipeline-management.md) |
| 2024 | Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture | Boming Xia 他 | [2411.13768](https://arxiv.org/abs/2411.13768) | [詳細](papers/09-llmops/2411.13768-evaluation-driven-llm-agent-operations.md) |
| 2024 | LlamaDuo: LLMOps Pipeline for Seamless Migration from Service LLMs to Small-Scale Local LLMs | Chansung Park 他 | [2408.13467](https://arxiv.org/abs/2408.13467) | [詳細](papers/09-llmops/2408.13467-llamaduo-llmops-migration-pipeline.md) |
<!-- PAPER-LIST:END -->

## ファイル規約（概要）

- 1論文1ファイル：`papers/<domain>/<arxiv-id>-<slug>.md`（YAML frontmatter + 固定見出しの要約）
- `papers/index.yaml` は各論文ファイルの frontmatter から生成する機械可読インデックス（生成物のため手編集しない）
- 論文追加手順は `docs/workflow.md`
