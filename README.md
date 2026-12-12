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
（論文はまだ登録されていません。`/mlops-investigate` で調査を開始してください。）
<!-- PAPER-LIST:END -->

## ファイル規約（概要）

- 1論文1ファイル：`papers/<domain>/<arxiv-id>-<slug>.md`（YAML frontmatter + 固定見出しの要約）
- `papers/index.yaml` は各論文ファイルの frontmatter から生成する機械可読インデックス（生成物のため手編集しない）
- 論文追加手順は `docs/workflow.md`
