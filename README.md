# Mint vs. Fruit: Are We Asking the Wrong Question?

**Yiğit Berat Günsal | Sabancı University | DSA 210**

Among the same 469 respondents, willingness to try a new gum flavor differed by **4.7 percentage points** between fruit and mint fans and by **23.6 points** between weekly and less frequent chewers.

[Explore the charts](EDA.ipynb) · [View the tests and regression](Inference.ipynb)

## Motivation

A favorite flavor tells us what someone already likes. Can it also tell us how willing they are to try something new?

While conducting my own survey on chewing gum consumption habits in Türkiye, I became interested in understanding whether consumers' existing flavor preferences are associated with their willingness to explore new flavors.

## Research Question

Are consumers who prefer fruit-flavored chewing gum more likely to try newly introduced flavors than those who prefer mint-flavored chewing gum?

## Hypotheses

- **H₀ (Null Hypothesis):** There is no significant difference in willingness to try new flavors between mint and fruit-flavored gum consumers.

- **H₁ (Alternative Hypothesis):** There is a significant difference in willingness to try new flavors between mint and fruit-flavored gum consumers.

I expect consumers who prefer fruit-flavored gum to be more open to trying new flavors.

## How I Collected the Data

I collected all 566 responses myself, one participant at a time, for my survey on chewing gum habits in Türkiye. For part of the fieldwork, I approached people on the street and asked them the survey questions face to face.

The questionnaire includes information about:

- Age and gender
- Chewing gum consumption frequency
- Purchasing behavior
- Brand awareness and preferences
- Flavor preferences
- Willingness to try new flavors
- Purchasing decision factors

## Exploring the survey

[View the charts and Python code](EDA.ipynb) · [See the response counts](flavor_counts.csv)

More people in the mint group said they would try a new flavor. That group was nearly twice as large, though, so I compared the percentage within each group.

| Favorite flavor | Probably or definitely | Share |
| --- | ---: | ---: |
| Mint | 114 of 310 | 36.8% |
| Fruit | 66 of 159 | 41.5% |

The fruit group was **4.7 percentage points higher** in this sample. Excluding undecided responses widened the gap to 5.9 points.

## Does chewing frequency tell us more?

After comparing flavors, I looked at how often people chew gum. Across all 566 responses, **52.1%** of those who chewed at least weekly said they would probably or definitely try a new flavor (124/238). Among those who chewed less often, **26.2%** said the same (86/328).

The original flavor comparison included 469 people. I kept those same respondents for the table below so that changing the sample would not explain the difference between the two comparisons.

| Favorite flavor | Less than weekly | At least weekly |
| --- | ---: | ---: |
| Mint | 47/173 (27.2%) | 67/137 (48.9%) |
| Fruit, including strawberry and watermelon | 30/98 (30.6%) | 36/61 (59.0%) |
| **Both groups** | **77/271 (28.4%)** | **103/198 (52.0%)** |

The pattern appears in both flavor groups. But willingness did not rise with every step up in frequency. In the full survey, the highest observed share was among people who chewed two or three days a week (59/100), compared with 19/42 among daily chewers.

This is an exploratory finding. The survey measures stated interest, and it cannot tell us whether chewing more often causes people to try new flavors. 

## How much uncertainty is there?

The original question was whether fruit and mint fans differ in willingness. I used a two-sided Pearson chi-square test at the 5% level. Both comparisons below use the same 469 respondents. Gaps are in percentage points, with 95% Newcombe confidence intervals.

| Comparison | Gap | 95% interval | χ² (1 df) | p-value |
| --- | ---: | ---: | ---: | ---: |
| Fruit vs. mint | +4.7 | −4.5 to +14.1 | 1.00 | 0.318 |
| At least weekly vs. less often | +23.6 | +14.7 to +32.1 | 26.96 | < 0.001 |

**Flavor.** The first interval includes zero. There is insufficient evidence to reject equal willingness rates. A meaningful difference in either direction is still possible. Excluding undecided respondents leaves the conclusion unchanged (p = 0.263).

**Frequency.** The weekly gap remained after accounting for flavor, age band and gender in a logistic regression. Weekly chewers had **2.72 times the odds** of reporting willingness (95% CI 1.81–4.09). The corresponding adjusted odds ratio for fruit versus mint was 1.34 (95% CI 0.89–2.01). Odds ratios are different from ratios of probabilities.

The weekly comparison emerged while exploring several variables. Its p-value does not account for that search. A useful follow-up would be to define the weekly split in advance and see who actually accepts a sample of an unfamiliar gum flavor.

## Reproducing the analysis

Open [EDA.ipynb](EDA.ipynb) and [Inference.ipynb](Inference.ipynb) in Jupyter with [flavor_counts.csv](flavor_counts.csv) in the same folder. Run each notebook from top to bottom with Python, pandas, NumPy, Matplotlib and SciPy. The notebooks include the additional grouped counts needed for the frequency charts and adjusted model. No private workbook is needed.

[prepare_data.py](prepare_data.py) documents how the original questionnaire was cleaned. Running that optional step requires the private Excel export and openpyxl.
