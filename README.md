# Mint vs. Fruit: Are We Asking the Wrong Question?

**Yiğit Berat Günsal | Sabancı University | DSA 210**

Among the same 469 respondents, willingness to try a new gum flavor differed by **4.7 percentage points** between fruit and mint fans and by **23.6 points** between weekly and less frequent chewers.

[Explore the charts and calculations](EDA.ipynb)

## Motivation

A favorite flavor tells us what someone already likes. Can it also tell us how willing they are to try something new?

While conducting my own survey on chewing gum consumption habits in Türkiye, I became interested in understanding whether consumers' existing flavor preferences are associated with their willingness to explore new flavors.

## Research Question

Are consumers who prefer fruit-flavored chewing gum more likely to try newly introduced flavors than those who prefer mint-flavored chewing gum?

## Hypotheses

- **H₀ (Null Hypothesis):** There is no significant difference in willingness to try new flavors between mint and fruit-flavored gum consumers.

- **H₁ (Alternative Hypothesis):** There is a significant difference in willingness to try new flavors between mint and fruit-flavored gum consumers.

I expect consumers who prefer fruit-flavored gum to be more open to trying new flavors.

## Data Source

The dataset consists of 566 responses collected through a survey that I personally conducted on chewing gum consumption habits in Türkiye.

The questionnaire includes information about:

- Age and gender
- Chewing gum consumption frequency
- Purchasing behavior
- Brand awareness and preferences
- Flavor preferences
- Willingness to try new flavors
- Purchasing decision factors

## Planned Methodology

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Data Visualization
- Hypothesis Testing
- Logistic Regression
- Interpretation of Results

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Jupyter Notebook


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

This is an exploratory finding. The survey measures stated interest, and it cannot tell us whether chewing more often causes people to try new flavors. The next step is to estimate uncertainty around the flavor gap and check how the results change after accounting for age, gender and frequency.

The notebook includes the grouped frequency counts and uses [flavor_counts.csv](flavor_counts.csv) for the original comparison. Both charts can be reproduced without individual responses.
