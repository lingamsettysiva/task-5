# task-5   Extract insights using visual and statistical exploration
# Task 5: Exploratory Data Analysis (EDA) on Titanic Dataset

## Objective

Perform Exploratory Data Analysis (EDA) using Python libraries such as Pandas, Matplotlib, and Seaborn to understand the dataset, identify patterns, relationships, and generate insights through visualizations.

## Tools Used

* Python
* Pandas
* Matplotlib
* Seaborn
* VS Code

## Dataset

Titanic Dataset (Excel Format)

## Steps Performed

### 1. Data Loading

* Loaded the Titanic dataset using Pandas.
* Displayed the first few records using `head()`.

### 2. Data Exploration

* Used `info()` to inspect data types and missing values.
* Used `describe()` to obtain statistical summaries.
* Used `value_counts()` to analyze categorical distributions.

### 3. Data Cleaning

* Checked for missing values using `isnull().sum()`.
* Identified columns requiring preprocessing.

### 4. Data Visualization

#### Histogram

* Visualized Age distribution.
* Observed that most passengers were between 20 and 40 years old.

#### Boxplot

* Visualized Fare distribution.
* Identified several fare outliers.

#### Scatter Plot

* Analyzed the relationship between Age and Fare.
* Found no strong linear relationship.

#### Pairplot

* Explored relationships among numerical features.
* Observed patterns between Fare, Passenger Class, and Age.

#### Heatmap

* Generated a correlation matrix.
* Identified correlations among numerical variables.

## Key Findings

1. The dataset contains missing values in Age, Fare, and Cabin columns.
2. Most passengers belong to Passenger Class 3.
3. The majority of passengers are young adults.
4. Fare distribution is highly skewed with several outliers.
5. Passenger Class and Fare show noticeable correlation.
6. No strong relationship exists between Age and Fare.
7. Additional preprocessing is recommended before building machine learning models.

## Conclusion

The exploratory data analysis provided valuable insights into passenger demographics, ticket fares, and data quality issues. The visualizations helped identify trends, distributions, and relationships among variables, forming a strong foundation for future predictive modeling tasks.

## Author

Siva Lingamsetty
