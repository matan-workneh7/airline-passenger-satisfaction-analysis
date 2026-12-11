# Airline Passenger Satisfaction Analysis

## Project Overview

This project investigates the factors associated with airline passenger satisfaction using data mining techniques.

Using the Airline Passenger Satisfaction dataset, we aim to understand passenger experiences, identify patterns in satisfaction, and develop classification models that can predict whether a passenger is satisfied or neutral/dissatisfied.

## Research Question

**What factors are most influential in determining airline passenger satisfaction, and how accurately can we classify passengers based on their travel experiences?**

## Project Objectives

1. Explore passenger demographics, travel characteristics, service ratings, and flight delays.
2. Identify patterns and relationships associated with passenger satisfaction.
3. Apply supervised classification algorithms to predict passenger satisfaction.
4. Evaluate and compare classification model performance.
5. Interpret findings and develop actionable recommendations for airlines.

## Dataset

**Source:** [Airline Passenger Satisfaction — Kaggle](https://www.kaggle.com/datasets/mysarahmadbhat/airline-passenger-satisfaction)

The dataset contains approximately 129,880 passenger survey records and 24 columns, including:

- Passenger demographics and customer type.
- Travel type and travel class.
- Flight distance and delays.
- Airline service ratings.
- Overall passenger satisfaction.

**Target variable:** `satisfaction`

- Satisfied
- Neutral or Dissatisfied

## Team Members and Responsibilities

| Pair | Members | Lead | Responsibility |
|---|---|---|---|
| Pair 1 | Gelila Fassil, Amen Segni | Gelila | Data inspection, cleaning, and preprocessing |
| Pair 2 | Suraphel Nega, Mikiyas Zewdu | Suraphel (Sura) | Exploratory Data Analysis and visualizations |
| Pair 3 | Matan Workneh, Mahlet Adisu | Matan | Classification implementation and evaluation |

### Shared Responsibility

Classification is a shared responsibility across all six members. Everyone is expected to participate in understanding, implementing, evaluating, and interpreting the classification models.

All members will also contribute to interpreting findings, developing recommendations, and preparing the final presentation.

## Planned Analysis

### 1. Data Preparation
- Dataset inspection.
- Missing-value and duplicate checks.
- Data cleaning and preprocessing.
- Feature selection and encoding.
- Train-test splitting.

### 2. Exploratory Data Analysis
- Passenger demographic analysis.
- Satisfaction distribution.
- Service rating analysis.
- Flight delay analysis.
- Visualizations and interpretation.

### 3. Supervised Classification
We plan to investigate three classification algorithms:

- Logistic Regression
- Random Forest
- Gradient Boosting

Models will be evaluated using appropriate classification metrics, including accuracy, precision, recall, F1-score, and confusion matrices.

### 4. Insights and Recommendations
Interpret the results and identify practical opportunities for airlines to improve passenger satisfaction.

## Repository Structure

The repository will be organized into the following sections:

- `data/` — Dataset files.
- `notebooks/` — Data preparation, EDA, and classification notebooks.
- `src/` — Reusable Python code.
- `reports/` — Project findings, figures, and final report.
- `resources/` — References, learning materials, and project guides.

## Tools and Technologies

- Python
- Jupyter Notebook
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Git and GitHub

## Collaboration

Each pair is responsible for its assigned deliverables. Pair leads coordinate work, monitor progress, review deliverables, and report progress to the team.

All members are expected to:
- Communicate progress regularly.
- Meet assigned deadlines.
- Document their work.
- Commit and push their contributions to GitHub.
- Review and understand the overall project.

## Project Status

**Status:** Planning and setup

More project documentation, notebooks, datasets, and findings will be added as the project progresses.
