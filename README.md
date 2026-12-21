# Customer Churn Analysis

## Project Overview
This project focuses on analyzing customer churn in a telecom-style business dataset using Python. The goal is to understand customer behavior, identify churn patterns, and generate useful business insights.

## Dataset Information
- Total Records: 1,000 customers
- Total Columns: 14
- Dataset Type: Synthetic (created for learning and portfolio purposes)

### Important Columns
- Customer_ID
- Gender
- Senior_Citizen
- Partner
- Dependents
- Tenure_Months
- Phone_Service
- Internet_Service
- Contract
- Paperless_Billing
- Payment_Method
- Monthly_Charges
- Total_Charges
- Churn

## Project Steps
1. Dataset Creation
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Data Visualization
5. Business Insights

## Key Results
- Total Customers: 1,000
- Churned Customers: 301
- Customers Retained: 699
- Overall Churn Rate: 30.1%
- Average Monthly Charges: 68.56
- Average Tenure: 36.84 months

## Business Insights
- Month-to-month contract customers have the highest churn rate (41.41%).
- One-year contract customers have a churn rate of 13.88%.
- Two-year contract customers have a churn rate of 18.81%.
- In this dataset, average monthly charges are 66.19 for churned customers and 74.08 for retained customers.

These findings describe the generated dataset and do not establish real-world causation.

## Visualizations
The project includes five charts:
1. Churn Distribution
2. Contract-wise Churn
3. Gender-wise Churn
4. Monthly Charges vs Churn
5. Tenure vs Churn

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## How to Run the Project

Install the required libraries:

```bash
py -m pip install pandas numpy matplotlib seaborn
```

Run the scripts in this order:

```bash
py dataset.py
py data_cleaning.py
py churn_analysis.py
py visualization.py
py business_insights.py
```

## Project Structure

```text
Customer_Churn_Analysis/
│
├── dataset.py
├── data_cleaning.py
├── churn_analysis.py
├── visualization.py
├── business_insights.py
├── customer_churn.csv
├── cleaned_customer_churn.csv
├── README.md
│
└── Visualizations/
    ├── churn_distribution.png
    ├── contract_churn.png
    ├── gender_churn.png
    ├── monthly_charges_churn.png
    └── tenure_churn.png
```

## Conclusion
This project demonstrates how Python can be used to clean, analyze, and visualize customer data to identify churn patterns and support data-driven business decisions.