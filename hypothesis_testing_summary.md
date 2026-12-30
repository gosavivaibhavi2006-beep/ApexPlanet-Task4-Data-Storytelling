# Hypothesis testing summary

**Business question:** Do Electronics orders have a different average value from other orders?

| | |
|---|---|
| H0 | Mean order value is equal for Electronics and all other categories |
| H1 | The means differ |
| Test | Welch's two-sample t-test, two-sided, alpha = 0.05 |
| Cross-check | Mann-Whitney U |

| Group | Orders | Mean | Std. dev. |
|---|---|---|---|
| Electronics | 354 | 143,442 | 117,602 |
| Other | 646 | 137,184 | 112,165 |

**Results**
- Difference in means: 6,258 (95% CI -8,764 to 21,281)
- t = 0.818, df = 697.7, p = 0.414
- Mann-Whitney p = 0.514
- Cohen's d = 0.05 (negligible)

**Conclusion:** Fail to reject H0. The data shows no statistically significant difference in average order value. This does not prove the means are equal: the smallest difference detectable with 80% power is about 21,400.

**Business decision:** Do not move budget between categories on the basis of average order value.

**Limitations:** Observational data, so no causal claims. One year only. Unit prices vary implausibly within a product, which suggests sample or generated data. Nine different orders share one Order ID.

**Cleaning:** 20 missing ages filled with the median (flagged), 13 missing cities set to "Unknown", unique Record_ID added.

**Reproduce:** put the dataset next to `hypothesis_test.py` and run it (needs pandas, scipy, openpyxl).
