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

## Project Materials

- [Final project report (PDF)](./Airline%20Passenger%20Satisfaction%20-%20Project%20Report.pdf) — summarizes the data preparation, exploratory findings, model comparison, and steps to reproduce the results.
- [Project presentation (Google Slides)](https://docs.google.com/presentation/d/1l8fTA7XVhW7rba4h-rUmV_9olKvj5ORxqFsYHnzd9EQ/edit?usp=sharing)
- [Team standup recordings — two sessions (Google Drive folder)](https://drive.google.com/drive/folders/1dWUcTSuK-2Go0EsJ98OwqrmSunWt2K6D?usp=sharing)

## Dataset

**Source:** [Airline Passenger Satisfaction — Kaggle](https://www.kaggle.com/datasets/mysarahmadbhat/airline-passenger-satisfaction)

The dataset contains approximately 129,880 passenger survey records and 24 columns, including:

- Passenger demographics and customer type.
- Travel type and travel class.
- Flight distance and delays.
- Airline service ratings.
- Overall passenger satisfaction.

**Target column:** `Satisfaction`

The actual CSV uses the column name `Satisfaction` (capital S) with these values:

- `Satisfied`
- `Neutral or Dissatisfied`

The data preparation notebook verifies the column name and values before any modeling. The proposed encoding is `Satisfied = 1` and `Neutral or Dissatisfied = 0`.

### Dataset files are not stored in Git

Raw and processed data are intentionally excluded from this public repository.

- Download the dataset ZIP from the Kaggle link above and extract it. The ZIP contains two files, and **both are required** (the data preparation notebook reads both):
  - `data/raw/airline_passenger_satisfaction.csv`
  - `data/raw/data_dictionary.csv`
- Do not commit raw data, processed data, archives, or extracted CSV files.

The repository keeps the `data/raw/` and `data/processed/` folders with `.gitkeep` files so the structure is clear, but their contents are ignored by Git.

## Team Members and Responsibilities

| Pair | Members | Lead | Responsibility | Classification model |
|---|---|---|---|---|
| Pair 1 | Gelila Fassil, Amen Segni | Gelila Fassil | Data inspection, cleaning, preprocessing, and pipeline | Logistic Regression |
| Pair 2 | Suraphel Nega, Mikiyas Zewdu | Suraphel (Sura) Nega | Exploratory Data Analysis and visualizations | Random Forest |
| Pair 3 | Matan Workneh, Mahlet Adisu | Matan Workneh | Classification coordination, comparison, and Gradient Boosting | Gradient Boosting |

See [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md) for the full accountability structure.

### Shared Responsibility

Classification is a shared responsibility across all six members. Every pair implements one model:

- **Pair 1:** Logistic Regression
- **Pair 2:** Random Forest
- **Pair 3:** Gradient Boosting

Pair 3 coordinates the overall comparison, but all six members participate in understanding, reviewing, evaluating, and interpreting the models. All three models must use the same prepared dataset, the same preprocessing pipeline, and the same train/test split.

## Planned Analysis

### 1. Data Preparation

- Dataset inspection and target verification.
- Missing-value and duplicate checks.
- Data cleaning and preprocessing.
- Feature selection and encoding.
- Train/test splitting **before** fitting any preprocessing step.
- Reproducible preprocessing pipeline.

### 2. Exploratory Data Analysis

- Passenger demographic analysis.
- Satisfaction distribution.
- Service rating analysis.
- Flight delay analysis.
- Passenger group comparisons.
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

```text
airline-passenger-satisfaction-analysis/
├── README.md
├── TEAM_RESPONSIBILITIES.md
├── PROJECT_PLAN.md
├── CONTRIBUTING.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
├── .github/
│   └── pull_request_template.md
├── data/
│   ├── raw/                  # local dataset files only; ignored by Git
│   └── processed/            # generated outputs only; ignored by Git
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── 03_classification.ipynb
├── src/
│   └── preprocessing/        # reusable preprocessing code
├── reports/
│   ├── figures/              # exported visualizations
│   └── final_report/         # final written report
└── resources/
    └── references.md
```

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis.git
cd airline-passenger-satisfaction-analysis
```

### 2. Install uv

`uv` manages the Python version, virtual environment, and project dependencies. Install it once per computer.

**Linux or macOS:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows PowerShell:**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Other installation options are listed in the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

After installing, close and reopen your terminal, then check:

```bash
uv --version
```

### 3. Create the environment and install dependencies

From the repository folder, run:

```bash
uv sync
```

This command:

- Reads `pyproject.toml` and `uv.lock`.
- Downloads Python 3.11 if it is not already available.
- Creates the local `.venv/` environment.
- Installs the exact dependency versions recorded in `uv.lock`.

You do **not** need to run `python3 -m venv` or `pip install` manually. The `.venv/` folder is local and ignored by Git.

If a teammate updates `pyproject.toml` or `uv.lock`, run `uv sync` again after pulling the latest changes.

### 4. Add the dataset locally

Download the dataset ZIP from Kaggle, extract it, and place **both** files here:

```text
data/raw/airline_passenger_satisfaction.csv
data/raw/data_dictionary.csv
```

Do not commit the file. It is already excluded by `.gitignore`.

### 5. Start Jupyter

```bash
uv run jupyter lab
```

`uv run` uses the project environment automatically, so you do not need to activate `.venv/` first.

Open the notebook for your pair:

- Pair 1: `notebooks/01_data_preparation.ipynb`
- Pair 2: `notebooks/02_exploratory_data_analysis.ipynb`
- Pair 3: `notebooks/03_classification.ipynb`

If Jupyter does not show the project environment, register it as a kernel:

```bash
uv run python -m ipykernel install --user --name airline-passenger-satisfaction --display-name "Python (Airline Passenger Satisfaction)"
```

Then choose **Python (Airline Passenger Satisfaction)** as the kernel in the notebook. You normally run this registration command only once.

### 6. Common uv commands

Run Python through the project environment:

```bash
uv run python --version
uv run python path/to/script.py
```

Add or remove a dependency:

```bash
uv add package-name
uv remove package-name
```

After adding or removing a dependency, `uv` updates `pyproject.toml` and `uv.lock`. Run `uv sync` to make sure your local environment matches the lock file, then commit both files together.

## Project Documentation

- [PROJECT_PLAN.md](PROJECT_PLAN.md) — workflow, dependencies, schedule, and risks.
- [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md) — pair roles, leads, and shared classification duties.
- [CONTRIBUTING.md](CONTRIBUTING.md) — Git, branch, commit, pull request, notebook, and review instructions.
- [resources/references.md](resources/references.md) — dataset source and learning references.

## Internal Schedule

These are internal team milestones, **not** a final project submission deadline.

| Date | Focus |
|---|---|
| December 14 | Team onboarding, repository familiarization, and environment readiness. No technical deliverables. |
| December 15 | Dataset inspection; EDA questions; classification approach and metrics; initial exploration; classification notebook setup and algorithm research. |
| December 16 | Data cleaning and preprocessing; EDA visualizations; Gradient Boosting setup. |
| December 17 | Preprocessing pipeline and train/test split; EDA using prepared data; classification integration. |
| December 18 | Validate prepared dataset; complete EDA notebook; initial implementations and evaluations of classification models. |
| December 19 | Team review, demonstrations, findings discussion, and remaining work. |

## Collaboration

- Do not commit directly to `main`.
- Create a branch for each task, for example:
  - `feature/data-preparation`
  - `feature/eda-analysis`
  - `feature/classification`
- Open a pull request and ask your pair lead to review it.
- Link the relevant issue in the pull request and use `Closes #<issue-number>` when the work is complete.
- See [CONTRIBUTING.md](CONTRIBUTING.md) for step-by-step instructions.

All members are expected to:

- Communicate progress regularly.
- Meet assigned internal deadlines.
- Document their work clearly.
- Commit and push contributions to GitHub.
- Review and understand the overall project.

## Tools and Technologies

- Python
- uv for Python environment and dependency management
- Jupyter Notebook
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Git and GitHub

## Project Status

**Status:** Setup and onboarding.

Repository documentation and the task board are being prepared. The actual analysis and model implementation will be completed by the assigned pairs.
