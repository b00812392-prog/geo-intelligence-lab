# GEO Intelligence Lab

**When an AI answer mentions a brand, does it also cite that brand’s website?**

This independent project grew out of my work in generative engine optimization (GEO). The Python and pandas analyzer uses fictional answers and manually assigned labels. It contains no employer code or client data. I used AI assistance to develop the implementation and documentation.

## One question, two measurements

In the [six synthetic answers](datasets/synthetic/responses.csv), R3 names Veylo without a link. R5 links to Veylo without naming it. The distinction matters when deciding whether to study brand mentions or the reach of a particular website.

| Brand | Answers naming it | Links to its own domain |
| --- | ---: | ---: |
| Orvani | 3 / 6 | 1 / 5 |
| Veylo | 3 / 6 | 2 / 5 |

![Synthetic monthly visibility. Orvani goes from one to two mentions in three answers. Veylo goes from two to one.](experiments/citation-distribution/visibility.svg)

One answer changes a monthly rate by 33 percentage points here. These fixtures demonstrate arithmetic only. No live model was evaluated.

## Run locally

From the repository root with Python 3.11 or 3.12 on macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/analyze.py
```

The last command regenerates [five CSV tables and the chart](experiments/citation-distribution). Use `python src/analyze.py --data datasets/synthetic --out /tmp/geo-demo` to write a separate copy. Supply another directory with the [same schema](datasets/synthetic/README.md) to evaluate your own labeled cohort. Keep sensitive data and output outside the repository.

```mermaid
flowchart LR
    R[All answers] --> M[Brand labels]
    M --> V[Monthly visibility]
    R --> C[Distinct answer and URL pairs]
    C --> U[URL ranking and concentration]
    C --> D[Domain ownership]
    D --> S[Owned share]
```

## Research notes

- [Visibility and sampling](methodology/ai-visibility.md) · [Citation metrics](methodology/citation-analysis.md)
- [Benchmark design](methodology/competitive-benchmarking.md) · [Search intent hypothesis](methodology/search-intent.md)
- [Evaluation workflow](methodology/evaluation-framework.md) · [Roadmap](ROADMAP.md)
