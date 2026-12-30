# Task 4: Data Storytelling & Statistical Validation

ApexPlanet Data Analytics Internship

## Objective
Find out whether Electronics orders have a different average value from other orders.

## Result
Welch's t-test: p = 0.41. There is no statistically significant difference,
so the data does not support moving budget on order value alone.

## Files
- `Task4_Final_Presentation.pptx`: final presentation
- `hypothesis_testing_summary.md`: test setup, results and conclusion
- `hypothesis_test.py`: cleaning and analysis code
- `ApexPlanet_DataAnalytics_Dataset_1.xlsx`: original data
- `cleaned_sales_data.csv`: cleaned data

## How to run
    pip install pandas scipy openpyxl
    python hypothesis_test.py

## Note
Unit prices vary implausibly within each product, so the dataset appears to be
sample data.
