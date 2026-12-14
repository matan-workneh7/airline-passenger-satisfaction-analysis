# Project Plan — What Drives Airline Passenger Satisfaction?

## 1. Purpose

This document explains how the six-member team will organize and complete the Airline Passenger Satisfaction data mining project. It covers the workflow, dependencies, internal schedule, technical constraints, and task-tracking approach.

The plan supports parallel work across three pairs while keeping the final analysis consistent and reproducible.

## 2. Problem Statement

**Research question:**

> What factors are most influential in determining airline passenger satisfaction, and how accurately can we classify passengers based on their travel experiences?

**Dataset:** Airline Passenger Satisfaction  
**Source:** [Kaggle — mysarahmadbhat/airline-passenger-satisfaction](https://www.kaggle.com/datasets/mysarahmadbhat/airline-passenger-satisfaction)

The dataset contains approximately 129,880 passenger survey records and 24 columns.

**Target column:** `Satisfaction`

The actual CSV uses the column name `Satisfaction` (capital S). Its two observed values are:

- `Satisfied`
- `Neutral or Dissatisfied`

Proposed modeling encoding:

- `Satisfied = 1` (positive class)
- `Neutral or Dissatisfied = 0`

The data preparation notebook must verify the column name and the complete set of unique values before modeling begins.

## 3. Analysis Type

The main analysis is **supervised binary classification**.

Three models will be implemented:

| Pair | Model |
|---|---|
| Pair 1 — Data Preparation | Logistic Regression |
| Pair 2 — Exploratory Data Analysis | Random Forest |
| Pair 3 — Classification | Gradient Boosting |

EDA, data preparation, model interpretation, and visualization support the classification analysis.

All models must use:

- The same cleaned and prepared dataset.
- The same preprocessing logic.
- The same train/test split.
- The same target encoding.
- The same evaluation metrics.

## 4. Deliverables

1. A documented data preparation notebook and reusable preprocessing pipeline.
2. A processed dataset and persisted train/test split produced without data leakage.
3. An EDA notebook with visualizations, observations, and interpreted findings.
4. Three classification models implemented and evaluated by the three pairs.
5. A unified model comparison and interpretation of influential features.
6. A final report and presentation.
7. A clean, understandable GitHub repository with tracked issues and reviewed pull requests.

## 5. Workflow and Parallel Tracks

The project is designed so that no pair has to wait idly for another pair.

```mermaid
flowchart TD
    subgraph P1[Pair 1 - Data Preparation]
        A1[DP1 Dataset inspection] --> A2[DP2 Data quality investigation]
        A2 --> A3[DP3 Cleaning and missing values]
        A2 --> A4[DP4 Encoding and feature plan]
        A3 --> A5[DP5 Preprocessing pipeline]
        A4 --> A5
        A5 --> A6[DP6 Train/test split and handoff]
    end

    subgraph P2[Pair 2 - EDA]
        B1[EDA1 Questions and plan] --> B2[EDA2 Raw-data exploration]
        B2 --> B3[EDA3-EDA5 Focused analyses]
        B3 --> B4[EDA6 Final EDA notebook]
    end

    subgraph P3[Pair 3 - Classification]
        C1[CL1 Experiment design] --> C2[CL2 Notebook setup and research]
        A6 --> C3[CL3-CL5 Model implementations]
        C2 --> C3
        C3 --> C4[CL6 Model comparison]
        C4 --> C5[CL7 Feature interpretation]
        C3 --> C6[CL8 Cross-pair review]
    end

    A6 -. prepared training data .-> B3
    B4 --> D1[DOC1 Final report integration]
    C5 --> D1
```

### Parallel work rules

- **Pair 2** may start EDA on the raw dataset immediately after defining its questions. Anything that could influence feature or model choices must be repeated or confirmed on the prepared training data after DP6.
- **Pair 3** may define the experiment, research the algorithms, and prepare the classification notebook before the pipeline is finished. Final training must wait for DP6.
- **Pair 1** owns the prepared dataset and pipeline. DP6 is the formal handoff checkpoint.
- **Pair 3** coordinates model comparison but does not exclusively own classification.
- **All pairs** implement one model and review the work of another pair.

## 6. Dependency Summary

| Deliverable | Depends on | Enables |
|---|---|---|
| DP1 — Dataset inspection | — | DP2, EDA1, CL1 |
| DP2 — Data quality investigation | DP1 | DP3, DP4 |
| DP3 — Cleaning and missing-value handling | DP2 | DP5 |
| DP4 — Encoding and feature preparation plan | DP2 | DP5 |
| DP5 — Preprocessing pipeline | DP3, DP4 | DP6 |
| DP6 — Train/test split and prepared-data handoff | DP5 | CL3, CL4, CL5, final EDA pass |
| EDA1 — EDA questions and plan | — | EDA2 |
| EDA2 — Initial passenger exploration | EDA1 | EDA3, EDA4, EDA5 |
| EDA3–EDA5 — Focused analyses | EDA2; final pass after DP6 | EDA6 |
| EDA6 — Final EDA notebook | EDA3–EDA5 | DOC1 |
| CL1 — Classification experiment design | — | CL2, CL3, CL4, CL5 |
| CL2 — Notebook setup and algorithm research | CL1 | CL3–CL5 |
| CL3–CL5 — Three model implementations | DP6, CL1 | CL6, CL8 |
| CL6 — Unified model comparison | CL3–CL5 | CL7, DOC1 |
| CL7 — Feature importance and interpretation | CL6 | DOC1 |
| CL8 — Cross-pair review | CL3–CL5 | DOC3 |
| DOC1 — Final report integration | EDA6, CL6, CL7 | Final submission package |
| DOC2 — Demo/presentation | EDA6, CL6 | Internal review |
| DOC3 — Team review and remaining-work plan | EDA6, CL6, CL7, CL8 | Final integration |

## 7. Internal Schedule

These are internal team milestones, **not** a final project submission deadline.

| Date | Focus | Notes |
|---|---|---|
| **December 14** | Team onboarding, repository familiarization, and environment readiness. | No technical deliverables. No dataset investigation, analysis, experiment design, or implementation is due on this day. |
| **December 15** | Dataset inspection; target verification; EDA questions; classification approach and metrics; initial passenger exploration; classification notebook setup and algorithm research. | First official technical working day. |
| **December 16** | Data cleaning and preprocessing; EDA visualizations; Gradient Boosting setup. | |
| **December 17** | Preprocessing pipeline and train/test split; EDA using prepared data; classification integration. | |
| **December 18** | Validate prepared dataset; complete EDA notebook; initial implementations and evaluations of classification models. | |
| **December 19** | Team review, demonstrations, findings discussion, and remaining work. | Internal review, not final submission. |

## 8. Data Leakage Prevention Protocol

The following order is mandatory for all pairs:

1. Load the raw dataset.
2. Verify the target column and values.
3. Drop `ID` as a non-predictive identifier.
4. Separate features (`X`) and target (`y`).
5. **Split into training and test sets before fitting any preprocessing operation.**
6. Fit imputers, encoders, scalers, and any other learned transformations **only on the training set**.
7. Transform the test set using the already-fitted objects.
8. Persist the split and the fitted preprocessing pipeline.
9. Train all three models on the same training data.
10. Evaluate all three models on the same untouched test set.
11. Perform cross-validation only inside the training set.

Proposed defaults, to be confirmed in CL1 and DP6:

- 80/20 train/test split.
- Stratified sampling on `Satisfaction`.
- Fixed `random_state` recorded in code and documentation.

Rules:

- Never fit preprocessing on the full dataset.
- Never fit preprocessing on the test set.
- Never tune using the test set.
- Never create features from the target.
- EDA that informs feature or model choices must use the training split. Full-data descriptive summaries may be reported separately and clearly labeled.

## 9. Dataset Handling

- The dataset is downloaded from Kaggle and stored locally at `data/raw/airline_passenger_satisfaction.csv`.
- Raw and processed data are excluded from Git.
- The repository contains only `.gitkeep` files inside `data/raw/` and `data/processed/`.
- Do not commit archives, extracted CSV files, generated model files, or large notebook outputs.
- Do not delete another member's local dataset files.
- The data dictionary is kept locally and summarized in the project documentation.

## 10. GitHub Task Tracking

GitHub Issues are the main task-tracking system.

### Labels

- `data-preparation`
- `eda`
- `classification`
- `shared`
- `documentation`
- `priority-high`
- `priority-medium`
- `priority-low`

### Milestones

| Milestone | Internal due date |
|---|---|
| Phase 1 — Discovery & Setup | 2026-12-15 |
| Phase 2 — Preparation & Exploration | 2026-12-17 |
| Phase 3 — Modeling & Validation | 2026-12-18 |
| Phase 4 — Review & Integration | 2026-12-19 |

### Issue map

Each issue number below links to the created GitHub issue. Every issue contains its own detailed tasks, deliverable, acceptance criteria, dependencies, and target date.

| ID | GitHub issue | Issue title | Target date |
|---|---|---|---|
| DP1 | [#1](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/1) | Inspect dataset, verify the `Satisfaction` target, and document the data dictionary | Dec 15 |
| DP2 | [#2](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/2) | Investigate data quality: missing values, duplicates, invalid ranges, class balance | Dec 15 |
| DP3 | [#3](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/3) | Clean data and handle missing values | Dec 16 |
| DP4 | [#4](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/4) | Decide categorical encoding and feature preparation strategy | Dec 16 |
| DP5 | [#5](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/5) | Build reproducible preprocessing pipeline in `src/preprocessing/` | Dec 17 |
| DP6 | [#6](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/6) | Create train/test split and validate prepared dataset handoff | Dec 18 |
| EDA1 | [#7](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/7) | Define EDA questions and analysis plan | Dec 15 |
| EDA2 | [#8](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/8) | Initial passenger exploration using raw data | Dec 15 |
| EDA3 | [#9](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/9) | Satisfaction distribution and demographic analysis | Dec 16–17 |
| EDA4 | [#10](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/10) | Airline service rating analysis | Dec 17 |
| EDA5 | [#11](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/11) | Flight delay and travel-characteristics analysis | Dec 17 |
| EDA6 | [#12](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/12) | Finalize EDA notebook, export figures, summarize findings | Dec 18 |
| CL1 | [#13](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/13) | Define classification experiment, label mapping, metrics, and validation approach | Dec 15 |
| CL2 | [#14](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/14) | Set up classification notebook and research the three algorithms | Dec 15 |
| CL3 | [#15](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/15) | Implement and evaluate Logistic Regression | Dec 18 |
| CL4 | [#16](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/16) | Implement and evaluate Random Forest | Dec 18 |
| CL5 | [#17](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/17) | Set up and implement Gradient Boosting | Dec 16 setup; Dec 18 evaluation |
| CL6 | [#18](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/18) | Unified comparison and evaluation of all three models | Dec 18–19 |
| CL7 | [#19](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/19) | Feature importance and model interpretation | Dec 19 |
| CL8 | [#20](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/20) | Cross-pair review of classification notebooks and results | Dec 19 |
| DOC1 | [#21](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/21) | Integrate data preparation, EDA, and classification into the final report | After Dec 19 review |
| DOC2 | [#22](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/22) | Prepare demo/presentation for the Dec 19 internal review | Dec 19 |
| DOC3 | [#23](https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis/issues/23) | Conduct team review and document remaining work | Dec 19 |

### GitHub Projects board (planned)

A **private** GitHub Projects board will be connected to this repository after the task setup is complete and the required project authentication is available. It will track the 23 issues through four statuses:

- Not Started
- In Progress
- Awaiting Review
- Done

Board fields will support filtering and grouping by:

- Pair
- Responsibility
- Priority
- Internal target date
- Milestone

The board will not change the repository's public visibility or permissions.

## 11. Definition of Done

A task is complete when:

- The issue's acceptance criteria are met.
- The work is committed on a feature branch and merged through a reviewed pull request.
- The notebook or code runs from top to bottom with the documented local data.
- The deliverable is documented clearly enough for another team member to understand.
- No dataset files, secrets, or unrelated changes are included.
- The relevant issue is closed through the pull request.

## 12. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Dataset access problems | Document the Kaggle source; share the dataset privately outside Git if needed. |
| Inconsistent preprocessing across models | Pair 1 owns the pipeline; DP6 hands off the saved split and pipeline; all models use them. |
| Data leakage | Split before fitting; fit only on training data; review CL3–CL5 against DP6. |
| Notebook merge conflicts | One owning pair per notebook; pull `main` before starting work; keep commits focused. |
| Pair 2 or Pair 3 waiting for Pair 1 | Pair 2 starts on raw data; Pair 3 starts with experiment design and research; final models wait only for DP6. |
| Unclear ownership | Pair leads coordinate; each issue has labels, milestone, and acceptance criteria. |
| Accidental data commit | `.gitignore` blocks `data/`; PR checklist requires verification. |
| Scope creep | Issues define deliverables and acceptance criteria; new work becomes a new issue. |

## 13. Scope Boundaries

This plan organizes the workspace and task management. It does not contain the analysis results or model implementations. Those are completed by the assigned pairs through their notebooks, pipeline code, and pull requests.

No final submission date is set in this document. The December 14–19 dates are internal team milestones only.
