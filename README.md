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

## Best Paper 30（まず読む30編）

登録済み272件から、**領域バランス**と**実務有用性**を基準に選んだ、最初に読むべき30編。
配分は 01:4件 / 02:3件 / 03:3件 / 04:3件 / 05:4件 / 06:3件 / 07:3件 / 08:3件 / 09:4件。
番号はライフサイクル順（01→09）の読む順であり、優劣順ではない。各選定理由は本リポジトリの要約ファイル（概要・実務への含意）で確認できた範囲のみに基づく（引用数等の外部指標は使わない）。数値は著者ら報告の範囲であり、自組織への適用可否は個別検証が前提。arXiv 論文は査読前であり得る点に留意。

| # | 論文 | 年 | 領域 | 選定理由（実務有用性） | 詳細 |
|---|---|---|---|---|---|
| 1 | [Machine Learning Operations (MLOps): Overview, Definition, and Architecture](https://arxiv.org/abs/2205.02302) | 2022 | 01 総論 | MLOps の定義・原則・コンポーネント・役割・アーキテクチャを一度に俯瞰する出発点（文献レビュー＋ツールレビュー＋専門家インタビュー） | [詳細](papers/01-foundations/2205.02302-mlops-overview-definition-architecture.md) |
| 2 | [Operationalizing Machine Learning: An Interview Study](https://arxiv.org/abs/2209.09125) | 2022 | 01 総論 | 本番 ML エンジニア18名のインタビューから抽出された Velocity／Validation／Versioning の3変数で、自組織の弱点を診断する軸になる | [詳細](papers/01-foundations/2209.09125-operationalizing-ml-interview-study.md) |
| 3 | [Characterizing machine learning process: A maturity framework](https://arxiv.org/abs/1811.04871) | 2018 | 01 総論 | CMM を再解釈した成熟度フレームワーク。組織の現在地と次の一手を確認する枠組みの起点 | [詳細](papers/01-foundations/1811.04871-ml-process-maturity-framework.md) |
| 4 | [A Multivocal Review of MLOps Practices, Challenges and Open Issues](https://arxiv.org/abs/2406.09737) | 2024 | 01 総論 | 査読150件＋グレイ48件の体系的レビュー。自組織の実践・課題を概念枠組みにマッピングして不足領域を特定する最新スナップショット | [詳細](papers/01-foundations/2406.09737-mlops-practices-multivocal-review.md) |
| 5 | [Production Machine Learning Pipelines: Empirical Analysis and Optimization Opportunities](https://arxiv.org/abs/2103.16007) | 2021 | 02 データ | Google 本番パイプライン3000本の provenance 分析。無駄な計算コストを50%削減できる可能性を示し、パイプライン可視化の実証的根拠になる | [詳細](papers/02-data-and-features/2103.16007-production-ml-pipelines-analysis.md) |
| 6 | [Moving Fast With Broken Data](https://arxiv.org/abs/2303.06094) | 2023 | 02 データ | Meta の自動データ検証 GATE。partition 要約比較で破損検知し、Instagram で precision を平均2.1倍改善（著者報告）。再学習前ゲート設計の参照点 | [詳細](papers/02-data-and-features/2303.06094-moving-fast-broken-data.md) |
| 7 | [Managing ML Pipelines: Feature Stores and the Coming Wave of Embedding Ecosystems](https://arxiv.org/abs/2108.05053) | 2021 | 02 データ | Feature Store（point-in-time join、online/offline dual store）の役割と、embedding 中心パイプラインでは版管理・品質測定が不足するという注意喚起 | [詳細](papers/02-data-and-features/2108.05053-feature-stores-ml-pipelines.md) |
| 8 | [Asset Management in Machine Learning: A Survey](https://arxiv.org/abs/2102.06919) | 2021 | 03 学習・実験 | MLアセット管理支援17ツールの feature-based survey。アセット種別・粒度・収集の侵入性で実験管理ツールを比較・選定する材料 | [詳細](papers/03-training-and-experiments/2102.06919-asset-management-ml-survey.md) |
| 9 | [A System for Massively Parallel Hyperparameter Tuning](https://arxiv.org/abs/1810.05934) | 2018 | 03 学習・実験 | 非同期化した ASHA で大規模分散ハイパーパラメータ探索を実証（500ワーカー）。Determined AI で本番品質システムに組み込む際の設計判断が実務に効く | [詳細](papers/03-training-and-experiments/1810.05934-massively-parallel-hyperparameter-tuning.md) |
| 10 | [Reproducibility in Machine Learning-based Research: Overview, Barriers and Drivers](https://arxiv.org/abs/2406.14325) | 2024 | 03 学習・実験 | 再現性の障壁と推進要因を対応づけたマッピング。実験基盤整備のチェックリストとして社内 ML 開発に転用できる | [詳細](papers/03-training-and-experiments/2406.14325-reproducibility-ml-research-overview.md) |
| 11 | [Continuous Integration of Machine Learning Models with ease.ml/ci: Towards a Rigorous Yet Practical Treatment](https://arxiv.org/abs/1903.00278) | 2019 | 04 自動化 | モデルを第一級市民として扱う CI の先駆け。信頼性制約付きゲートを DSL で記述し、必要ラベル数を最大2桁削減する手法を提案 | [詳細](papers/04-pipeline-automation/1903.00278-ease-ml-ci-continuous-integration.md) |
| 12 | [The Pipeline for the Continuous Development of Artificial Intelligence Models -- Current State of Research and Practice](https://arxiv.org/abs/2301.09001) | 2023 | 04 自動化 | 情報源151件のレビュー＋実務者9件のインタビューで、再学習トリガ一覧と4ステージ taxonomy を提示。継続的開発パイプライン設計の地図 | [詳細](papers/04-pipeline-automation/2301.09001-continuous-development-ai-pipeline.md) |
| 13 | [Reasonable Scale Machine Learning with Open-Source Metaflow](https://arxiv.org/abs/2303.11761) | 2023 | 04 自動化 | 中規模現場向けに、同一コードでローカル実験からクラウド実行まで扱う Metaflow。everything-as-code と自動版管理で小規模チームの所有を可能にする | [詳細](papers/04-pipeline-automation/2303.11761-metaflow-open-source-ml.md) |
| 14 | [Clipper: A Low-Latency Online Prediction Serving System](https://arxiv.org/abs/1612.03079) | 2016 | 05 デプロイ | フレームワーク非依存の提供層（キャッシング／バッチ処理／適応的モデル選択）の原型。複数フレームワークのモデルをオンラインサービスへ出す設計の起点 | [詳細](papers/05-deployment-and-serving/1612.03079-clipper-prediction-serving.md) |
| 15 | [TensorFlow-Serving: Flexible, High-Performance ML Serving](https://arxiv.org/abs/1712.06139) | 2017 | 05 デプロイ | Google 本番提供システム。学習→提供の統合の柔軟性と推論コアパスの最適化を分ける設計は、モデル更新頻度が高い運用の参照点 | [詳細](papers/05-deployment-and-serving/1712.06139-tensorflow-serving.md) |
| 16 | [INFaaS: A Model-less and Managed Inference Serving System](https://arxiv.org/abs/1905.13348) | 2019 | 05 デプロイ | 開発者は精度・性能要件だけを指定し、システムがクエリ単位でモデルバリアントとハードウェアを選択する model-less serving の概念 | [詳細](papers/05-deployment-and-serving/1905.13348-infaas-model-less-inference-serving.md) |
| 17 | [On the Cost of Model-Serving Frameworks: An Experimental Evaluation](https://arxiv.org/abs/2411.10337) | 2024 | 05 デプロイ | 提供フレームワーク5種×4シナリオの実験評価。DL専用フレームワークが低レイテンシを示すなど、選定時の比較材料（具体的な差分は本文確認が前提） | [詳細](papers/05-deployment-and-serving/2411.10337-cost-model-serving-frameworks.md) |
| 18 | [Overton: A Data System for Monitoring and Improving Machine-Learned Products](https://arxiv.org/abs/1909.05372) | 2019 | 06 監視 | タグ／スライス単位の細粒度監視と教師データ改善を直結。1年以上の本番利用と数十億クエリ処理の報告があり、全体指標だけでは見逃す品質問題への対策になる | [詳細](papers/06-monitoring-and-observability/1909.05372-overton-ml-monitoring-system.md) |
| 19 | [Towards Observability for Production Machine Learning Pipelines](https://arxiv.org/abs/2108.13557) | 2021 | 06 監視 | 検知・診断・反応の3課題に分解し、既存ツールをラップする bolt-on 型可観測性アーキテクチャを提示。監視基盤設計の参照点 | [詳細](papers/06-monitoring-and-observability/2108.13557-observability-production-ml-pipelines.md) |
| 20 | [AlerTiger: Deep Learning for AI Model Health Monitoring at LinkedIn](https://arxiv.org/abs/2306.01977) | 2023 | 06 監視 | LinkedIn 本番モデルの大半に1年以上デプロイされ、入力特徴量・出力スコアの統計量異常をアラート可能な形に変換する大規模監視の実例 | [詳細](papers/06-monitoring-and-observability/2306.01977-alertiger-model-health-monitoring.md) |
| 21 | [SoK: Machine Learning Governance](https://arxiv.org/abs/2109.10870) | 2021 | 07 ガバナンス | 識別・説明責任・保証・ライフサイクル管理の4要素で ML ガバナンスを体系化。監査証拠とパッチ／引退手続きを最初から設計する根拠 | [詳細](papers/07-governance-security-compliance/2109.10870-ml-governance-sok.md) |
| 22 | [Responsible AI Pattern Catalogue: A Collection of Best Practices for AI Governance and Engineering](https://arxiv.org/abs/2209.04963) | 2022 | 07 ガバナンス | 文脈・課題・解決策・利点・欠点・用途で記述された再利用可能パターン集。準拠ゲートや監査証跡を既存パイプラインに追加する具体形のカタログ | [詳細](papers/07-governance-security-compliance/2209.04963-responsible-ai-pattern-catalogue.md) |
| 23 | [AuditMAI: Towards An Infrastructure for Continuous AI Auditing](https://arxiv.org/abs/2406.14243) | 2024 | 07 ガバナンス | 一回限りの手作業監査から継続監査へ移すブループリント。監査質問に基づくスコーピングと成果物統合の考え方が実務に効く | [詳細](papers/07-governance-security-compliance/2406.14243-auditmai-continuous-ai-auditing.md) |
| 24 | [Scalable End-to-End ML Platforms: from AutoML to Self-serve](https://arxiv.org/abs/2302.14139) | 2023 | 08 基盤 | self-serve を必須10件＋任意6件で定義し、商用デプロイ済みプラットフォーム2件で例示。社内MLプラットフォームの採用条件と保守負荷の両面を扱う | [詳細](papers/08-platform-infrastructure/2302.14139-scalable-end-to-end-ml-platforms.md) |
| 25 | [Singularity: Planet-Scale, Preemptive and Elastic Scheduling of AI Workloads](https://arxiv.org/abs/2202.07848) | 2022 | 08 基盤 | Microsoft のスケジューリングサービス。全ジョブをデフォルトでプリエンプタブル／移行可能／弾性リサイズ可能にする設計とスループットSLAの考え方 | [詳細](papers/08-platform-infrastructure/2202.07848-singularity-ai-workload-scheduling.md) |
| 26 | [CodeReef: an open platform for portable MLOps, reusable automation actions and reproducible benchmarking](https://arxiv.org/abs/2001.07935) | 2020 | 08 基盤 | モデルと全依存関係を portable な archive として共有し、build／benchmark／test を自動化するオープン基盤。再現可能なベンチマークをプラットフォーム機能にする設計 | [詳細](papers/08-platform-infrastructure/2001.07935-codereef-mlops-platform.md) |
| 27 | [SPADE: Synthesizing Data Quality Assertions for Large Language Model Pipelines](https://arxiv.org/abs/2401.03038) | 2024 | 09 LLMOps | プロンプトへの指示追加履歴から出力検査アサーションを自動合成。実世界9パイプラインで評価され、LangSmith 上で2000超のパイプラインに使われたと報告 | [詳細](papers/09-llmops/2401.03038-spade-data-quality-assertions-llm.md) |
| 28 | [Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture](https://arxiv.org/abs/2411.13768) | 2024 | 09 LLMOps | オフライン評価とオンライン監視を閉ループで統一する EDDOps のプロセスモデルと参照アーキテクチャ。評価を継続的統治として組み込む指針 | [詳細](papers/09-llmops/2411.13768-evaluation-driven-llm-agent-operations.md) |
| 29 | [RAGOps: Operating and Managing Retrieval-Augmented Generation Pipelines](https://arxiv.org/abs/2506.03401) | 2025 | 09 LLMOps | 外部データの変化への対応を組み込んだ RAG 運用枠組み（4+1ビューとライフサイクル）。データ取り込み・検証・再評価を運用サイクルに入れる設計材料 | [詳細](papers/09-llmops/2506.03401-ragops-pipeline-management.md) |
| 30 | [(Why) Is My Prompt Getting Worse? Rethinking Regression Testing for Evolving LLM APIs](https://arxiv.org/abs/2311.11123) | 2023 | 09 LLMOps | サイレントに更新される LLM API に対するプロンプト回帰テストの再検討。スライス単位の劣化とプロンプト陳腐化を捉える運用（モデル版とプロンプト版の組での記録）の根拠 | [詳細](papers/09-llmops/2311.11123-prompt-regression-testing-llm-apis.md) |

## 論文リスト

<!-- PAPER-LIST:START -->
登録論文数: **300件**

### 01. 総論・フレームワーク (`01-foundations`、35件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | A Systematic Review of MLOps Tools: Tool Adoption, Lifecycle Coverage, and Critical Insights | Zakkarija Micallef 他 | [2604.16371](https://arxiv.org/abs/2604.16371) | [詳細](papers/01-foundations/2604.16371-systematic-review-mlops-tools.md) |
| 2026 | An Empirical Evaluation of Modern MLOps Frameworks | Jon Marcos-Mercadé 他 | [2601.20415](https://arxiv.org/abs/2601.20415) | [詳細](papers/01-foundations/2601.20415-empirical-evaluation-mlops-frameworks.md) |
| 2026 | Engineering AI Agents for Clinical Workflows: A Case Study in Architecture, MLOps, and Governance | Cláudio Lúcio do Val Lopes 他 | [2602.00751](https://arxiv.org/abs/2602.00751) | [詳細](papers/01-foundations/2602.00751-clinical-ai-agents-governance.md) |
| 2026 | How are MLOps Frameworks Used in Open Source Projects? An Empirical Characterization | Fiorella Zampetti 他 | [2601.18591](https://arxiv.org/abs/2601.18591) | [詳細](papers/01-foundations/2601.18591-mlops-frameworks-open-source.md) |
| 2026 | Reshaping the SDLC for Data- and AI-Centric Systems | Mamdouh Alenezi | [2608.17824](https://arxiv.org/abs/2608.17824) | [詳細](papers/01-foundations/2608.17824-reshaping-sdlc-data-ai-systems.md) |
| 2025 | AI Asset Management for Manufacturing (AIM4M): Development of a Process Model for Operationalization | Lukas Rauh 他 | [2509.11691](https://arxiv.org/abs/2509.11691) | [詳細](papers/01-foundations/2509.11691-ai-asset-management-manufacturing.md) |
| 2025 | Embedding the MLOps Lifecycle into OT Reference Models | Simon Schindler 他 | [2510.20590](https://arxiv.org/abs/2510.20590) | [詳細](papers/01-foundations/2510.20590-embedding-mlops-lifecycle-ot-models.md) |
| 2025 | ML DevOps Adoption in Practice: A Mixed-Method Study of Implementation Patterns and Organizational Benefits | Dileepkumar S R 他 | [2502.05634](https://arxiv.org/abs/2502.05634) | [詳細](papers/01-foundations/2502.05634-ml-devops-adoption-practice.md) |
| 2025 | Maturity Framework for Enhancing Machine Learning Quality | Angelantonio Castelli 他 | [2502.15758](https://arxiv.org/abs/2502.15758) | [詳細](papers/01-foundations/2502.15758-ml-quality-maturity-framework.md) |
| 2025 | Navigating MLOps: Insights into Maturity, Lifecycle, Tools, and Careers | Jasper Stone 他 | [2503.15577](https://arxiv.org/abs/2503.15577) | [詳細](papers/01-foundations/2503.15577-navigating-mlops-maturity-lifecycle.md) |
| 2025 | Operationalizing AI: Empirical Evidence on MLOps Practices, User Satisfaction, and Organizational Context | Stefan Pasch | [2510.09968](https://arxiv.org/abs/2510.09968) | [詳細](papers/01-foundations/2510.09968-operationalizing-ai-mlops-practices.md) |
| 2025 | Scalability and Maintainability Challenges and Solutions in Machine Learning: Systematic Literature Review | Karthik Shivashankar 他 | [2504.11079](https://arxiv.org/abs/2504.11079) | [詳細](papers/01-foundations/2504.11079-scalability-maintainability-ml-review.md) |
| 2025 | Towards a Small Language Model Lifecycle Framework | Parsa Miraghaei 他 | [2506.07695](https://arxiv.org/abs/2506.07695) | [詳細](papers/01-foundations/2506.07695-small-language-model-lifecycle-framework.md) |
| 2024 | A Multivocal Review of MLOps Practices, Challenges and Open Issues | Beyza Eken 他 | [2406.09737](https://arxiv.org/abs/2406.09737) | [詳細](papers/01-foundations/2406.09737-mlops-practices-multivocal-review.md) |
| 2024 | An Analysis of MLOps Architectures: A Systematic Mapping Study | Faezeh Amou Najafabadi 他 | [2406.19847](https://arxiv.org/abs/2406.19847) | [詳細](papers/01-foundations/2406.19847-mlops-architectures-mapping-study.md) |
| 2024 | MLOps: A Multiple Case Study in Industry 4.0 | Leonhard Faubel 他 | [2407.09107](https://arxiv.org/abs/2407.09107) | [詳細](papers/01-foundations/2407.09107-mlops-industry40-case-study.md) |
| 2024 | Machine Learning Operations: A Mapping Study | Abhijit Chakraborty 他 | [2409.19416](https://arxiv.org/abs/2409.19416) | [詳細](papers/01-foundations/2409.19416-mlops-mapping-study.md) |
| 2024 | Towards Architecting Sustainable MLOps: A Self-Adaptation Approach | Hiya Bhatt 他 | [2404.04572](https://arxiv.org/abs/2404.04572) | [詳細](papers/01-foundations/2404.04572-sustainable-mlops-self-adaptation.md) |
| 2023 | MLHOps: Machine Learning for Healthcare Operations | Faiza Khan Khattak 他 | [2305.02474](https://arxiv.org/abs/2305.02474) | [詳細](papers/01-foundations/2305.02474-mlhops-healthcare-operations.md) |
| 2023 | MLOps Spanning Whole Machine Learning Life Cycle: A Survey | Fang Zhengxin 他 | [2304.07296](https://arxiv.org/abs/2304.07296) | [詳細](papers/01-foundations/2304.07296-mlops-whole-lifecycle-survey.md) |
| 2023 | MLOps: A Review | Samar Wazir 他 | [2308.10908](https://arxiv.org/abs/2308.10908) | [詳細](papers/01-foundations/2308.10908-mlops-review.md) |
| 2023 | MLOps: A Step Forward to Enterprise Machine Learning | A. I. Ullah Tabassam | [2305.19298](https://arxiv.org/abs/2305.19298) | [詳細](papers/01-foundations/2305.19298-mlops-enterprise-ml.md) |
| 2023 | MLSMM: Machine Learning Security Maturity Model | Felix Jedrzejewski 他 | [2306.16127](https://arxiv.org/abs/2306.16127) | [詳細](papers/01-foundations/2306.16127-ml-security-maturity-model.md) |
| 2023 | Towards a safe MLOps Process for the Continuous Development and Safety Assurance of ML-based Systems in the Railway Domain | Marc Zeller 他 | [2307.02867](https://arxiv.org/abs/2307.02867) | [詳細](papers/01-foundations/2307.02867-safe-mlops-railway-systems.md) |
| 2022 | MLOps -- Definitions, Tools and Challenges | G. Symeonidis 他 | [2201.00162](https://arxiv.org/abs/2201.00162) | [詳細](papers/01-foundations/2201.00162-mlops-definitions-tools-challenges.md) |
| 2022 | Machine Learning Operations (MLOps): Overview, Definition, and Architecture | Dominik Kreuzberger 他 | [2205.02302](https://arxiv.org/abs/2205.02302) | [詳細](papers/01-foundations/2205.02302-mlops-overview-definition-architecture.md) |
| 2022 | Machine Learning Operations: A Survey on MLOps Tool Support | Nipuni Hewage 他 | [2202.10169](https://arxiv.org/abs/2202.10169) | [詳細](papers/01-foundations/2202.10169-mlops-tool-support-survey.md) |
| 2022 | Management of Machine Learning Lifecycle Artifacts: A Survey | Marius Schlegel 他 | [2210.11831](https://arxiv.org/abs/2210.11831) | [詳細](papers/01-foundations/2210.11831-ml-lifecycle-artifacts-survey.md) |
| 2022 | Operationalizing Machine Learning: An Interview Study | Shreya Shankar 他 | [2209.09125](https://arxiv.org/abs/2209.09125) | [詳細](papers/01-foundations/2209.09125-operationalizing-ml-interview-study.md) |
| 2021 | Systematic Mapping Study on the Machine Learning Lifecycle | Yuanhao Xie 他 | [2103.10248](https://arxiv.org/abs/2103.10248) | [詳細](papers/01-foundations/2103.10248-ml-lifecycle-mapping-study.md) |
| 2021 | Technology Readiness Levels for Machine Learning Systems | Alexander Lavin 他 | [2101.03989](https://arxiv.org/abs/2101.03989) | [詳細](papers/01-foundations/2101.03989-technology-readiness-levels-ml.md) |
| 2021 | Using AntiPatterns to avoid MLOps Mistakes | Nikhil Muralidhar 他 | [2107.00079](https://arxiv.org/abs/2107.00079) | [詳細](papers/01-foundations/2107.00079-using-antipatterns-mlops-mistakes.md) |
| 2021 | Who Needs MLOps: What Data Scientists Seek to Accomplish and How Can MLOps Help? | Sasu Mäkinen 他 | [2103.08942](https://arxiv.org/abs/2103.08942) | [詳細](papers/01-foundations/2103.08942-who-needs-mlops.md) |
| 2019 | Orchestrating the Development Lifecycle of Machine Learning-Based IoT Applications: A Taxonomy and Survey | Bin Qian 他 | [1910.05433](https://arxiv.org/abs/1910.05433) | [詳細](papers/01-foundations/1910.05433-iot-ml-lifecycle-taxonomy-survey.md) |
| 2018 | Characterizing machine learning process: A maturity framework | Rama Akkiraju 他 | [1811.04871](https://arxiv.org/abs/1811.04871) | [詳細](papers/01-foundations/1811.04871-ml-process-maturity-framework.md) |

### 02. データ・特徴量管理 (`02-data-and-features`、35件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | BatchWeave: A Consistent Object-Store-Native Data Plane for Large Foundation Model Training | Ting Sun 他 | [2605.09994](https://arxiv.org/abs/2605.09994) | [詳細](papers/02-data-and-features/2605.09994-batchweave-foundation-data-plane.md) |
| 2026 | FORTE: A Production Framework for Feature Evaluation and Deprecation in Industrial Recommender Systems | Vishnu Arun 他 | [2610.13806](https://arxiv.org/abs/2610.13806) | [詳細](papers/02-data-and-features/2610.13806-forte-feature-deprecation-framework.md) |
| 2026 | FreshDebt: Freshness-Aware Scheduling for Shared Feature Pipelines | Lu Yi 他 | [2612.14343](https://arxiv.org/abs/2612.14343) | [詳細](papers/02-data-and-features/2612.14343-freshdebt-feature-pipeline-scheduling.md) |
| 2026 | IAR: Impact-Aware Recovery Scheduling for Resource-Constrained ML Feature Pipelines | Lu Yi 他 | [2612.10057](https://arxiv.org/abs/2612.10057) | [詳細](papers/02-data-and-features/2612.10057-iar-feature-pipeline-recovery.md) |
| 2025 | DataLens: ML-Oriented Interactive Tabular Data Quality Dashboard | Mohamed Abdelaal 他 | [2501.17074](https://arxiv.org/abs/2501.17074) | [詳細](papers/02-data-and-features/2501.17074-datalens-tabular-data-quality.md) |
| 2025 | Declarative Data Pipeline for Large Scale ML Services | Yunzhao Yang 他 | [2508.15105](https://arxiv.org/abs/2508.15105) | [詳細](papers/02-data-and-features/2508.15105-declarative-data-pipeline-ml-services.md) |
| 2025 | End-to-End Data Quality-Driven Framework for Machine Learning in Production Environment | Firas Bayram 他 | [2512.19723](https://arxiv.org/abs/2512.19723) | [詳細](papers/02-data-and-features/2512.19723-data-quality-driven-ml-framework.md) |
| 2025 | FeatInsight: An Online ML Feature Management System on 4Paradigm Sage-Studio Platform | Xin Tong 他 | [2504.00786](https://arxiv.org/abs/2504.00786) | [詳細](papers/02-data-and-features/2504.00786-featinsight-feature-management.md) |
| 2025 | From Pre-labeling to Production: Engineering Lessons from a Machine Learning Pipeline in the Public Sector | Ronivaldo Ferreira 他 | [2511.01545](https://arxiv.org/abs/2511.01545) | [詳細](papers/02-data-and-features/2511.01545-from-prelabeling-to-production.md) |
| 2025 | OpenMLDB: A Real-Time Relational Data Feature Computation System for Online ML | Xuanhe Zhou 他 | [2501.08591](https://arxiv.org/abs/2501.08591) | [詳細](papers/02-data-and-features/2501.08591-openmldb-feature-computation.md) |
| 2025 | Stress-Testing ML Pipelines with Adversarial Data Corruption | Jiongli Zhu 他 | [2506.01230](https://arxiv.org/abs/2506.01230) | [詳細](papers/02-data-and-features/2506.01230-stress-testing-ml-pipelines-corruption.md) |
| 2024 | A Survey on Data Quality Dimensions and Tools for Machine Learning | Yuhan Zhou 他 | [2406.19614](https://arxiv.org/abs/2406.19614) | [詳細](papers/02-data-and-features/2406.19614-data-quality-dimensions-tools-survey.md) |
| 2024 | Croissant: A Metadata Format for ML-Ready Datasets | Mubashara Akhtar 他 | [2403.19546](https://arxiv.org/abs/2403.19546) | [詳細](papers/02-data-and-features/2403.19546-croissant-metadata-datasets.md) |
| 2024 | Flow with FlorDB: Incremental Context Maintenance for the Machine Learning Lifecycle | Rolando Garcia 他 | [2408.02498](https://arxiv.org/abs/2408.02498) | [詳細](papers/02-data-and-features/2408.02498-flordb-ml-lifecycle-context.md) |
| 2024 | MetaPix: A Data-Centric AI Development Platform for Efficient Management and Utilization of Unstructured Computer Vision Data | Sai Vishwanath Venkatesh 他 | [2409.12289](https://arxiv.org/abs/2409.12289) | [詳細](papers/02-data-and-features/2409.12289-metapix-data-management-platform.md) |
| 2024 | ZnTrack -- Data as Code | Fabian Zills 他 | [2401.10603](https://arxiv.org/abs/2401.10603) | [詳細](papers/02-data-and-features/2401.10603-zntrack-data-as-code.md) |
| 2024 | cedar: Optimized and Unified Machine Learning Input Data Pipelines | Mark Zhao 他 | [2401.08895](https://arxiv.org/abs/2401.08895) | [詳細](papers/02-data-and-features/2401.08895-cedar-ml-input-data-pipelines.md) |
| 2023 | Auto-Validate by-History: Auto-Program Data Quality Constraints to Validate Recurring Data Pipelines | Dezhan Tu 他 | [2306.02421](https://arxiv.org/abs/2306.02421) | [詳細](papers/02-data-and-features/2306.02421-auto-validate-by-history.md) |
| 2023 | DataCI: A Platform for Data-Centric AI on Streaming Data | Huaizheng Zhang 他 | [2306.15538](https://arxiv.org/abs/2306.15538) | [詳細](papers/02-data-and-features/2306.15538-dataci-streaming-data-platform.md) |
| 2023 | Dataset Factory: A Toolchain For Generative Computer Vision Datasets | Daniel Kharitonov 他 | [2309.11608](https://arxiv.org/abs/2309.11608) | [詳細](papers/02-data-and-features/2309.11608-dataset-factory-toolchain.md) |
| 2023 | Dataset Management Platform for Machine Learning | Ze Mao 他 | [2303.08301](https://arxiv.org/abs/2303.08301) | [詳細](papers/02-data-and-features/2303.08301-dataset-management-platform.md) |
| 2023 | Managed Geo-Distributed Feature Store: Architecture and System Design | Anya Li 他 | [2305.20077](https://arxiv.org/abs/2305.20077) | [詳細](papers/02-data-and-features/2305.20077-managed-geo-distributed-feature-store.md) |
| 2023 | Moving Fast With Broken Data | Shreya Shankar 他 | [2303.06094](https://arxiv.org/abs/2303.06094) | [詳細](papers/02-data-and-features/2303.06094-moving-fast-broken-data.md) |
| 2023 | Supporting Better Insights of Data Science Pipelines with Fine-grained Provenance | Adriane Chapman 他 | [2310.18079](https://arxiv.org/abs/2310.18079) | [詳細](papers/02-data-and-features/2310.18079-data-pipeline-provenance.md) |
| 2022 | Quality Assurance in MLOps Setting: An Industrial Perspective | Ayan Chatterjee 他 | [2211.12706](https://arxiv.org/abs/2211.12706) | [詳細](papers/02-data-and-features/2211.12706-quality-assurance-mlops.md) |
| 2022 | tf.data service: A Case for Disaggregating ML Input Data Processing | Andrew Audibert 他 | [2210.14826](https://arxiv.org/abs/2210.14826) | [詳細](papers/02-data-and-features/2210.14826-tfdata-service-disaggregation.md) |
| 2021 | A Data Quality-Driven View of MLOps | Cedric Renggli 他 | [2102.07750](https://arxiv.org/abs/2102.07750) | [詳細](papers/02-data-and-features/2102.07750-data-quality-view-mlops.md) |
| 2021 | Data Quality Toolkit: Automatic assessment of data quality and remediation for machine learning datasets | Nitin Gupta 他 | [2108.05935](https://arxiv.org/abs/2108.05935) | [詳細](papers/02-data-and-features/2108.05935-data-quality-toolkit.md) |
| 2021 | Managing ML Pipelines: Feature Stores and the Coming Wave of Embedding Ecosystems | Laurel Orr 他 | [2108.05053](https://arxiv.org/abs/2108.05053) | [詳細](papers/02-data-and-features/2108.05053-feature-stores-ml-pipelines.md) |
| 2021 | On the experiences of adopting automated data validation in an industrial machine learning project | Lucy Ellen Lwakatare 他 | [2103.04095](https://arxiv.org/abs/2103.04095) | [詳細](papers/02-data-and-features/2103.04095-automated-data-validation-experiences.md) |
| 2021 | Plumber: Diagnosing and Removing Performance Bottlenecks in Machine Learning Data Pipelines | Michael Kuchnik 他 | [2111.04131](https://arxiv.org/abs/2111.04131) | [詳細](papers/02-data-and-features/2111.04131-plumber-data-pipeline-bottlenecks.md) |
| 2021 | Production Machine Learning Pipelines: Empirical Analysis and Optimization Opportunities | Doris Xin 他 | [2103.16007](https://arxiv.org/abs/2103.16007) | [詳細](papers/02-data-and-features/2103.16007-production-ml-pipelines-analysis.md) |
| 2021 | Understanding Data Storage and Ingestion for Large-Scale Deep Recommendation Model Training | Mark Zhao 他 | [2108.09373](https://arxiv.org/abs/2108.09373) | [詳細](papers/02-data-and-features/2108.09373-data-storage-ingestion-recommendation.md) |
| 2021 | tf.data: A Machine Learning Data Processing Framework | Derek G. Murray 他 | [2101.12127](https://arxiv.org/abs/2101.12127) | [詳細](papers/02-data-and-features/2101.12127-tfdata-ml-data-processing.md) |
| 2020 | Vamsa: Automated Provenance Tracking in Data Science Scripts | Mohammad Hossein Namaki 他 | [2001.01861](https://arxiv.org/abs/2001.01861) | [詳細](papers/02-data-and-features/2001.01861-vamsa-provenance-tracking.md) |

### 03. 学習・実験管理 (`03-training-and-experiments`、34件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Automated Modernization of Machine Learning Engineering Notebooks for Reproducibility | Bihui Jin 他 | [2602.07195](https://arxiv.org/abs/2602.07195) | [詳細](papers/03-training-and-experiments/2602.07195-automated-notebook-modernization.md) |
| 2026 | Croissant Tasks: A Metadata Format for Reproducible Machine Learning Evaluations | Omar Benjelloun 他 | [2605.29786](https://arxiv.org/abs/2605.29786) | [詳細](papers/03-training-and-experiments/2605.29786-croissant-tasks-reproducible-evaluations.md) |
| 2025 | A Configuration-First Framework for Reproducible, Low-Code Machine Learning: a Localization Use Case | Tim Strnad 他 | [2510.25692](https://arxiv.org/abs/2510.25692) | [詳細](papers/03-training-and-experiments/2510.25692-configuration-first-reproducible-ml.md) |
| 2025 | From Data to Decision: Data-Centric Infrastructure for Reproducible ML in Collaborative eScience | Zhiwei Li 他 | [2506.16051](https://arxiv.org/abs/2506.16051) | [詳細](papers/03-training-and-experiments/2506.16051-data-centric-reproducible-ml.md) |
| 2025 | RepDL: Bit-level Reproducible Deep Learning Training and Inference | Peichen Xie 他 | [2510.09180](https://arxiv.org/abs/2510.09180) | [詳細](papers/03-training-and-experiments/2510.09180-repdl-bitwise-reproducible-training.md) |
| 2025 | Towards Continuous Experiment-driven MLOps | Keerthiga Rajenthiram 他 | [2503.03455](https://arxiv.org/abs/2503.03455) | [詳細](papers/03-training-and-experiments/2503.03455-continuous-experiment-driven-mlops.md) |
| 2025 | yProv4ML: Effortless Provenance Tracking for Machine Learning Systems | Gabriele Padovani 他 | [2507.01078](https://arxiv.org/abs/2507.01078) | [詳細](papers/03-training-and-experiments/2507.01078-yprov4ml-provenance-tracking.md) |
| 2024 | ART: Actually Robust Training | Sebastian Chwilczyński 他 | [2408.16285](https://arxiv.org/abs/2408.16285) | [詳細](papers/03-training-and-experiments/2408.16285-art-robust-training-pipeline.md) |
| 2024 | MLXP: A Framework for Conducting Replicable Experiments in Python | Michael Arbel 他 | [2402.13831](https://arxiv.org/abs/2402.13831) | [詳細](papers/03-training-and-experiments/2402.13831-mlxp-replicable-experiments.md) |
| 2024 | Reproducibility in Machine Learning-based Research: Overview, Barriers and Drivers | Harald Semmelrock 他 | [2406.14325](https://arxiv.org/abs/2406.14325) | [詳細](papers/03-training-and-experiments/2406.14325-reproducibility-ml-research-overview.md) |
| 2024 | Taming the Memory Beast: Strategies for Reliable ML Training on Kubernetes | Jaideep Ray | [2412.14701](https://arxiv.org/abs/2412.14701) | [詳細](papers/03-training-and-experiments/2412.14701-ml-training-memory-kubernetes.md) |
| 2024 | YAMLE: Yet Another Machine Learning Environment | Martin Ferianc 他 | [2402.06268](https://arxiv.org/abs/2402.06268) | [詳細](papers/03-training-and-experiments/2402.06268-yamle-ml-environment.md) |
| 2023 | Memento: Facilitating Effortless, Efficient, and Reliable ML Experiments | Zac Pullar-Strecker 他 | [2304.09175](https://arxiv.org/abs/2304.09175) | [詳細](papers/03-training-and-experiments/2304.09175-memento-ml-experiments.md) |
| 2023 | Scavenger: A Cloud Service for Optimizing Cost and Performance of ML Training | Sahil Tyagi 他 | [2303.06659](https://arxiv.org/abs/2303.06659) | [詳細](papers/03-training-and-experiments/2303.06659-scavenger-cloud-ml-training-cost.md) |
| 2022 | EdnaML: A Declarative API and Framework for Reproducible Deep Learning | Abhijit Suprem 他 | [2211.06783](https://arxiv.org/abs/2211.06783) | [詳細](papers/03-training-and-experiments/2211.06783-ednaml-reproducible-deep-learning.md) |
| 2022 | Enabling Reproducibility and Meta-learning Through a Lifelong Database of Experiments (LDE) | Jason Tsay 他 | [2202.10979](https://arxiv.org/abs/2202.10979) | [詳細](papers/03-training-and-experiments/2202.10979-lifelong-experiment-database-reproducibility.md) |
| 2022 | SMLT: A Serverless Framework for Scalable and Adaptive Machine Learning Design and Training | Ahsan Ali 他 | [2205.01853](https://arxiv.org/abs/2205.01853) | [詳細](papers/03-training-and-experiments/2205.01853-smlt-serverless-ml-framework.md) |
| 2022 | Towards Training Reproducible Deep Learning Models | Boyuan Chen 他 | [2202.02326](https://arxiv.org/abs/2202.02326) | [詳細](papers/03-training-and-experiments/2202.02326-training-reproducible-deep-learning.md) |
| 2021 | Asset Management in Machine Learning: A Survey | Samuel Idowu 他 | [2102.06919](https://arxiv.org/abs/2102.06919) | [詳細](papers/03-training-and-experiments/2102.06919-asset-management-ml-survey.md) |
| 2021 | MLDev: Data Science Experiment Automation and Reproducibility Software | Anton Khritankov 他 | [2107.12322](https://arxiv.org/abs/2107.12322) | [詳細](papers/03-training-and-experiments/2107.12322-mldev-experiment-automation.md) |
| 2021 | The challenge of reproducible ML: an empirical study on the impact of bugs | Emilio Rivera-Landos 他 | [2109.03991](https://arxiv.org/abs/2109.03991) | [詳細](papers/03-training-and-experiments/2109.03991-reproducible-ml-bugs-study.md) |
| 2021 | Tribuo: Machine Learning with Provenance in Java | Adam Pocock | [2110.03022](https://arxiv.org/abs/2110.03022) | [詳細](papers/03-training-and-experiments/2110.03022-tribuo-provenance-java.md) |
| 2021 | mlf-core: a framework for deterministic machine learning | Lukas Heumos 他 | [2104.07651](https://arxiv.org/abs/2104.07651) | [詳細](papers/03-training-and-experiments/2104.07651-mlf-core-deterministic-ml.md) |
| 2020 | A Scalable and Cloud-Native Hyperparameter Tuning System | Johnu George 他 | [2006.02085](https://arxiv.org/abs/2006.02085) | [詳細](papers/03-training-and-experiments/2006.02085-cloud-native-hyperparameter-tuning.md) |
| 2020 | Amazon SageMaker Automatic Model Tuning: Scalable Gradient-Free Optimization | Valerio Perrone 他 | [2012.08489](https://arxiv.org/abs/2012.08489) | [詳細](papers/03-training-and-experiments/2012.08489-sagemaker-automatic-model-tuning.md) |
| 2020 | Workflow Provenance in the Lifecycle of Scientific Machine Learning | Renan Souza 他 | [2010.00330](https://arxiv.org/abs/2010.00330) | [詳細](papers/03-training-and-experiments/2010.00330-workflow-provenance-scientific-ml.md) |
| 2020 | dagger: A Python Framework for Reproducible Machine Learning Experiment Orchestration | Michela Paganini 他 | [2006.07484](https://arxiv.org/abs/2006.07484) | [詳細](papers/03-training-and-experiments/2006.07484-dagger-experiment-orchestration.md) |
| 2019 | Auptimizer -- an Extensible, Open-Source Framework for Hyperparameter Tuning | Jiayi Liu 他 | [1911.02522](https://arxiv.org/abs/1911.02522) | [詳細](papers/03-training-and-experiments/1911.02522-auptimizer-hyperparameter-tuning.md) |
| 2019 | Improving Reproducible Deep Learning Workflows with DeepDIVA | Michele Alberti 他 | [1906.04736](https://arxiv.org/abs/1906.04736) | [詳細](papers/03-training-and-experiments/1906.04736-deepdiva-reproducible-deep-learning-workflows.md) |
| 2019 | Provenance Data in the Machine Learning Lifecycle in Computational Science and Engineering | Renan Souza 他 | [1910.04223](https://arxiv.org/abs/1910.04223) | [詳細](papers/03-training-and-experiments/1910.04223-provenance-data-ml-lifecycle.md) |
| 2019 | SysML'19 demo: customizable and reusable Collective Knowledge pipelines to automate and reproduce machine learning experiments | Grigori Fursin | [1904.00324](https://arxiv.org/abs/1904.00324) | [詳細](papers/03-training-and-experiments/1904.00324-collective-knowledge-pipelines.md) |
| 2018 | A System for Massively Parallel Hyperparameter Tuning | Liam Li 他 | [1810.05934](https://arxiv.org/abs/1810.05934) | [詳細](papers/03-training-and-experiments/1810.05934-massively-parallel-hyperparameter-tuning.md) |
| 2018 | Building a Reproducible Machine Learning Pipeline | Peter Sugimura 他 | [1810.04570](https://arxiv.org/abs/1810.04570) | [詳細](papers/03-training-and-experiments/1810.04570-reproducible-ml-pipeline.md) |
| 2018 | Orchestrate: Infrastructure for Enabling Parallelism during Hyperparameter Optimization | Alexandra Johnson 他 | [1812.07751](https://arxiv.org/abs/1812.07751) | [詳細](papers/03-training-and-experiments/1812.07751-orchestrate-hyperparameter-optimization.md) |

### 04. パイプライン自動化・継続学習 (`04-pipeline-automation`、34件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Agent Stack for ML Training Lifecycle: Generation, Validation, and Optimization | Jaideep Ray 他 | [2611.00384](https://arxiv.org/abs/2611.00384) | [詳細](papers/04-pipeline-automation/2611.00384-agent-stack-ml-training-lifecycle.md) |
| 2026 | Agentic Self-Healing for Data and AI Pipelines: An Affordable Vendor-Agnostic Architecture using Open-Source Software | Solomon Eshun 他 | [2608.01955](https://arxiv.org/abs/2608.01955) | [詳細](papers/04-pipeline-automation/2608.01955-agentic-self-healing-pipelines.md) |
| 2026 | CTML: A Comprehensive Framework for Continuous Testing in Machine Learning Operations | Bestoun S. Ahmed | [2610.12515](https://arxiv.org/abs/2610.12515) | [詳細](papers/04-pipeline-automation/2610.12515-ctml-continuous-testing-framework.md) |
| 2026 | Characterizing and Predicting the Longest CI Builds in Machine Learning Projects | Yonghui Huang 他 | [2611.00667](https://arxiv.org/abs/2611.00667) | [詳細](papers/04-pipeline-automation/2611.00667-longest-ci-builds-ml-projects.md) |
| 2026 | Event-Driven ML Pipeline Orchestration for Manufacturing: An AWS Industry Experience | Zhengyang \Cissy\ Gu 他 | [2610.06890](https://arxiv.org/abs/2610.06890) | [詳細](papers/04-pipeline-automation/2610.06890-event-driven-ml-pipeline-orchestration.md) |
| 2026 | FastCI: Efficient GPU-Intensive CI for LLM Training Frameworks | Tianshuo Qiao 他 | [2610.01967](https://arxiv.org/abs/2610.01967) | [詳細](papers/04-pipeline-automation/2610.01967-fastci-gpu-ci.md) |
| 2026 | Robust and Reliable AI for Predictive Quality in Semiconductor Materials Manufacturing with MLOps and Uncertainty Quantification | Min Gao 他 | [2605.07752](https://arxiv.org/abs/2605.07752) | [詳細](papers/04-pipeline-automation/2605.07752-semiconductor-quality-mlops-study.md) |
| 2026 | Think it, Run it: Autonomous ML pipeline generation via self-healing multi-agent AI | Adela Bara 他 | [2604.27096](https://arxiv.org/abs/2604.27096) | [詳細](papers/04-pipeline-automation/2604.27096-autonomous-ml-pipeline-generation.md) |
| 2026 | Trustworthy Self-Composable Big-Data-as-a-Service: An LLM-Orchestrated Multi-Agent Framework for Automated Data Engineering, AutoML, MLOps Deployment, and Drift-Aware Lifecycle Optimization | Aueaphum Aueawatthanaphisut 他 | [2606.17915](https://arxiv.org/abs/2606.17915) | [詳細](papers/04-pipeline-automation/2606.17915-llm-orchestrated-mlops-framework.md) |
| 2026 | Validation-Gated ML Pipeline Synthesis with Expert-Grounded Self-Evolving Skills | Zixiao Zhao 他 | [2611.04180](https://arxiv.org/abs/2611.04180) | [詳細](papers/04-pipeline-automation/2611.04180-validation-gated-pipeline-synthesis.md) |
| 2025 | A Multi-Criteria Automated MLOps Pipeline for Cost-Effective Cloud-Based Classifier Retraining in Response to Data Distribution Shifts | Emmanuel K. Katalay 他 | [2512.11541](https://arxiv.org/abs/2512.11541) | [詳細](papers/04-pipeline-automation/2512.11541-automated-mlops-retraining-pipeline.md) |
| 2025 | Continuous Integration Practices in Machine Learning Projects: The Practitioners` Perspective | João Helis Bernardo 他 | [2502.17378](https://arxiv.org/abs/2502.17378) | [詳細](papers/04-pipeline-automation/2502.17378-ci-practices-ml-projects.md) |
| 2025 | HarmonE: A Self-Adaptive Approach to Architecting Sustainable MLOps | Hiya Bhatt 他 | [2505.13693](https://arxiv.org/abs/2505.13693) | [詳細](papers/04-pipeline-automation/2505.13693-harmone-self-adaptive-mlops.md) |
| 2025 | Making a Pipeline Production-Ready: Challenges and Lessons Learned in the Healthcare Domain | Daniel Angelo Esteves Lawand 他 | [2506.06946](https://arxiv.org/abs/2506.06946) | [詳細](papers/04-pipeline-automation/2506.06946-production-ready-pipeline-healthcare.md) |
| 2025 | PDx -- Adaptive Credit Risk Forecasting Model in Digital Lending using Machine Learning Operations | Sultan Amed 他 | [2512.22305](https://arxiv.org/abs/2512.22305) | [詳細](papers/04-pipeline-automation/2512.22305-pdx-credit-risk-mlops.md) |
| 2025 | SmartMLOps Studio: Design of an LLM-Integrated IDE with Automated MLOps Pipelines for Model Development and Monitoring | Jiawei Jin 他 | [2511.01850](https://arxiv.org/abs/2511.01850) | [詳細](papers/04-pipeline-automation/2511.01850-smartmlops-studio.md) |
| 2024 | An Efficient Model Maintenance Approach for MLOps | Forough Majidi 他 | [2412.04657](https://arxiv.org/abs/2412.04657) | [詳細](papers/04-pipeline-automation/2412.04657-efficient-model-maintenance-mlops.md) |
| 2024 | Automating the Training and Deployment of Models in MLOps by Integrating Systems with Machine Learning | Penghao Liang 他 | [2405.09819](https://arxiv.org/abs/2405.09819) | [詳細](papers/04-pipeline-automation/2405.09819-automating-training-deployment-mlops.md) |
| 2024 | Couler: Unified Machine Learning Workflow Optimization in Cloud | Xiaoda Wang 他 | [2403.07608](https://arxiv.org/abs/2403.07608) | [詳細](papers/04-pipeline-automation/2403.07608-couler-workflow-optimization-cloud.md) |
| 2024 | Empirical Analysis on CI/CD Pipeline Evolution in Machine Learning Projects | Dhia Elhaq Rzig 他 | [2403.12199](https://arxiv.org/abs/2403.12199) | [詳細](papers/04-pipeline-automation/2403.12199-cicd-pipeline-evolution-ml.md) |
| 2024 | How do Machine Learning Projects use Continuous Integration Practices? An Empirical Study on GitHub Actions | João Helis Bernardo 他 | [2403.09547](https://arxiv.org/abs/2403.09547) | [詳細](papers/04-pipeline-automation/2403.09547-ml-projects-ci-practices-github.md) |
| 2024 | Trimming the Risk: Towards Reliable Continuous Training for Deep Learning Inspection Systems | Altaf Allah Abbassi 他 | [2409.09108](https://arxiv.org/abs/2409.09108) | [詳細](papers/04-pipeline-automation/2409.09108-trimming-risk-continuous-training.md) |
| 2023 | Modyn: Data-Centric Machine Learning Pipeline Orchestration | Maximilian Böther 他 | [2312.06254](https://arxiv.org/abs/2312.06254) | [詳細](papers/04-pipeline-automation/2312.06254-modyn-pipeline-orchestration.md) |
| 2023 | Multiversion Hindsight Logging for Continuous Training | Rolando Garcia 他 | [2310.07898](https://arxiv.org/abs/2310.07898) | [詳細](papers/04-pipeline-automation/2310.07898-multiversion-hindsight-logging.md) |
| 2023 | Reasonable Scale Machine Learning with Open-Source Metaflow | Jacopo Tagliabue 他 | [2303.11761](https://arxiv.org/abs/2303.11761) | [詳細](papers/04-pipeline-automation/2303.11761-metaflow-open-source-ml.md) |
| 2023 | The Pipeline for the Continuous Development of Artificial Intelligence Models -- Current State of Research and Practice | Monika Steidl 他 | [2301.09001](https://arxiv.org/abs/2301.09001) | [詳細](papers/04-pipeline-automation/2301.09001-continuous-development-ai-pipeline.md) |
| 2022 | A Preliminary Investigation of MLOps Practices in GitHub | Fabio Calefato 他 | [2209.11453](https://arxiv.org/abs/2209.11453) | [詳細](papers/04-pipeline-automation/2209.11453-mlops-practices-github.md) |
| 2022 | Continual-Learning-as-a-Service (CLaaS): On-Demand Efficient Adaptation of Predictive Models | Rudy Semola 他 | [2206.06957](https://arxiv.org/abs/2206.06957) | [詳細](papers/04-pipeline-automation/2206.06957-continual-learning-as-a-service.md) |
| 2022 | Continuous Deep Learning: A Workflow to Bring Models into Production | Janosch Baltensperger 他 | [2208.12308](https://arxiv.org/abs/2208.12308) | [詳細](papers/04-pipeline-automation/2208.12308-continuous-deep-learning-workflow.md) |
| 2022 | On Continuous Integration / Continuous Delivery for Automated Deployment of Machine Learning Models using MLOps | Satvik Garg 他 | [2202.03541](https://arxiv.org/abs/2202.03541) | [詳細](papers/04-pipeline-automation/2202.03541-cicd-automated-deployment-mlops.md) |
| 2021 | MLOps Challenges in Multi-Organization Setup: Experiences from Two Real-World Cases | Tuomas Granlund 他 | [2103.08937](https://arxiv.org/abs/2103.08937) | [詳細](papers/04-pipeline-automation/2103.08937-mlops-multi-organization-cases.md) |
| 2019 | Continual Learning in Practice | Tom Diethe 他 | [1903.05202](https://arxiv.org/abs/1903.05202) | [詳細](papers/04-pipeline-automation/1903.05202-continual-learning-in-practice.md) |
| 2019 | Continuous Integration of Machine Learning Models with ease.ml/ci: Towards a Rigorous Yet Practical Treatment | Cedric Renggli 他 | [1903.00278](https://arxiv.org/abs/1903.00278) | [詳細](papers/04-pipeline-automation/1903.00278-ease-ml-ci-continuous-integration.md) |
| 2018 | Castor: Contextual IoT Time Series Data and Model Management at Scale | Bei Chen 他 | [1811.08566](https://arxiv.org/abs/1811.08566) | [詳細](papers/04-pipeline-automation/1811.08566-castor-iot-model-management.md) |

### 05. デプロイ・推論提供 (`05-deployment-and-serving`、35件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Architecturally Significant MLOps Guidelines for ML Model Integration and Deployment: a Gray Literature Review | Faezeh Amou Najafabad 他 | [2606.06535](https://arxiv.org/abs/2606.06535) | [詳細](papers/05-deployment-and-serving/2606.06535-ml-model-integration-deployment-guidelines.md) |
| 2026 | EdgeServing: Deadline-Aware Multi-DNN Serving at the Edge | Jiahe Cao 他 | [2605.05527](https://arxiv.org/abs/2605.05527) | [詳細](papers/05-deployment-and-serving/2605.05527-edgeserving-deadline-aware-multi-dnn.md) |
| 2026 | Load Testing for Machine Learning Model Serving Systems at Scale | Amr S. Abdelfattah 他 | [2606.22013](https://arxiv.org/abs/2606.22013) | [詳細](papers/05-deployment-and-serving/2606.22013-load-testing-model-serving.md) |
| 2025 | EdgeMLOps: Operationalizing ML models with Cumulocity IoT and thin-edge.io for Visual quality Inspection | Kanishk Chaturvedi 他 | [2501.17062](https://arxiv.org/abs/2501.17062) | [詳細](papers/05-deployment-and-serving/2501.17062-edgemlops-iot-visual-inspection.md) |
| 2025 | OCTOPINF: Workload-Aware Inference Serving for Edge Video Analytics | Thanh-Tung Nguyen 他 | [2502.01277](https://arxiv.org/abs/2502.01277) | [詳細](papers/05-deployment-and-serving/2502.01277-octopinf-edge-inference-serving.md) |
| 2025 | Reinforcement Learning for Machine Learning Model Deployment: Evaluating Multi-Armed Bandits in ML Ops Environments | S. Aaron McClendon 他 | [2503.22595](https://arxiv.org/abs/2503.22595) | [詳細](papers/05-deployment-and-serving/2503.22595-rl-model-deployment-bandits.md) |
| 2025 | SuperSONIC: Cloud-Native Infrastructure for ML Inferencing | Dmitry Kondratyev 他 | [2506.20657](https://arxiv.org/abs/2506.20657) | [詳細](papers/05-deployment-and-serving/2506.20657-supersonic-cloud-native-ml-inferencing.md) |
| 2024 | A Tale of Two Scales: Reconciling Horizontal and Vertical Scaling for Inference Serving Systems | Kamran Razavi 他 | [2407.14843](https://arxiv.org/abs/2407.14843) | [詳細](papers/05-deployment-and-serving/2407.14843-tale-two-scales-inference-serving.md) |
| 2024 | CascadeServe: Unlocking Model Cascades for Inference Serving | Ferdi Kossmann 他 | [2406.14424](https://arxiv.org/abs/2406.14424) | [詳細](papers/05-deployment-and-serving/2406.14424-cascadeserve-inference-serving.md) |
| 2024 | ElasticRec: A Microservice-based Model Serving Architecture Enabling Elastic Resource Scaling for Recommendation Models | Yujeong Choi 他 | [2406.06955](https://arxiv.org/abs/2406.06955) | [詳細](papers/05-deployment-and-serving/2406.06955-elasticrec-model-serving.md) |
| 2024 | KModels: Unlocking AI for Business Applications | Roy Abitbol 他 | [2409.05919](https://arxiv.org/abs/2409.05919) | [詳細](papers/05-deployment-and-serving/2409.05919-kmodels-business-applications.md) |
| 2024 | Loki: A System for Serving ML Inference Pipelines with Hardware and Accuracy Scaling | Sohaib Ahmad 他 | [2407.03583](https://arxiv.org/abs/2407.03583) | [詳細](papers/05-deployment-and-serving/2407.03583-loki-ml-inference-serving.md) |
| 2024 | On the Cost of Model-Serving Frameworks: An Experimental Evaluation | Pasquale De Rosa 他 | [2411.10337](https://arxiv.org/abs/2411.10337) | [詳細](papers/05-deployment-and-serving/2411.10337-cost-model-serving-frameworks.md) |
| 2024 | On the Impact of Black-box Deployment Strategies for Edge AI on Latency and Model Performance | Jaskirat Singh 他 | [2403.17154](https://arxiv.org/abs/2403.17154) | [詳細](papers/05-deployment-and-serving/2403.17154-black-box-deployment-edge-ai.md) |
| 2024 | Reusable MLOps: Reusable Deployment, Reusable Infrastructure and Hot-Swappable Machine Learning models and services | Deven Panchal 他 | [2403.00787](https://arxiv.org/abs/2403.00787) | [詳細](papers/05-deployment-and-serving/2403.00787-reusable-mlops-hot-swappable-models.md) |
| 2023 | A Survey of Serverless Machine Learning Model Inference | Kamil Kojs | [2311.13587](https://arxiv.org/abs/2311.13587) | [詳細](papers/05-deployment-and-serving/2311.13587-serverless-ml-inference-survey.md) |
| 2023 | AlpaServe: Statistical Multiplexing with Model Parallelism for Deep Learning Serving | Zhuohan Li 他 | [2302.11665](https://arxiv.org/abs/2302.11665) | [詳細](papers/05-deployment-and-serving/2302.11665-alpaserve-model-serving.md) |
| 2023 | An Empirical Study of Pre-Trained Model Reuse in the Hugging Face Deep Learning Model Registry | Wenxin Jiang 他 | [2303.02552](https://arxiv.org/abs/2303.02552) | [詳細](papers/05-deployment-and-serving/2303.02552-huggingface-model-reuse-study.md) |
| 2023 | EdgeServe: A Streaming System for Decentralized Model Serving | Ted Shaowang 他 | [2303.08028](https://arxiv.org/abs/2303.08028) | [詳細](papers/05-deployment-and-serving/2303.08028-edgeserve-decentralized-serving.md) |
| 2023 | MGit: A Model Versioning and Management System | Wei Hao 他 | [2307.07507](https://arxiv.org/abs/2307.07507) | [詳細](papers/05-deployment-and-serving/2307.07507-mgit-model-versioning-system.md) |
| 2023 | Torpor: GPU-Enabled Serverless Computing for Low-Latency, Resource-Efficient Inference | Minchen Yu 他 | [2306.03622](https://arxiv.org/abs/2306.03622) | [詳細](papers/05-deployment-and-serving/2306.03622-torpor-serverless-gpu-inference.md) |
| 2022 | A VM/Containerized Approach for Scaling TinyML Applications | Meelis Lootus 他 | [2202.05057](https://arxiv.org/abs/2202.05057) | [詳細](papers/05-deployment-and-serving/2202.05057-tinyml-vm-containerized-scaling.md) |
| 2022 | TinyMLOps: Operational Challenges for Widespread Edge AI Adoption | Sam Leroux 他 | [2203.10923](https://arxiv.org/abs/2203.10923) | [詳細](papers/05-deployment-and-serving/2203.10923-tinymlops-edge-operations.md) |
| 2021 | ML-EXray: Visibility into ML Deployment on the Edge | Hang Qiu 他 | [2111.04779](https://arxiv.org/abs/2111.04779) | [詳細](papers/05-deployment-and-serving/2111.04779-ml-exray-edge-deployment-visibility.md) |
| 2021 | ModelCI-e: Enabling Continual Learning in Deep Learning Serving Systems | Yizheng Huang 他 | [2106.03122](https://arxiv.org/abs/2106.03122) | [詳細](papers/05-deployment-and-serving/2106.03122-modelci-e-continual-learning-serving.md) |
| 2021 | SOLIS -- The MLOps journey from data acquisition to actionable insights | Razvan Ciobanu 他 | [2112.11925](https://arxiv.org/abs/2112.11925) | [詳細](papers/05-deployment-and-serving/2112.11925-solis-mlops-journey.md) |
| 2021 | SensiX++: Bringing MLOPs and Multi-tenant Model Serving to Sensory Edge Devices | Chulhong Min 他 | [2109.03947](https://arxiv.org/abs/2109.03947) | [詳細](papers/05-deployment-and-serving/2109.03947-sensixpp-edge-model-serving.md) |
| 2021 | Serverless Data Science -- Are We There Yet? A Case Study of Model Serving | Yuncheng Wu 他 | [2103.02958](https://arxiv.org/abs/2103.02958) | [詳細](papers/05-deployment-and-serving/2103.02958-serverless-data-science-serving.md) |
| 2020 | MLModelCI: An Automatic Cloud Platform for Efficient MLaaS | Huaizheng Zhang 他 | [2006.05096](https://arxiv.org/abs/2006.05096) | [詳細](papers/05-deployment-and-serving/2006.05096-mlmodelci-cloud-mlas-platform.md) |
| 2020 | Serverless inferencing on Kubernetes | Clive Cox 他 | [2007.07366](https://arxiv.org/abs/2007.07366) | [詳細](papers/05-deployment-and-serving/2007.07366-serverless-inferencing-kubernetes.md) |
| 2020 | Serving DNNs like Clockwork: Performance Predictability from the Bottom Up | Arpan Gujarati 他 | [2006.02464](https://arxiv.org/abs/2006.02464) | [詳細](papers/05-deployment-and-serving/2006.02464-clockwork-dnn-serving.md) |
| 2019 | INFaaS: A Model-less and Managed Inference Serving System | Francisco Romero 他 | [1905.13348](https://arxiv.org/abs/1905.13348) | [詳細](papers/05-deployment-and-serving/1905.13348-infaas-model-less-inference-serving.md) |
| 2018 | PRETZEL: Opening the Black Box of Machine Learning Prediction Serving Systems | Yunseong Lee 他 | [1810.06115](https://arxiv.org/abs/1810.06115) | [詳細](papers/05-deployment-and-serving/1810.06115-pretzel-prediction-serving.md) |
| 2017 | TensorFlow-Serving: Flexible, High-Performance ML Serving | Christopher Olston 他 | [1712.06139](https://arxiv.org/abs/1712.06139) | [詳細](papers/05-deployment-and-serving/1712.06139-tensorflow-serving.md) |
| 2016 | Clipper: A Low-Latency Online Prediction Serving System | Daniel Crankshaw 他 | [1612.03079](https://arxiv.org/abs/1612.03079) | [詳細](papers/05-deployment-and-serving/1612.03079-clipper-prediction-serving.md) |

### 06. 監視・可観測性 (`06-monitoring-and-observability`、34件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Drift-to-Action Controllers: Budgeted Interventions with Online Risk Certificates | Ismail Lamaakal 他 | [2603.08578](https://arxiv.org/abs/2603.08578) | [詳細](papers/06-monitoring-and-observability/2603.08578-drift-to-action-controllers.md) |
| 2026 | DriftGuard: A Hierarchical Framework for Concept Drift Detection and Remediation in Supply Chain Forecasting | Shahnawaz Alam 他 | [2601.08928](https://arxiv.org/abs/2601.08928) | [詳細](papers/06-monitoring-and-observability/2601.08928-driftguard-concept-drift-framework.md) |
| 2026 | Monitoring Machine Learning Systems in Production: A Multivocal Literature Review | Hira Naveed 他 | [2611.23293](https://arxiv.org/abs/2611.23293) | [詳細](papers/06-monitoring-and-observability/2611.23293-monitoring-ml-production-review.md) |
| 2026 | Multi-objective drift-aware MLOps agent for model retraining | Kumuda Valli V 他 | [2611.10313](https://arxiv.org/abs/2611.10313) | [詳細](papers/06-monitoring-and-observability/2611.10313-drift-aware-mlops-retraining-agent.md) |
| 2026 | Retrain, Alert, or Rollback? A Three-Response Decision Framework for Production ML Under Concept Drift | Ali Sadeghian 他 | [2611.02251](https://arxiv.org/abs/2611.02251) | [詳細](papers/06-monitoring-and-observability/2611.02251-retrain-alert-rollback-framework.md) |
| 2026 | When to Retrain: An Empirical Study of Retraining Policies for Streaming ML Under Concept Drift, Budget, and Latency Constraints | Sawan Dasari | [2608.19488](https://arxiv.org/abs/2608.19488) | [詳細](papers/06-monitoring-and-observability/2608.19488-when-to-retrain-streaming-ml.md) |
| 2025 | AgentSight: System-Level Observability for AI Agents Using eBPF | Yusheng Zheng 他 | [2508.02736](https://arxiv.org/abs/2508.02736) | [詳細](papers/06-monitoring-and-observability/2508.02736-agentsight-agent-observability.md) |
| 2025 | Explain and Monitor Deep Learning Models for Computer Vision using Obz AI | Neo Christopher Chung 他 | [2508.18188](https://arxiv.org/abs/2508.18188) | [詳細](papers/06-monitoring-and-observability/2508.18188-obzai-explainable-model-monitoring.md) |
| 2025 | From Tea Leaves to System Maps: A Survey and Framework on Context-aware Machine Learning Monitoring | Joran Leest 他 | [2506.10770](https://arxiv.org/abs/2506.10770) | [詳細](papers/06-monitoring-and-observability/2506.10770-context-aware-ml-monitoring-framework.md) |
| 2025 | MLOps Monitoring at Scale for Digital Platforms | Yu Jeffrey Hu 他 | [2504.16789](https://arxiv.org/abs/2504.16789) | [詳細](papers/06-monitoring-and-observability/2504.16789-mlops-monitoring-at-scale.md) |
| 2025 | Model Monitoring: A General Framework with an Application to Non-life Insurance Pricing | Alexej Brauer 他 | [2510.04556](https://arxiv.org/abs/2510.04556) | [詳細](papers/06-monitoring-and-observability/2510.04556-model-monitoring-general-framework.md) |
| 2025 | Monitoring Deployed AI Systems in Health Care | Timothy Keyes 他 | [2512.09048](https://arxiv.org/abs/2512.09048) | [詳細](papers/06-monitoring-and-observability/2512.09048-monitoring-deployed-ai-healthcare.md) |
| 2025 | Monitoring Machine Learning Systems: A Multivocal Literature Review | Hira Naveed 他 | [2509.14294](https://arxiv.org/abs/2509.14294) | [詳細](papers/06-monitoring-and-observability/2509.14294-monitoring-ml-systems-review.md) |
| 2025 | Monitoring and Observability of Machine Learning Systems: Current Practices and Gaps | Joran Leest 他 | [2510.24142](https://arxiv.org/abs/2510.24142) | [詳細](papers/06-monitoring-and-observability/2510.24142-monitoring-observability-practices-gaps.md) |
| 2025 | Understanding Practitioners Perspectives on Monitoring Machine Learning Systems | Hira Naveed 他 | [2509.25195](https://arxiv.org/abs/2509.25195) | [詳細](papers/06-monitoring-and-observability/2509.25195-practitioner-perspectives-monitoring.md) |
| 2024 | AgentOps: Enabling Observability of LLM Agents | Liming Dong 他 | [2411.05285](https://arxiv.org/abs/2411.05285) | [詳細](papers/06-monitoring-and-observability/2411.05285-agentops-llm-agent-observability.md) |
| 2024 | Expert-Driven Monitoring of Operational ML Models | Joran Leest 他 | [2401.11993](https://arxiv.org/abs/2401.11993) | [詳細](papers/06-monitoring-and-observability/2401.11993-expert-driven-ml-monitoring.md) |
| 2024 | McUDI: Model-Centric Unsupervised Degradation Indicator for Failure Prediction AIOps Solutions | Lorena Poenaru-Olaru 他 | [2401.14093](https://arxiv.org/abs/2401.14093) | [詳細](papers/06-monitoring-and-observability/2401.14093-mcudi-degradation-indicator.md) |
| 2024 | Monitoring Machine Learning Forecasts for Platform Data Streams | Jeroen Rombouts 他 | [2401.09144](https://arxiv.org/abs/2401.09144) | [詳細](papers/06-monitoring-and-observability/2401.09144-monitoring-ml-forecasts-streams.md) |
| 2024 | Time to Retrain? Detecting Concept Drifts in Machine Learning Systems | Tri Minh Triet Pham 他 | [2410.09190](https://arxiv.org/abs/2410.09190) | [詳細](papers/06-monitoring-and-observability/2410.09190-cdseer-drift-detection-retraining.md) |
| 2023 | A Framework for Monitoring and Retraining Language Models in Real-World Applications | Jaykumar Kasundra 他 | [2311.09930](https://arxiv.org/abs/2311.09930) | [詳細](papers/06-monitoring-and-observability/2311.09930-monitoring-retraining-language-models.md) |
| 2023 | AlerTiger: Deep Learning for AI Model Health Monitoring at LinkedIn | Zhentao Xu 他 | [2306.01977](https://arxiv.org/abs/2306.01977) | [詳細](papers/06-monitoring-and-observability/2306.01977-alertiger-model-health-monitoring.md) |
| 2023 | Drifter: Efficient Online Feature Monitoring for Improved Data Integrity in Large-Scale Recommendation Systems | Blaž Škrlj 他 | [2309.08617](https://arxiv.org/abs/2309.08617) | [詳細](papers/06-monitoring-and-observability/2309.08617-drifter-online-feature-monitoring.md) |
| 2023 | Monitoring and Adapting ML Models on Mobile Devices | Wei Hao 他 | [2305.07772](https://arxiv.org/abs/2305.07772) | [詳細](papers/06-monitoring-and-observability/2305.07772-monitoring-adapting-mobile-ml.md) |
| 2022 | A Human-Centric Take on Model Monitoring | Murtuza N Shergadwala 他 | [2206.02868](https://arxiv.org/abs/2206.02868) | [詳細](papers/06-monitoring-and-observability/2206.02868-human-centric-model-monitoring.md) |
| 2022 | A monitoring framework for deployed machine learning models with supply chain examples | Bradley Eck 他 | [2211.06239](https://arxiv.org/abs/2211.06239) | [詳細](papers/06-monitoring-and-observability/2211.06239-monitoring-framework-deployed-models.md) |
| 2021 | Amazon SageMaker Model Monitor: A System for Real-Time Insights into Deployed Machine Learning Models | David Nigenda 他 | [2111.13657](https://arxiv.org/abs/2111.13657) | [詳細](papers/06-monitoring-and-observability/2111.13657-sagemaker-model-monitor.md) |
| 2021 | MLDemon: Deployment Monitoring for Machine Learning Systems | Antonio Ginart 他 | [2104.13621](https://arxiv.org/abs/2104.13621) | [詳細](papers/06-monitoring-and-observability/2104.13621-mldemon-deployment-monitoring.md) |
| 2021 | Towards Observability for Production Machine Learning Pipelines | Shreya Shankar 他 | [2108.13557](https://arxiv.org/abs/2108.13557) | [詳細](papers/06-monitoring-and-observability/2108.13557-observability-production-ml-pipelines.md) |
| 2020 | Model Assertions for Monitoring and Improving ML Models | Daniel Kang 他 | [2003.01668](https://arxiv.org/abs/2003.01668) | [詳細](papers/06-monitoring-and-observability/2003.01668-model-assertions-monitoring.md) |
| 2020 | Monitoring and explainability of models in production | Janis Klaise 他 | [2007.06299](https://arxiv.org/abs/2007.06299) | [詳細](papers/06-monitoring-and-observability/2007.06299-monitoring-explainability-production.md) |
| 2019 | Automatic Model Monitoring for Data Streams | Fábio Pinto 他 | [1908.04240](https://arxiv.org/abs/1908.04240) | [詳細](papers/06-monitoring-and-observability/1908.04240-automatic-model-monitoring-streams.md) |
| 2019 | ML Health: Fitness Tracking for Production Models | Sindhu Ghanta 他 | [1902.02808](https://arxiv.org/abs/1902.02808) | [詳細](papers/06-monitoring-and-observability/1902.02808-ml-health-fitness-tracking.md) |
| 2019 | Overton: A Data System for Monitoring and Improving Machine-Learned Products | Christopher Ré 他 | [1909.05372](https://arxiv.org/abs/1909.05372) | [詳細](papers/06-monitoring-and-observability/1909.05372-overton-ml-monitoring-system.md) |

### 07. ガバナンス・セキュリティ・準拠 (`07-governance-security-compliance`、31件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | A governance horizon for ethical-use constraints in open-weight AI models | Weiwei Xu 他 | [2605.24383](https://arxiv.org/abs/2605.24383) | [詳細](papers/07-governance-security-compliance/2605.24383-open-weight-ai-governance-audit.md) |
| 2026 | AEGIS: An Operational Infrastructure for Post-Market Governance of Adaptive Medical AI Under US and EU Regulations | Fardin Afdideh 他 | [2603.22322](https://arxiv.org/abs/2603.22322) | [詳細](papers/07-governance-security-compliance/2603.22322-aegis-post-market-governance.md) |
| 2026 | AI Supply Chain Galaxy: 3D Visual Analytics for License Compliance | Weiru Han 他 | [2606.16292](https://arxiv.org/abs/2606.16292) | [詳細](papers/07-governance-security-compliance/2606.16292-ai-supply-chain-license-compliance.md) |
| 2026 | AI Trust OS -- A Continuous Governance Framework for Autonomous AI Observability and Zero-Trust Compliance in Enterprise Environments | Eranga Bandara 他 | [2604.04749](https://arxiv.org/abs/2604.04749) | [詳細](papers/07-governance-security-compliance/2604.04749-ai-trust-os-governance.md) |
| 2026 | AIGen: Automating AI Bill of Materials Generation Through Hybrid MLOps Integration | Federica Pepe 他 | [2607.26652](https://arxiv.org/abs/2607.26652) | [詳細](papers/07-governance-security-compliance/2607.26652-aigen-ai-bom-generation.md) |
| 2026 | Ethical and Explainable AI in Reusable MLOps Pipelines | Rakib Hossain 他 | [2603.03341](https://arxiv.org/abs/2603.03341) | [詳細](papers/07-governance-security-compliance/2603.03341-ethical-explainable-reusable-mlops.md) |
| 2026 | Fine-Grained Traceability for Transparent ML Pipelines | Liping Chen 他 | [2601.14971](https://arxiv.org/abs/2601.14971) | [詳細](papers/07-governance-security-compliance/2601.14971-fine-grained-traceability-ml-pipelines.md) |
| 2026 | Governance-as-Code: Translating EU AI Act Technical Requirements into Executable Compliance Pipelines for Generative AI Systems | Rudrendu Kumar Paul 他 | [2609.20016](https://arxiv.org/abs/2609.20016) | [詳細](papers/07-governance-security-compliance/2609.20016-governance-as-code-eu-ai-act.md) |
| 2026 | Making AI Compliance Evidence Machine-Readable | Rodrigo Cilla Ugarte 他 | [2604.13767](https://arxiv.org/abs/2604.13767) | [詳細](papers/07-governance-security-compliance/2604.13767-compliance-evidence-machine-readable.md) |
| 2026 | Operational AI Deployment Assurance: Governance-State Orchestration Under Threshold-Sensitive Deployment Conditions -- A Governance Framework for High-Stakes AI Systems | Khalid Adnan Alsayed | [2605.27827](https://arxiv.org/abs/2605.27827) | [詳細](papers/07-governance-security-compliance/2605.27827-operational-ai-deployment-assurance.md) |
| 2026 | Operationalising Artificial Intelligence Bills of Materials (AIBOMs) for Verifiable AI Provenance and Lifecycle Assurance | Petar Radanliev 他 | [2605.19755](https://arxiv.org/abs/2605.19755) | [詳細](papers/07-governance-security-compliance/2605.19755-aiboms-ai-provenance.md) |
| 2026 | Operationalizing Responsible AI in MLOps and ML Production: A Systematic Literature Review | Hinduja Nirujan 他 | [2611.06961](https://arxiv.org/abs/2611.06961) | [詳細](papers/07-governance-security-compliance/2611.06961-operationalizing-responsible-ai-mlops.md) |
| 2026 | SecMLOps: A Comprehensive Framework for Integrating Security Throughout the MLOps Lifecycle | Xinrui Zhang 他 | [2601.10848](https://arxiv.org/abs/2601.10848) | [詳細](papers/07-governance-security-compliance/2601.10848-secmlops-lifecycle-security.md) |
| 2026 | TRACE: A Governance Framework for Measuring Explainability Debt in Production AI Systems | Harish Kant Pathak | [2610.10957](https://arxiv.org/abs/2610.10957) | [詳細](papers/07-governance-security-compliance/2610.10957-trace-explainability-debt-governance.md) |
| 2025 | Assessing High-Risk AI Systems under the EU AI Act: From Legal Requirements to Technical Verification | Alessio Buscemi 他 | [2512.13907](https://arxiv.org/abs/2512.13907) | [詳細](papers/07-governance-security-compliance/2512.13907-high-risk-ai-eu-act-verification.md) |
| 2025 | Atlas: A Framework for ML Lifecycle Provenance & Transparency | Marcin Spoczynski 他 | [2502.19567](https://arxiv.org/abs/2502.19567) | [詳細](papers/07-governance-security-compliance/2502.19567-atlas-ml-provenance-transparency.md) |
| 2025 | Enhancing Transparency and Traceability in Healthcare AI: The AI Product Passport | A. Anil Sinaci 他 | [2512.13702](https://arxiv.org/abs/2512.13702) | [詳細](papers/07-governance-security-compliance/2512.13702-ai-product-passport-healthcare.md) |
| 2025 | Towards Secure MLOps: Surveying Attacks, Mitigation Strategies, and Research Challenges | Raj Patel 他 | [2506.02032](https://arxiv.org/abs/2506.02032) | [詳細](papers/07-governance-security-compliance/2506.02032-secure-mlops-survey.md) |
| 2025 | Towards a Framework for Supporting the Ethical and Regulatory Certification of AI Systems | Fabian Kovac 他 | [2510.00084](https://arxiv.org/abs/2510.00084) | [詳細](papers/07-governance-security-compliance/2510.00084-ethical-regulatory-certification-framework.md) |
| 2025 | \"Show Me You Comply... Without Showing Me Anything\": Zero-Knowledge Software Auditing for AI-Enabled Systems | Filippo Scaramuzza 他 | [2510.26576](https://arxiv.org/abs/2510.26576) | [詳細](papers/07-governance-security-compliance/2510.26576-zk-software-auditing-ai.md) |
| 2024 | AuditMAI: Towards An Infrastructure for Continuous AI Auditing | Laura Waltersdorfer 他 | [2406.14243](https://arxiv.org/abs/2406.14243) | [詳細](papers/07-governance-security-compliance/2406.14243-auditmai-continuous-ai-auditing.md) |
| 2024 | Mitigating Downstream Model Risks via Model Provenance | Keyu Wang 他 | [2410.02230](https://arxiv.org/abs/2410.02230) | [詳細](papers/07-governance-security-compliance/2410.02230-model-provenance-downstream-risks.md) |
| 2024 | Pragmatic auditing: a pilot-driven approach for auditing Machine Learning systems | Djalel Benbouzid 他 | [2405.13191](https://arxiv.org/abs/2405.13191) | [詳細](papers/07-governance-security-compliance/2405.13191-pragmatic-auditing-ml-systems.md) |
| 2024 | Privacy-Preserving Race/Ethnicity Estimation for Algorithmic Bias Measurement in the U.S | Saikrishna Badrinarayanan 他 | [2409.04652](https://arxiv.org/abs/2409.04652) | [詳細](papers/07-governance-security-compliance/2409.04652-privacy-preserving-bias-measurement.md) |
| 2023 | Data-Centric Governance | Sean McGregor 他 | [2302.07872](https://arxiv.org/abs/2302.07872) | [詳細](papers/07-governance-security-compliance/2302.07872-data-centric-governance.md) |
| 2023 | Responsible Design Patterns for Machine Learning Pipelines | Saud Hakem Al Harbi 他 | [2306.01788](https://arxiv.org/abs/2306.01788) | [詳細](papers/07-governance-security-compliance/2306.01788-responsible-design-patterns-ml-pipelines.md) |
| 2022 | ProML: A Decentralised Platform for Provenance Management of Machine Learning Software Systems | Nguyen Khoi Tran 他 | [2206.10110](https://arxiv.org/abs/2206.10110) | [詳細](papers/07-governance-security-compliance/2206.10110-proml-decentralised-provenance.md) |
| 2022 | Responsible AI Pattern Catalogue: A Collection of Best Practices for AI Governance and Engineering | Qinghua Lu 他 | [2209.04963](https://arxiv.org/abs/2209.04963) | [詳細](papers/07-governance-security-compliance/2209.04963-responsible-ai-pattern-catalogue.md) |
| 2021 | SoK: Machine Learning Governance | Varun Chandrasekaran 他 | [2109.10870](https://arxiv.org/abs/2109.10870) | [詳細](papers/07-governance-security-compliance/2109.10870-ml-governance-sok.md) |
| 2020 | Closing the AI Accountability Gap: Defining an End-to-End Framework for Internal Algorithmic Auditing | Inioluwa Deborah Raji 他 | [2001.00973](https://arxiv.org/abs/2001.00973) | [詳細](papers/07-governance-security-compliance/2001.00973-algorithmic-auditing-framework.md) |
| 2020 | Risk Management Framework for Machine Learning Security | Jakub Breier 他 | [2012.04884](https://arxiv.org/abs/2012.04884) | [詳細](papers/07-governance-security-compliance/2012.04884-ml-security-risk-management-framework.md) |

### 08. 基盤・プラットフォーム (`08-platform-infrastructure`、33件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | BOA Constrictor: Squeezing Performance out of GPUs in the Cloud via Budget-Optimal Allocation | Zhouzi Li 他 | [2602.01404](https://arxiv.org/abs/2602.01404) | [詳細](papers/08-platform-infrastructure/2602.01404-boa-constrictor-gpu-allocation.md) |
| 2026 | Beyond Pre-Training: The Full Lifecycle of Foundation Models on HPC Systems | Dino Conciatore 他 | [2604.12599](https://arxiv.org/abs/2604.12599) | [詳細](papers/08-platform-infrastructure/2604.12599-foundation-models-hpc-lifecycle.md) |
| 2026 | SMOCS: A Streaming Framework for Simplified Deployment, Monitoring, and Optimization of ML Systems in Production | Armen Kasparian 他 | [2607.02731](https://arxiv.org/abs/2607.02731) | [詳細](papers/08-platform-infrastructure/2607.02731-smocs-streaming-ml-framework.md) |
| 2025 | AI4EOSC: a Federated Cloud Platform for Artificial Intelligence in Scientific Research | Ignacio Heredia 他 | [2512.16455](https://arxiv.org/abs/2512.16455) | [詳細](papers/08-platform-infrastructure/2512.16455-ai4eosc-federated-cloud-platform.md) |
| 2025 | Enabling Secure and Ephemeral AI Workloads in Data Mesh Environments | Chinkit Patel 他 | [2506.00352](https://arxiv.org/abs/2506.00352) | [詳細](papers/08-platform-infrastructure/2506.00352-secure-ephemeral-ai-workloads.md) |
| 2025 | Model Gateway: Management Platform for Model-Driven Drug Discovery | Yan-Shiun Wu 他 | [2512.05462](https://arxiv.org/abs/2512.05462) | [詳細](papers/08-platform-infrastructure/2512.05462-model-gateway-drug-discovery-platform.md) |
| 2025 | Model Lake: a New Alternative for Machine Learning Models Management and Governance | Moncef Garouani 他 | [2503.22754](https://arxiv.org/abs/2503.22754) | [詳細](papers/08-platform-infrastructure/2503.22754-model-lake-management-governance.md) |
| 2025 | The AI_INFN Platform: Artificial Intelligence Development in the Cloud | Lucio Anderlini 他 | [2509.22117](https://arxiv.org/abs/2509.22117) | [詳細](papers/08-platform-infrastructure/2509.22117-ai-infn-cloud-ai-platform.md) |
| 2025 | Towards Conversational AI for Human-Machine Collaborative MLOps | George Fatouros 他 | [2504.12477](https://arxiv.org/abs/2504.12477) | [詳細](papers/08-platform-infrastructure/2504.12477-conversational-ai-collaborative-mlops.md) |
| 2024 | Accelerated Cloud for Artificial Intelligence (ACAI) | Dachi Chen 他 | [2401.16791](https://arxiv.org/abs/2401.16791) | [詳細](papers/08-platform-infrastructure/2401.16791-acai-ml-platform-reproducibility.md) |
| 2024 | MLOPS in a multicloud environment: Typical Network Topology | Boyang Yan | [2407.20494](https://arxiv.org/abs/2407.20494) | [詳細](papers/08-platform-infrastructure/2407.20494-mlops-multicloud-network-topology.md) |
| 2023 | CarbonScaler: Leveraging Cloud Workload Elasticity for Optimizing Carbon-Efficiency | Walid A. Hanafy 他 | [2302.08681](https://arxiv.org/abs/2302.08681) | [詳細](papers/08-platform-infrastructure/2302.08681-carbonscaler-cloud-carbon-efficiency.md) |
| 2023 | Comparison of Autoscaling Frameworks for Containerised Machine-Learning-Applications in a Local and Cloud Environment | Christian Schroeder 他 | [2311.18659](https://arxiv.org/abs/2311.18659) | [詳細](papers/08-platform-infrastructure/2311.18659-autoscaling-ml-applications-comparison.md) |
| 2023 | Model Share AI: An Integrated Toolkit for Collaborative Machine Learning Model Development, Provenance Tracking, and Deployment in Python | Heinrich Peters 他 | [2309.15719](https://arxiv.org/abs/2309.15719) | [詳細](papers/08-platform-infrastructure/2309.15719-model-share-ai-toolkit.md) |
| 2023 | Scalable End-to-End ML Platforms: from AutoML to Self-serve | Igor L. Markov 他 | [2302.14139](https://arxiv.org/abs/2302.14139) | [詳細](papers/08-platform-infrastructure/2302.14139-scalable-end-to-end-ml-platforms.md) |
| 2023 | Towards Democratizing AI: A Comparative Analysis of AI as a Service Platforms and the Open Space for Machine Learning Approach | Dennis Rall 他 | [2311.04518](https://arxiv.org/abs/2311.04518) | [詳細](papers/08-platform-infrastructure/2311.04518-ai-as-a-service-platforms-comparison.md) |
| 2022 | Aryl: An Elastic Cluster Scheduler for Deep Learning | Jiamin Li 他 | [2202.07896](https://arxiv.org/abs/2202.07896) | [詳細](papers/08-platform-infrastructure/2202.07896-aryl-elastic-cluster-scheduler.md) |
| 2022 | Deployment of ML Models using Kubeflow on Different Cloud Providers | Aditya Pandey 他 | [2206.13655](https://arxiv.org/abs/2206.13655) | [詳細](papers/08-platform-infrastructure/2206.13655-kubeflow-deployment-cloud-providers.md) |
| 2022 | Edge Impulse: An MLOps Platform for Tiny Machine Learning | Shawn Hymel 他 | [2212.03332](https://arxiv.org/abs/2212.03332) | [詳細](papers/08-platform-infrastructure/2212.03332-edge-impulse-tinyml-platform.md) |
| 2022 | MLExchange: A web-based platform enabling exchangeable machine learning workflows for scientific studies | Zhuowen Zhao 他 | [2208.09751](https://arxiv.org/abs/2208.09751) | [詳細](papers/08-platform-infrastructure/2208.09751-mlexchange-workflow-platform.md) |
| 2022 | Open Source Vizier: Distributed Infrastructure and API for Reliable and Flexible Blackbox Optimization | Xingyou Song 他 | [2207.13676](https://arxiv.org/abs/2207.13676) | [詳細](papers/08-platform-infrastructure/2207.13676-open-source-vizier-optimization.md) |
| 2022 | Singularity: Planet-Scale, Preemptive and Elastic Scheduling of AI Workloads | Dharma Shukla 他 | [2202.07848](https://arxiv.org/abs/2202.07848) | [詳細](papers/08-platform-infrastructure/2202.07848-singularity-ai-workload-scheduling.md) |
| 2022 | Walle: An End-to-End, General-Purpose, and Large-Scale Production System for Device-Cloud Collaborative Machine Learning | Chengfei Lv 他 | [2205.14833](https://arxiv.org/abs/2205.14833) | [詳細](papers/08-platform-infrastructure/2205.14833-walle-device-cloud-ml-system.md) |
| 2021 | Apache Submarine: A Unified Machine Learning Platform Made Simple | Kai-Hsun Chen 他 | [2108.09615](https://arxiv.org/abs/2108.09615) | [詳細](papers/08-platform-infrastructure/2108.09615-apache-submarine-ml-platform.md) |
| 2021 | Design and Operation of Shared Machine Learning Clusters on Campus | Kaiqiang Xu 他 | [2110.01556](https://arxiv.org/abs/2110.01556) | [詳細](papers/08-platform-infrastructure/2110.01556-shared-ml-clusters-campus.md) |
| 2021 | Looper: An end-to-end ML platform for product decisions | Igor L. Markov 他 | [2110.07554](https://arxiv.org/abs/2110.07554) | [詳細](papers/08-platform-infrastructure/2110.07554-looper-end-to-end-ml-platform.md) |
| 2020 | CodeReef: an open platform for portable MLOps, reusable automation actions and reproducible benchmarking | Grigori Fursin 他 | [2001.07935](https://arxiv.org/abs/2001.07935) | [詳細](papers/08-platform-infrastructure/2001.07935-codereef-mlops-platform.md) |
| 2020 | Effective Elastic Scaling of Deep Learning Workloads | Vaibhav Saxena 他 | [2006.13878](https://arxiv.org/abs/2006.13878) | [詳細](papers/08-platform-infrastructure/2006.13878-elastic-scaling-deep-learning-workloads.md) |
| 2019 | DL2: A Deep Learning-driven Scheduler for Deep Learning Clusters | Yanghua Peng 他 | [1909.06040](https://arxiv.org/abs/1909.06040) | [詳細](papers/08-platform-infrastructure/1909.06040-dl2-deep-learning-scheduler.md) |
| 2019 | FfDL: A Flexible Multi-tenant Deep Learning Platform | K. R. Jayaram 他 | [1909.06526](https://arxiv.org/abs/1909.06526) | [詳細](papers/08-platform-infrastructure/1909.06526-ffdl-multitenant-deep-learning-platform.md) |
| 2019 | ISTHMUS: Secure, Scalable, Real-time and Robust Machine Learning Platform for Healthcare | Akshay Arora 他 | [1909.13343](https://arxiv.org/abs/1909.13343) | [詳細](papers/08-platform-infrastructure/1909.13343-isthmus-healthcare-ml-platform.md) |
| 2018 | Dependability in a Multi-tenant Multi-framework Deep Learning as-a-Service Platform | Scott Boag 他 | [1805.06801](https://arxiv.org/abs/1805.06801) | [詳細](papers/08-platform-infrastructure/1805.06801-dlaas-multi-framework-platform.md) |
| 2018 | NSML: Meet the MLaaS platform with a real-world case study | Hanjoo Kim 他 | [1810.09957](https://arxiv.org/abs/1810.09957) | [詳細](papers/08-platform-infrastructure/1810.09957-nsml-mlas-platform.md) |

### 09. LLMOps (`09-llmops`、29件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Acceptance-Test-Driven Evaluation Protocols for Business-Centric LLM Systems | Eric Liang | [2606.02755](https://arxiv.org/abs/2606.02755) | [詳細](papers/09-llmops/2606.02755-acceptance-test-llm-evaluation.md) |
| 2026 | Agentic Configuration Management (ACM): A Reference Configuration Model for Governed Agentic Systems | Audrey Quessada-Vial | [2608.11166](https://arxiv.org/abs/2608.11166) | [詳細](papers/09-llmops/2608.11166-agentic-configuration-management.md) |
| 2026 | Automated Self-Testing as a Quality Gate: Evidence-Driven Release Management for LLM Applications | Alexandre Cristovão Maiorano | [2603.15676](https://arxiv.org/abs/2603.15676) | [詳細](papers/09-llmops/2603.15676-automated-self-testing-quality-gate.md) |
| 2026 | Automating Low-Code RAG Agent Service Operations through Diagnosis and Improvement Guidance | Heeyong Eun 他 | [2612.08102](https://arxiv.org/abs/2612.08102) | [詳細](papers/09-llmops/2612.08102-low-code-rag-agent-operations.md) |
| 2026 | Deepchecks: Evaluating Retrieval-Augmented Generation (RAG) | Assaf Gerner 他 | [2605.14488](https://arxiv.org/abs/2605.14488) | [詳細](papers/09-llmops/2605.14488-deepchecks-rag-evaluation.md) |
| 2026 | From Logs to Faults: Reference-Free Fault Localization for Retrieval-Augmented Generation Pipelines | Hira Naveed 他 | [2611.03725](https://arxiv.org/abs/2611.03725) | [詳細](papers/09-llmops/2611.03725-rag-fault-localization-logs.md) |
| 2026 | GovernRAG: Governance of Retrieval and Response Generation | Madhav Sunil 他 | [2612.02208](https://arxiv.org/abs/2612.02208) | [詳細](papers/09-llmops/2612.02208-governrag-deployment-governance.md) |
| 2026 | LLM Readiness Harness: Evaluation, Observability, and CI Gates for LLM/RAG Applications | Alexandre Cristovão Maiorano | [2603.27355](https://arxiv.org/abs/2603.27355) | [詳細](papers/09-llmops/2603.27355-llm-readiness-harness-ci-gates.md) |
| 2026 | Rethinking LLMOps for Fraud and AML: Building a Compliance-Grade LLM Serving Stack | Prathamesh Vasudeo Naik 他 | [2605.11232](https://arxiv.org/abs/2605.11232) | [詳細](papers/09-llmops/2605.11232-rethinking-llmops-fraud-aml-serving.md) |
| 2026 | SAGE: SLO-Aware Adaptive Retrieval for Production RAG Systems | Muhammad Faizan Raza 他 | [2608.08237](https://arxiv.org/abs/2608.08237) | [詳細](papers/09-llmops/2608.08237-sage-slo-aware-rag-retrieval.md) |
| 2026 | SCALES: Towards a Reliable and Practical Eval Pipeline | Emma Thuong Nguyen 他 | [2609.00805](https://arxiv.org/abs/2609.00805) | [詳細](papers/09-llmops/2609.00805-scales-llm-eval-pipeline.md) |
| 2026 | SkillOps: Managing LLM Agent Skill Libraries as Self-Maintaining Software Ecosystems | Xinyuan Song 他 | [2605.13716](https://arxiv.org/abs/2605.13716) | [詳細](papers/09-llmops/2605.13716-skillops-agent-skill-libraries.md) |
| 2026 | Unleashing the Potential of Large Language Models: A Blueprint for Real-Time, Enterprise-Ready Deployments | Muhammad Faizan Raza 他 | [2608.00419](https://arxiv.org/abs/2608.00419) | [詳細](papers/09-llmops/2608.00419-llm-blueprint-enterprise-deployments.md) |
| 2026 | When the Model Retires: An Empirical Study of LLM Migration in Open-Source Applications | Hyungjin Lukas Kim | [2609.31288](https://arxiv.org/abs/2609.31288) | [詳細](papers/09-llmops/2609.31288-llm-model-migration-study.md) |
| 2025 | A Practical Guide for Evaluating LLMs and LLM-Reliant Systems | Ethan M. Rudd 他 | [2506.13023](https://arxiv.org/abs/2506.13023) | [詳細](papers/09-llmops/2506.13023-practical-guide-evaluating-llms.md) |
| 2025 | A Survey on AgentOps: Categorization, Challenges, and Future Directions | Zexin Wang 他 | [2508.02121](https://arxiv.org/abs/2508.02121) | [詳細](papers/09-llmops/2508.02121-survey-agentops-operations.md) |
| 2025 | Enhancing reliability in AI inference services: An empirical study on real production incidents | Bhala Ranganathan 他 | [2511.07424](https://arxiv.org/abs/2511.07424) | [詳細](papers/09-llmops/2511.07424-reliability-ai-inference-production-incidents.md) |
| 2025 | Making Prompts First-Class Citizens for Adaptive LLM Pipelines | Ugur Cetintemel 他 | [2508.05012](https://arxiv.org/abs/2508.05012) | [詳細](papers/09-llmops/2508.05012-prompts-first-class-adaptive-llm-pipelines.md) |
| 2025 | Mind the Metrics: Patterns for Telemetry-Aware In-IDE AI Application Development using the Model Context Protocol (MCP) | Vincent Koc 他 | [2506.11019](https://arxiv.org/abs/2506.11019) | [詳細](papers/09-llmops/2506.11019-telemetry-aware-ai-development-mcp.md) |
| 2025 | RAGOps: Operating and Managing Retrieval-Augmented Generation Pipelines | Xiwei Xu 他 | [2506.03401](https://arxiv.org/abs/2506.03401) | [詳細](papers/09-llmops/2506.03401-ragops-pipeline-management.md) |
| 2025 | Taming Uncertainty via Automation: Observing, Analyzing, and Optimizing Agentic AI Systems | Dany Moshkovich 他 | [2507.11277](https://arxiv.org/abs/2507.11277) | [詳細](papers/09-llmops/2507.11277-taming-uncertainty-agentic-ai.md) |
| 2024 | Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture | Boming Xia 他 | [2411.13768](https://arxiv.org/abs/2411.13768) | [詳細](papers/09-llmops/2411.13768-evaluation-driven-llm-agent-operations.md) |
| 2024 | GenAIOps for GenAI Model-Agility | Ken Ueno 他 | [2502.17440](https://arxiv.org/abs/2502.17440) | [詳細](papers/09-llmops/2502.17440-genaiops-model-agility.md) |
| 2024 | Generative AI Toolkit -- a framework for increasing the quality of LLM-based applications over their whole life cycle | Jens Kohl 他 | [2412.14215](https://arxiv.org/abs/2412.14215) | [詳細](papers/09-llmops/2412.14215-generative-ai-toolkit-lifecycle.md) |
| 2024 | LlamaDuo: LLMOps Pipeline for Seamless Migration from Service LLMs to Small-Scale Local LLMs | Chansung Park 他 | [2408.13467](https://arxiv.org/abs/2408.13467) | [詳細](papers/09-llmops/2408.13467-llamaduo-llmops-migration-pipeline.md) |
| 2024 | RAGProbe: An Automated Approach for Evaluating RAG Applications | Shangeetha Sivasothy 他 | [2409.19019](https://arxiv.org/abs/2409.19019) | [詳細](papers/09-llmops/2409.19019-ragprobe-evaluating-rag-applications.md) |
| 2024 | SPADE: Synthesizing Data Quality Assertions for Large Language Model Pipelines | Shreya Shankar 他 | [2401.03038](https://arxiv.org/abs/2401.03038) | [詳細](papers/09-llmops/2401.03038-spade-data-quality-assertions-llm.md) |
| 2024 | Sketch: A Toolkit for Streamlining LLM Operations | Xin Jiang 他 | [2409.03346](https://arxiv.org/abs/2409.03346) | [詳細](papers/09-llmops/2409.03346-sketch-llm-operations-toolkit.md) |
| 2023 | (Why) Is My Prompt Getting Worse? Rethinking Regression Testing for Evolving LLM APIs | Wanqin Ma 他 | [2311.11123](https://arxiv.org/abs/2311.11123) | [詳細](papers/09-llmops/2311.11123-prompt-regression-testing-llm-apis.md) |
<!-- PAPER-LIST:END -->

## ファイル規約（概要）

- 1論文1ファイル：`papers/<domain>/<arxiv-id>-<slug>.md`（YAML frontmatter + 固定見出しの要約）
- `papers/index.yaml` は各論文ファイルの frontmatter から生成する機械可読インデックス（生成物のため手編集しない）
- 論文追加手順は `docs/workflow.md`
