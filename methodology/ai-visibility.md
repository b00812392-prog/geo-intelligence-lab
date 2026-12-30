# Who appears in the answer?

Let N count all responses in the chosen cohort. For brand b, M counts responses with a positive label for b. An answer can count once for each of several brands.

| Question | Definition | Interpretation and limits |
| --- | --- | --- |
| How often does b appear? | Visibility = M / N | Exposure in this sample. Negative mentions count. Alias omissions can depress the rate. |
| How does visibility vary over time? | For each UTC month t, divide M in t by N in t. Subtract adjacent rates for a percentage point change after multiplying by 100. | Missing months are absent. A shift in prompt mix or model version can mimic a trend. Small samples magnify noise. |

Keep market, language, category and intent fixed for like-for-like comparisons. The script pools input rows, so prepare separate cohorts before running it. Oversampled prompts receive more weight.
