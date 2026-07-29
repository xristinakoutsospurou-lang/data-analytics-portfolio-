# Hospital Readmission Analysis

## Project Overview

This project analyzes hospital readmission patterns using a healthcare dataset of diabetic patients.

The goal is to identify factors associated with patient readmissions and create an interactive dashboard to support healthcare analytics insights.

## Business Questions

- What is the overall hospital readmission rate?
- Which patient groups have higher readmission risk?
- Does previous hospitalization history relate to readmissions?
- How do age, gender, and race relate to readmission patterns?
- Does length of hospital stay influence readmission rates?

## Dataset

Dataset: Diabetes 130-US hospitals for years 1999-2008

The dataset contains:

- 101,766 patient encounters
- 50 original variables
- Patient demographics
- Hospital utilization information
- Medication information
- Readmission status

## Tools Used

- Python (Pandas) for data profiling and cleaning
- SQL Server for data analysis
- Power BI for dashboard development

## Data Preparation

Performed:

- Data quality checks
- Missing value analysis
- Duplicate checks
- Feature engineering

Created additional variables:

- Readmission status classification
- Readmission flag
- Age groups
- Total visits
- Inpatient visit groups

## Key Insights

- Overall readmission rate: **46.09%**
- Patients with previous inpatient visits showed substantially higher readmission risk.
- Older age groups (70-90 years) had higher readmission rates.
- Longer hospital stays were associated with increased readmission rates.

## Dashboard

The Power BI dashboard includes:

### Executive Overview
- Total encounters
- Unique patients
- Readmission rate
- Readmission distribution
- Readmission rate by age group
- Length of stay analysis

### Patient Risk Factors
- Previous hospitalization risk
- Gender analysis
- Race analysis

## Project Structure
hospital-readmission-analysis/
│
├── data/
├── python/
├── sql/
├── powerbi/
├── images/
└── README.md


## Dashboard Preview

![Dashboard Overview](images/dashboard_overview.png)

![Risk Factors](images/risk_factors.png)