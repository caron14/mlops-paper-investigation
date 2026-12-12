# 採用基準 (inclusion criteria)

## 必須条件（すべて満たすもののみ登録する）

1. **arXiv 論文である**：`https://arxiv.org/abs/<id>` で実在を確認でき、誰でもアクセス可能である。
2. **MLOps が主テーマである**：論文の主貢献が ML システムのライフサイクル運用（構築・提供・監視・改善）に関わる手法・枠組み・システム・調査である。
3. **重複しない**：同じ `arxiv_id` が `papers/index.yaml` に既に存在しない。

## チェックリスト（abs ページのタイトル・要約で判定する）

- [ ] 貢献対象が「モデルそのものの学習・推論精度」ではなく「MLパイプライン/プラットフォームの運用」か？
- [ ] 運用段階（データ→学習→デプロイ→監視→改善）のいずれか、または横断する運用課題が明示されているか？
- [ ] 単なる適用事例（あるドメインの予測タスクに ML を使っただけ）ではないか？

## 除外例

- 新しいニューラルネットワーク構造・アーキテクチャの提案（デプロイ可能性への言及のみ含むものを含む）
- 医療・金融等の個別ドメインの予測モデルで、運用手法の貢献がないもの
- MLflow 等のツールを「使っただけ」で、運用手法自体が貢献でないもの
- arXiv 以外の会議・ジャーナル・企業ブログ・ホワイトペーパー（オープンアクセスでも対象外）
- ドリフト検知など、運用ループに接続しない純粋な検知アルゴリズム論文（`06` の対象は運用化された監視システムに限る）

## 検索式の例（Scout の起点）

arXiv 上で次を組み合わせて検索し、abs ページで上記チェックを行う。
機械的回収には `scripts/arxiv_search.py`（arXiv API）も使える（`docs/execution.md` 参照）。その結果は候補であり、abs ページでの検証と上記チェックリストの判定を経てから採用する。

- 全体：`all:"MLOps"`, `all:"ModelOps"`, `all:"machine learning operations"`, `all:"ML pipeline" operations`
- 領域別：`feature store`, `continuous training`, `model monitoring`, `model registry`, `experiment tracking`,
  `ML governance`, `LLMOps`, `large language model operations`, `model serving deployment` 等
  （領域ごとの推奨クエリは `docs/execution.md` の Scout 割当表を参照）

## ライセンスについて

arXiv 公開は「誰でも読める」ことを意味するが、再配布ライセンスは論文ごとに異なる。
本リポジトリは本文・PDFを同梱せずリンクのみを記録するため、この問題を回避している。
