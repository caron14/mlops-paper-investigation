#!/usr/bin/env python3
"""Mechanically collect candidate papers using the arXiv API (for docs/execution.md Wave 1.5).

- Standard library only (urllib / xml.etree). Parses the arXiv API Atom feed.
- To respect rate limits, space requests by 3 seconds by default (fetching is serial; screening and writing are parallel).
- Output is JSON. Papers whose arxiv_id is already in papers/index.yaml are marked with existing=true.
- Search targets are title, summary, authors, and categories. Adoption decisions are made by the Scout/Researcher who receives these results.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "papers" / "index.yaml"
API_URL = "https://export.arxiv.org/api/query"

ATOM = {"atom": "http://www.w3.org/2005/Atom"}

# arXiv API queries corresponding to the Scout assignment table (domain x angle) in docs/execution.md
DOMAIN_QUERIES: dict[tuple[str, str], str] = {
    ("01-foundations", "A"): 'all:"MLOps" AND (all:survey OR all:lifecycle)',
    ("01-foundations", "B"): 'all:"MLOps" AND (all:architecture OR all:framework OR all:"maturity model")',
    ("02-data-and-features", "A"): 'all:"feature store" AND all:ML',
    ("02-data-and-features", "B"): '(all:"data versioning" OR all:"data quality") AND all:"machine learning"',
    ("03-training-and-experiments", "A"): 'all:"experiment tracking" AND all:"machine learning"',
    ("03-training-and-experiments", "B"): '(all:"training orchestration" OR all:"reproducible" AND all:training) AND all:"machine learning"',
    ("04-pipeline-automation", "A"): 'all:"continuous training" AND all:"machine learning"',
    ("04-pipeline-automation", "B"): '(all:"pipeline orchestration" OR all:"automated retraining") AND all:"machine learning"',
    ("05-deployment-and-serving", "A"): 'all:"model serving" OR all:"model registry"',
    ("05-deployment-and-serving", "B"): '(all:"model deployment" OR all:"inference serving") AND all:ML',
    ("06-monitoring-and-observability", "A"): 'all:"model monitoring" AND all:"machine learning"',
    ("06-monitoring-and-observability", "B"): '(all:"drift detection" OR all:"model monitoring") AND all:operations',
    ("07-governance-security-compliance", "A"): 'all:"ML governance" OR all:"machine learning governance"',
    ("07-governance-security-compliance", "B"): '(all:"model lineage" OR all:"responsible AI") AND all:"machine learning"',
    ("08-platform-infrastructure", "A"): 'all:"MLOps platform" OR all:"ML platform"',
    ("08-platform-infrastructure", "B"): '(all:Kubernetes OR all:"infrastructure as code") AND all:"machine learning"',
    ("09-llmops", "A"): 'all:"LLMOps" OR all:"large language model operations"',
    ("09-llmops", "B"): '(all:"RAG" OR all:prompt) AND all:operations AND all:"language model"',
}

ID_RE = re.compile(r"(\d{4}\.\d{4,5})(?:v(\d+))?$")


def existing_ids() -> set[str]:
    if not INDEX_PATH.exists():
        return set()
    return set(re.findall(r'arxiv_id:\s*"?(\d{4}\.\d{4,5})"?', INDEX_PATH.read_text(encoding="utf-8")))


def parse_feed(xml_text: bytes) -> list[dict]:
    root = ET.fromstring(xml_text)
    papers: list[dict] = []
    for entry in root.findall("atom:entry", ATOM):
        abs_url = entry.findtext("atom:id", default="", namespaces=ATOM).strip()
        m = ID_RE.search(abs_url.rstrip("/"))
        if not m:
            continue
        arxiv_id, version = m.group(1), (f"v{m.group(2)}" if m.group(2) else "v1")
        title = " ".join(entry.findtext("atom:title", default="", namespaces=ATOM).split())
        authors = [a.findtext("atom:name", default="", namespaces=ATOM).strip()
                   for a in entry.findall("atom:author", ATOM)]
        published = entry.findtext("atom:published", default="", namespaces=ATOM)
        summary = " ".join(entry.findtext("atom:summary", default="", namespaces=ATOM).split())
        categories = [c.get("term", "") for c in entry.findall("atom:category", ATOM)]
        pdf_url = ""
        for link in entry.findall("atom:link", ATOM):
            if link.get("rel") == "pdf":
                pdf_url = link.get("href", "")
        papers.append({
            "arxiv_id": arxiv_id,
            "arxiv_version": version,
            "title": title,
            "authors": authors,
            "year": int(published[:4]) if published[:4].isdigit() else None,
            "categories": categories,
            "summary": summary,
            "url": f"https://arxiv.org/abs/{arxiv_id}",
            "pdf_url": pdf_url or f"https://arxiv.org/pdf/{arxiv_id}",
        })
    return papers


def fetch(query: str, max_results: int) -> list[dict]:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    url = f"{API_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "mlops-paper-investigation/arxiv_search (scripts/arxiv_search.py)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse_feed(resp.read())


def fetch_with_retries(query: str, max_results: int, delay: float, retries: int = 3) -> list[dict]:
    """Retry with exponential backoff on 429/503 and connection errors (to respect API rate limits)."""
    for attempt in range(retries + 1):
        try:
            return fetch(query, max_results)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == retries:
                raise
        except urllib.error.URLError:
            if attempt == retries:
                raise
        time.sleep(max(delay, 1.0) * (2 ** attempt))
    raise RuntimeError("unreachable")  # pragma: no cover


def main() -> int:
    ap = argparse.ArgumentParser(description="Collect MLOps paper candidates via the arXiv API")
    ap.add_argument("--query", action="append", default=[], help="arXiv API search query (repeatable)")
    ap.add_argument("--domain", help="domain directory from docs/execution.md (used with --angle)")
    ap.add_argument("--angle", choices=["A", "B"], help="A=direct terms / B=method terms")
    ap.add_argument("--all-presets", action="store_true", help="Run all 18 domain x angle queries")
    ap.add_argument("--max-results", type=int, default=20, help="Maximum results per query (default 20)")
    ap.add_argument("--delay", type=float, default=3.0, help="Request interval in seconds (default 3.0)")
    ap.add_argument("--out", default="working/arxiv-search/results.json", help="Output JSON path")
    args = ap.parse_args()

    queries: list[tuple[str, str]] = [(q, q) for q in args.query]
    if args.all_presets:
        queries += [(f"{d}:{a}", q) for (d, a), q in DOMAIN_QUERIES.items()]
    elif args.domain and args.angle:
        key = (args.domain, args.angle)
        if key not in DOMAIN_QUERIES:
            ap.error(f"Unknown assignment: {key} (views: {sorted(DOMAIN_QUERIES)})")
        queries.append((f"{key[0]}:{key[1]}", DOMAIN_QUERIES[key]))
    if not queries:
        ap.error("Specify one of --query / --domain+--angle / --all-presets")

    known = existing_ids()
    seen: dict[str, dict] = {}
    errors: list[str] = []
    for i, (label, query) in enumerate(queries):
        if i > 0:
            time.sleep(args.delay)
        try:
            results = fetch_with_retries(query, args.max_results, args.delay)
        except Exception as e:  # noqa: BLE001 - record per-query failures and continue
            errors.append(f"{label}: {e}")
            continue
        for paper in results:
            paper["existing"] = paper["arxiv_id"] in known
            paper["query"] = label
            seen.setdefault(paper["arxiv_id"], paper)

    papers = sorted(seen.values(), key=lambda p: (-(p["year"] or 0), p["arxiv_id"]))
    out_path = ROOT / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "queries": [{"label": label, "query": q} for label, q in queries],
        "errors": errors,
        "count": len(papers),
        "new_count": sum(1 for p in papers if not p["existing"]),
        "existing_count": sum(1 for p in papers if p["existing"]),
        "papers": papers,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(papers)} papers to {out_path} (new {payload['new_count']} / existing {payload['existing_count']} / errors {len(errors)})")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
