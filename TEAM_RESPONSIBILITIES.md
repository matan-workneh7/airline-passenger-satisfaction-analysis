# Team Responsibilities and Accountability

## 1. Team Structure

The project consists of six members organized into three pairs. Each pair has a designated lead responsible for coordinating activities and ensuring deliverables are completed.

| Pair | Members | Lead |
|---|---|---|
| Pair 1 — Data Preparation | Gelila Fassil, Amen Segni | Gelila Fassil |
| Pair 2 — Exploratory Data Analysis | Suraphel Nega, Mikiyas Zewdu | Suraphel Nega |
| Pair 3 — Classification | Matan Workneh, Mahlet Adisu | Matan Workneh |

## 2. Pair Responsibilities

### Pair 1 — Data Preparation

**Lead:** Gelila Fassil  
**Member:** Amen Segni

Responsibilities:

- Load and inspect the dataset.
- Examine data types, missing values, duplicates, and inconsistencies.
- Clean and preprocess the data.
- Handle missing values appropriately.
- Encode categorical variables where necessary.
- Identify relevant features and remove irrelevant columns.
- Prepare a reproducible preprocessing pipeline.
- Prepare the dataset for exploratory analysis and classification.
- Implement and evaluate the **Logistic Regression** classifier using the agreed preprocessing pipeline and train/test split.

**Expected Deliverable:** A documented data preparation notebook, a reproducible preprocessing pipeline, and the initial Logistic Regression implementation and evaluation.

### Pair 2 — Exploratory Data Analysis (EDA)

**Lead:** Suraphel Nega  
**Member:** Mikiyas Zewdu

Responsibilities:

- Analyze passenger demographics and travel characteristics.
- Examine passenger satisfaction across different groups.
- Explore service ratings and their relationship with satisfaction.
- Investigate departure and arrival delays.
- Create meaningful visualizations.
- Identify patterns and potential factors associated with passenger satisfaction.
- Interpret findings and communicate useful insights.
- Implement and evaluate the **Random Forest** classifier using the agreed preprocessing pipeline and train/test split.

**Expected Deliverable:** An EDA notebook containing visualizations, observations, and meaningful insights, plus the initial Random Forest implementation and evaluation.

### Pair 3 — Classification

**Lead:** Matan Workneh  
**Member:** Mahlet Adisu

Responsibilities:

- Define the classification problem and target variable.
- Coordinate the implementation of classification algorithms across all three pairs.
- Define the shared classification experiment, evaluation metrics, and comparison approach.
- Implement and evaluate the **Gradient Boosting** classifier using the agreed preprocessing pipeline and train/test split.
- Train and test the models.
- Evaluate model performance using appropriate metrics.
- Coordinate the comparison of all three models.
- Investigate influential features.
- Interpret model results and their implications for airlines.

**Expected Deliverable:** A classification notebook containing all three model integrations, evaluation results, comparisons, and interpretations, with Gradient Boosting implemented by Pair 3.

## 3. Shared Classification Responsibility

Classification is a shared responsibility across all six members.

Each pair implements one classification model:

| Pair | Model |
|---|---|
| Pair 1 — Data Preparation | Logistic Regression |
| Pair 2 — Exploratory Data Analysis | Random Forest |
| Pair 3 — Classification | Gradient Boosting |

All three models must use the same prepared dataset, the same preprocessing pipeline, and the same train/test split. No model may fit preprocessing operations on the full dataset or on the test set.

Every member is expected to participate in:

1. Understanding the classification problem.
2. Understanding the selected algorithms.
3. Participating in model implementation and experimentation.
4. Reviewing model evaluation metrics.
5. Interpreting classification results.
6. Discussing influential features and their implications.
7. Developing recommendations based on the findings.
8. Reviewing another pair's model and notebook before the team review.

Pair 3 coordinates the overall comparison, but classification knowledge and participation are expected from everyone.

## 4. Responsibilities of Pair Leads

Each pair lead is accountable for:

- Dividing tasks fairly between pair members.
- Ensuring both members actively contribute.
- Organizing and monitoring pair activities.
- Tracking deadlines and deliverables.
- Reviewing the quality and correctness of submitted work.
- Ensuring code and findings are documented.
- Reporting progress, challenges, and completed work to the team.
- Ensuring both members understand their contributions.

Being a lead does not mean completing all the work individually. It means ensuring that the pair works collaboratively and delivers its assigned responsibilities.

## 5. Responsibilities of All Team Members

Every member must:

- Complete assigned tasks within agreed deadlines.
- Communicate challenges early.
- Maintain clear and organized code.
- Document their work.
- Commit and push contributions to GitHub.
- Review and understand the overall project.
- Participate in report writing and presentation preparation.
- Be able to explain their technical contributions and findings.

## 6. Collaboration and Accountability

Each pair is responsible for its assigned deliverables, while its lead is accountable for coordinating progress and reporting completion.

All members remain collectively responsible for the success and quality of the project.

The team will maintain regular communication to discuss progress, resolve challenges, and ensure that work across the three pairs is consistent and integrated.

---

**Team principle:** Everyone contributes. Every pair delivers. Every lead is accountable. The entire team understands the work.
