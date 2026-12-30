"""Offline evaluation of explicitly labeled responses."""
import argparse
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets/synthetic"


def load(folder):
    def read(name, columns):
        frame = pd.read_csv(folder / f"{name}.csv", dtype=str, keep_default_na=False)
        frame = frame[columns.split()].apply(lambda s: s.str.strip())
        if frame.eq("").any().any():
            raise ValueError(f"Missing value in {name}")
        return frame

    r = read("responses", "response_id prompt_id model timestamp market language prompt answer")
    b = read("brands", "brand domain")
    m = read("mentions", "response_id brand brand_mention")
    c = read("citations", "response_id citation_url citation_domain")
    if r.empty or b.empty or r.response_id.duplicated().any() or b.domain.duplicated().any():
        raise ValueError("Check response IDs and domain ownership")
    if not m.brand_mention.isin(["0", "1"]).all():
        raise ValueError("Expected binary labels")
    expected = pd.MultiIndex.from_product([r.response_id, b.brand.unique()])
    actual = pd.MultiIndex.from_frame(m[["response_id", "brand"]])
    if not actual.is_unique or len(expected) != len(actual) or not expected.isin(actual).all():
        raise ValueError("Require one label per response and brand")
    if not c.response_id.isin(r.response_id).all():
        raise ValueError("Unknown response")
    for row in c.itertuples():
        url = urlsplit(row.citation_url)
        if url.scheme not in ("https", "http") or url.hostname != row.citation_domain:
            raise ValueError("Invalid URL or domain mismatch")
    dates = pd.to_datetime(r.timestamp, utc=True, errors="raise")
    if dates.isna().any():
        raise ValueError("Missing timestamp")
    r["month"] = dates.dt.strftime("%Y-%m")
    m["brand_mention"] = m.brand_mention.astype(int)
    return r, b, m, c.drop_duplicates(["response_id", "citation_url"])


def analyze(r, b, m, c):
    labels = m.merge(r[["response_id", "month"]], validate="many_to_one")
    trend = labels.groupby(["month", "brand"]).brand_mention.agg(
        responses="size", mentions="sum", visibility="mean").reset_index()
    links = c.merge(r[["response_id", "prompt_id"]], validate="many_to_one")
    urls = links.groupby("citation_url").size().reset_index(name="count")
    urls = urls.sort_values(["count", "citation_url"], ascending=[False, True])
    n = len(links)
    stats = dict(responses=len(r), citations=n, unique_urls=len(urls),
                 citing_responses=links.response_id.nunique(),
                 citing_prompts=links.prompt_id.nunique())
    for k in (1, 3, 10):
        stats[f"top{k}"] = urls["count"].head(k).sum() / n if n else None
    stats["hhi"] = (urls["count"] / n).pow(2).sum() if n else None
    rows = []
    audit = []
    for brand, group in labels.groupby("brand"):
        owned = links.citation_domain.isin(b.loc[b.brand == brand, "domain"])
        rows.append(dict(brand=brand, visibility=group.brand_mention.mean(),
                         owned_share=owned.mean() if n else None, **stats))
        audit.append(links.assign(brand=brand, source_type=owned.map(
            {True: "owned", False: "third-party"})))
    domains = links.groupby("citation_domain").agg(
        citations=("citation_url", "size"), urls=("citation_url", "nunique"),
        prompts=("prompt_id", "nunique"), responses=("response_id", "nunique"))
    return dict(summary=pd.DataFrame(rows), monthly=trend, urls=urls,
                domains=domains.reset_index(), sources=pd.concat(audit))


def chart(trend):
    height = 88 + 44 * len(trend)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}">',
             '<rect width="100%" height="100%" rx="12" fill="#112536"/>',
             '<g font-family="system-ui,sans-serif" fill="#edf6fa" font-size="16">',
             '<text x="24" y="36" font-weight="bold">Monthly brand visibility · mentions / responses</text>']
    for i, row in enumerate(trend.itertuples()):
        y = 78 + i * 44
        parts.extend([f'<text x="24" y="{y}">{row.month}</text>',
                      f'<text x="118" y="{y}" textLength="98" lengthAdjust="spacingAndGlyphs">{escape(row.brand)}</text>',
                      f'<rect x="240" y="{y-15}" width="340" height="16" fill="#30495d"/>',
                      f'<rect x="240" y="{y-15}" width="{340*row.visibility:.2f}" height="16" fill="#6edccb"/>',
                      f'<text x="598" y="{y}">{row.visibility:.1%} ({row.mentions}/{row.responses})</text>'])
    return "\n".join(parts + ["</g></svg>"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--out", type=Path, default=ROOT / "experiments/citation-distribution")
    args = parser.parse_args()
    reports = analyze(*load(args.data))
    args.out.mkdir(parents=True, exist_ok=True)
    for name, table in reports.items():
        table.to_csv(args.out / f"{name}.csv", index=False, na_rep="NA")
    (args.out / "visibility.svg").write_text(chart(reports["monthly"]), encoding="utf-8")
    print(reports["summary"].to_string(index=False))
