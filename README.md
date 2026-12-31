# Mint vs. Fruit: Who Would Try a New Gum Flavor?

**Yiğit Berat Günsal | Sabancı University | DSA 210**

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

The fruit group was **4.7 percentage points higher** in this sample. Excluding undecided responses widened the gap to 5.9 points. Both comparisons measure what people said they would try. The next step is to check how much uncertainty surrounds the gap.
