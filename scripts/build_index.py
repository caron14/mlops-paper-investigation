#!/usr/bin/env python3
"""papers/**/*.md の frontmatter から papers/index.yaml と README 論文リストを生成する。

正は各論文ファイルの frontmatter。本スクリプトの出力（index.yaml / README の
<!-- PAPER-LIST --> マーカー間）は生成物なので手編集しない。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = ROOT / "papers"
INDEX_PATH = PAPERS_DIR / "index.yaml"
README_PATH = ROOT / "README.md"

# domain -> (番号, 日本語名)  taxonomy.md と一致させること
DOMAINS: dict[str, tuple[str, str]] = {
    "01-foundations": ("01", "総論・フレームワーク"),
    "02-data-and-features": ("02", "データ・特徴量管理"),
    "03-training-and-experiments": ("03", "学習・実験管理"),
    "04-pipeline-automation": ("04", "パイプライン自動化・継続学習"),
    "05-deployment-and-serving": ("05", "デプロイ・推論提供"),
    "06-monitoring-and-observability": ("06", "監視・可観測性"),
    "07-governance-security-compliance": ("07", "ガバナンス・セキュリティ・準拠"),
    "08-platform-infrastructure": ("08", "基盤・プラットフォーム"),
    "09-llmops": ("09", "LLMOps"),
}

REQUIRED_FIELDS = ["arxiv_id", "arxiv_version", "title", "authors", "year", "domain", "status", "url"]


def parse_frontmatter(text: str) -> dict[str, str]:
    """単純な key: value 形式の frontmatter をパースする（tags/authors のリスト一行形式含む）。"""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm: dict[str, str] = {}
    for line in text[3:end].splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm


def collect() -> list[dict[str, str]]:
    papers: list[dict[str, str]] = []
    if not PAPERS_DIR.exists():
        return papers
    for path in sorted(PAPERS_DIR.glob("*/*.md")):
        fm = parse_frontmatter(path.read_text(encoding="utf-8"))
        if not fm:
            continue
        fm["_path"] = path.relative_to(ROOT).as_posix()
        fm["_file_domain"] = path.parent.name
        papers.append(fm)
    # 領域順 -> 年降順 -> タイトル順
    papers.sort(key=lambda p: (DOMAINS.get(p.get("domain", ""), ("99", ""))[0],
                               -(int(p["year"]) if p.get("year", "").isdigit() else 0),
                               p.get("title", "")))
    return papers


def yaml_escape(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main() -> int:
    papers = collect()

    # --- papers/index.yaml ---
    lines = ["# 生成物: scripts/build_index.py により自動生成。手編集禁止。", "papers:"]
    if papers:
        for p in papers:
            lines.append(f"  - arxiv_id: {p.get('arxiv_id', '')}")
            lines.append(f"    arxiv_version: {p.get('arxiv_version', '')}")
            lines.append(f"    title: {yaml_escape(p.get('title', ''))}")
            lines.append(f"    authors: {p.get('authors', '')}")
            lines.append(f"    year: {p.get('year', '')}")
            lines.append(f"    domain: {p.get('domain', '')}")
            lines.append(f"    tags: {p.get('tags', '[]')}")
            lines.append(f"    status: {p.get('status', '')}")
            lines.append(f"    url: {p.get('url', '')}")
            lines.append(f"    file: {p['_path']}")
    else:
        lines.append("  []")
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # --- README 論文リスト ---
    if papers:
        sections: list[str] = []
        for domain, (num, label) in DOMAINS.items():
            items = [p for p in papers if p.get("domain") == domain]
            if not items:
                continue
            sections.append(f"### {num}. {label} (`{domain}`、{len(items)}件)\n")
            sections.append("| 年 | タイトル | 著者 | arXiv ID | 詳細 |")
            sections.append("|---|---|---|---|---|")
            for p in items:
                authors = p.get("authors", "").strip("[]").replace('"', "")
                first = authors.split(",")[0].strip() if authors else ""
                if "," in authors:
                    first += " 他"
                title = p.get("title", "").replace("|", "\\|")
                sections.append(
                    f"| {p.get('year', '')} | {title} | {first} | "
                    f"[{p.get('arxiv_id', '')}]({p.get('url', '')}) | [詳細]({p['_path']}) |"
                )
            sections.append("")
        total = len(papers)
        body = f"登録論文数: **{total}件**\n\n" + "\n".join(sections).rstrip() + "\n"
    else:
        body = "（論文はまだ登録されていません。`/mlops-investigate` で調査を開始してください。）\n"

    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(r"(<!-- PAPER-LIST:START -->\n).*?(\n<!-- PAPER-LIST:END -->)", re.S)
    if not pattern.search(readme):
        print("ERROR: README.md に PAPER-LIST マーカーが見つかりません", file=sys.stderr)
        return 1
    README_PATH.write_text(pattern.sub(lambda m: m.group(1) + body.rstrip() + m.group(2), readme),
                           encoding="utf-8")
    print(f"index.yaml / README を更新しました（{len(papers)}件）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
