### @author - Saket Mishra

# Healthcare Claims Analytics – End-to-End Data Analysis Project

## Overview
This project simulates a real-world healthcare analytics use case using synthetic claims data.
The goal is to analyze cost drivers, provider performance, and patient risk patterns
commonly encountered by healthcare payers and insurance companies.

## Dataset
- Synthetic healthcare claims data generated using Python
- Modeled after CMS / insurance claims structure
- Includes patients, providers, diagnoses, and financial metrics

## Business Questions Answered
1. What are the key drivers of high healthcare costs?
2. Which providers are cost outliers compared to peers?
3. Which patients represent high utilization and financial risk?
4. How do claim costs trend over time by diagnosis category?

## Analytics Techniques
- Data cleaning & validation
- Dimensional modeling (Star Schema)
- Aggregations & KPIs
- Cost outlier detection
- Time-series trend analysis

## Tech Stack
- Python (Pandas, NumPy, Faker)

## Run It
```bash
git clone https://github.com/Mishra95Saket/End-To-End_Healthcare_Data_Analytics.git
cd End-To-End_Healthcare_Data_Analytics
pip install -r requirements.txt
python source/data_generation.py
python source/data_cleaning.py
python source/feature_engineering.py
python source/analytics.py
```

The first script creates 50,000 claims for about 4,000 patients. The random seed is fixed, so you'll get the same data each time.

## Next Steps
- Give each diagnosis its own cost pattern. Every claim amount is drawn the same way for now, so differences between diagnoses are random.
- Chart the monthly trends
