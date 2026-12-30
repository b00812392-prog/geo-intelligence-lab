# Where do the links go?

Count each distinct (response ID, trimmed URL) pair once. Let C be the number of pairs and c(u) the number for URL u. Counts use no denominator. Shares and HHI are undefined at C = 0. For a domain report, restrict the pairs to that hostname before counting.

| Business question | Calculation | Meaning, limitation and bias |
| --- | --- | --- |
| How much citation activity? | C | Link volume. Long lists carry more weight. Repeated inline references collapse. |
| How broad is coverage? | Count distinct URLs in the pairs | Page diversity. Tracking parameters and redirects can split one page. |
| How many answers cite? | Count distinct response IDs in pairs | Reach across runs. Repeated sampling can inflate it. |
| How many prompts generate links? | Count distinct prompt IDs in pairs | Prompt breadth. Paraphrases with separate IDs can inflate breadth. |
| Which pages lead? | Rank by c(u) descending, then URL ascending | Recurrence. Alphabetical ties have no substantive order. A frequently sampled prompt can dominate. |
| How dependent is the sample on leading pages? | For each k in 1, 3, 10, sum c(u) over the first k available pages and divide by C | Head share. A small catalog can force 100% even with equal counts. |
| How much points to the brand’s site? | Pairs on its registered domains / C | Owned share of all links, including answers without that brand. Incomplete domain lists undercount ownership. |
| How concentrated are citations? | HHI = sum of c(u)² / C² over all URLs | Near 1 means few dominant pages. Small samples and URL aliases distort concentration. It cannot measure accuracy. |

In the fixture, counts of 2, 2 and 1 give HHI = 9/25. The two leaders tie. Top 1 is 2/5. Both Top 3 and Top 10 are 5/5. Global figures repeat across brand rows in summary.csv.
