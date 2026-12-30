# Input contract

Use UTF-8 CSVs with headers. One folder represents one cohort. The example uses three English shopping prompts in France, each repeated in two months. Mock is a fictional model label.

| File | Required fields and rules |
| --- | --- |
| responses.csv | Unique response_id, stable prompt_id, prompt, answer, model, timestamp (ISO 8601 UTC), market and language. Include answers with neither links nor mentions. |
| brands.csv | One brand and lowercase domain per row. Each exact hostname has a single owner. List subdomains separately. |
| mentions.csv | One response_id and brand pair for every combination. Set brand_mention to 1 for an explicit name in answer text and 0 otherwise. Exclude link metadata. |
| citations.csv | Each observed link has response_id, citation_url (absolute HTTP or HTTPS) and matching lowercase citation_domain. Use just the header for a cohort with no links. |

Blank required values and missing labels fail validation. Review prompt consistency and domain coverage manually. The script assumes unlisted domains are external. In sources.csv each link appears once per focal brand with a relative source_type. Filter to one brand before counting rows. The analyzer accepts labels as given and does no automatic entity extraction.
