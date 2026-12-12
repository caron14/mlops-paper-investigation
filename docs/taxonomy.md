# 領域定義 (taxonomy)

各論文は primary domain を1つだけ持ち、配置先は `papers/<domain>/` とする。
primary domain は「論文の主貢献が、MLOps ライフサイクルのどの運用課題を対象とするか」で決める。
横断的なテーマ（survey, case-study 等）はディレクトリではなく `tags` で表す。

| dir | 領域 | 対象とする運用課題 | 対象外の境界例 |
|---|---|---|---|
| `01-foundations` | 総論・フレームワーク | サーベイ、ライフサイクル定義、リファレンスアーキテクチャ、成熟度モデル | 特定段階に偏る論文（該当領域へ） |
| `02-data-and-features` | データ・特徴量管理 | ML用データパイプライン運用、データ版管理・系統、データ品質ゲート、Feature Store の運用 | ML運用文脈のない汎用データ基盤論文 |
| `03-training-and-experiments` | 学習・実験管理 | 実験トラッキング、再現性、学習オーケストレーション、ハイパーパラメータ運用 | 学習アルゴリズム自体の提案（精度改善が主） |
| `04-pipeline-automation` | パイプライン自動化・継続学習 | CI/CD/CT、ワークフロー自動化、再学習トリガ、AutoMLOps的な自動化 | AutoML の探索手法のみで運用自動化に触れないもの |
| `05-deployment-and-serving` | デプロイ・推論提供 | モデルレジストリ、パッケージング、デプロイ戦略、serving 運用 | モデル軽量化などのモデル側手法のみ |
| `06-monitoring-and-observability` | 監視・可観測性 | 性能監視、ドリフト検知の運用化、アラート、再学習ループへの接続 | 検知精度のみの古典的ドリフト検知論文 |
| `07-governance-security-compliance` | ガバナンス・セキュリティ・準拠 | 監査・準拠ゲート、系統管理、セキュリティ/プライバシ運用、責任あるAIの運用化 | 倫理原則の提言のみで運用手法がないもの |
| `08-platform-infrastructure` | 基盤・プラットフォーム | MLプラットフォーム基盤、cloud-native / Kubernetes / IaC、スケーリング運用 | 特定サービスの利用記以外で汎用インフラの一般論 |
| `09-llmops` | LLMOps | LLM/RAG の版管理、プロンプト運用、評価運用、LLMパイプラインの運用・提供 | LLMアプリ自体の性能改善（運用貢献なし） |

## タグ一覧（横断テーマ）

`survey`, `case-study`, `industry`, `maturity-model`, `sustainability`, `cost-optimization`,
`edge`, `cloud-native`, `reproducibility`, `responsible-ai`, `automated-retraining`,
`feature-store`, `model-registry`, `drift-detection`, `llm-evaluation`, `rag-operations`

## 領域の新設・変更

- 新領域は「同種の論文が複数あり、タグでは表現できない」場合のみ本ファイルに定義して新設する。
- 一度論文を配置した領域名は変更しない（変更する場合は全ファイルの移設と frontmatter 更新を同時に行う）。
