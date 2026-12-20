# Contributing to the Airline Passenger Satisfaction Project

This guide explains how team members should work with Git and GitHub. It is written for contributors who are still learning, so follow the steps in order and ask your pair lead if anything is unclear.

## 1. Before You Start

You need:

- A GitHub account that has accepted the repository invitation.
- Git installed on your computer.
- `uv` installed. It manages the project Python version and dependencies.
- Access to the dataset from Kaggle or from a teammate.

Read these files first:

- [README.md](README.md)
- [PROJECT_PLAN.md](PROJECT_PLAN.md)
- [TEAM_RESPONSIBILITIES.md](TEAM_RESPONSIBILITIES.md)

## 2. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/matan-workneh7/airline-passenger-satisfaction-analysis.git
cd airline-passenger-satisfaction-analysis
```

Do not download the repository as a ZIP unless you cannot use Git. Using Git is required so your work can be reviewed through pull requests.

## 3. Set Up Your Environment with uv

Install `uv` once per computer.

**Linux or macOS:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows PowerShell:**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen the terminal, then check:

```bash
uv --version
```

From the repository folder, create the environment and install dependencies:

```bash
uv sync
```

This reads `pyproject.toml` and `uv.lock`, downloads Python 3.11 if needed, creates `.venv/`, and installs the exact dependency versions.

Do **not** create a manual virtual environment with `python3 -m venv` and do **not** use `pip install` for project dependencies. `uv` is the standard for this project.

Start Jupyter with:

```bash
uv run jupyter lab
```

If the project environment does not appear in Jupyter, register it once:

```bash
uv run python -m ipykernel install --user --name airline-passenger-satisfaction --display-name "Python (Airline Passenger Satisfaction)"
```

Add or remove dependencies with:

```bash
uv add package-name
uv remove package-name
```

Commit both `pyproject.toml` and `uv.lock` when dependencies change.

## 4. Add the Dataset Locally

Download the dataset from [Kaggle](https://www.kaggle.com/datasets/mysarahmadbhat/airline-passenger-satisfaction).

Place both files :

```text
data/raw/airline_passenger_satisfaction.csv
data/raw/data_dictionary.csv
```

The `data/raw/` and `data/processed/` folders are ignored by Git. Never commit the dataset or generated data files.

Check that Git is ignoring the data:

```bash
git status
```

The dataset should not appear in the list of files to be committed.

### Dataset conventions

The project environment uses pandas 3, and this CSV is not identical to every other version of the Kaggle dataset. Keep these rules in mind when writing notebook code:

- **pandas 3 uses Copy-on-Write.** Avoid chained assignments such as `df["column"][mask] = value`. Use `.loc` for assignment, or create a new column explicitly.
- **Use the actual CSV column names.** Copy the exact headers from the local file or from `data/raw/data_dictionary.csv`. Do not reuse column names from other Kaggle versions of this dataset, because the names and spacing differ.
- **`0` in the service-rating columns means "not applicable".** Columns such as `Ease of Online Booking` and `In-flight Wifi Service` use a 1–5 scale where `0` is a valid recorded value, not a missing value. Do not automatically treat `0` as missing.
- **`Arrival Delay` contains actual missing values.** It is the only column with true nulls (393 rows in the current dataset) and needs deliberate handling.

Pair 1 and Pair 2 decide how to treat the `0` values as part of data preparation and EDA. Other pairs should follow that documented decision instead of inventing a different rule.

## 5. Check the Current Branch

Before starting work, make sure you are on `main` and up to date:

```bash
git checkout main
git pull origin main
```

Do not work directly on `main`.

## 6. Create a Branch

Create a new branch for your task. Use a short, descriptive name:

```bash
git checkout -b feature/data-preparation
git checkout -b feature/eda-analysis
git checkout -b feature/classification
```

For a smaller task, include the issue number:

```bash
git checkout -b feature/12-missing-value-handling
```

Use one branch per issue or small group of related work. Avoid making unrelated changes in the same branch.

## 7. Make Your Changes

Work on your notebook, code, or documentation.

General expectations:

- Keep changes focused on the issue.
- Use clear file names.
- Do not commit the dataset, virtual environment, secrets, or temporary files.
- Do not edit another pair's notebook unless you coordinate with them first.
- Pull the latest `main` if your branch becomes outdated.

## 8. Check What You Changed

See which files changed:

```bash
git status
```

Review the diff:

```bash
git diff
```

Add only the files that belong to your task:

```bash
git add notebooks/01_data_preparation.ipynb
```

Or add all intended changes:

```bash
git add .
```

Before committing, run `git status` again and confirm that no data files or unrelated files are staged.

## 9. Commit Your Changes

Write a short, clear commit message:

```bash
git commit -m "feat: add missing-value handling (#12)"
```

Useful prefixes:

- `feat:` for new work.
- `fix:` for corrections.
- `docs:` for documentation.
- `refactor:` for reorganizing code without changing behavior.
- `chore:` for setup or maintenance.

Reference the issue number in the commit message when possible.

## 10. Push Your Branch

Push your branch to GitHub:

```bash
git push -u origin feature/data-preparation
```

After the first push, you can usually use:

```bash
git push
```

## 11. Open a Pull Request

1. Open the repository on GitHub.
2. GitHub usually shows a **Compare & pull request** button for your recent branch. Click it.
3. If not, open the **Pull requests** tab and click **New pull request**.
4. Set the base branch to `main` and the compare branch to your feature branch.
5. Give the pull request a clear title.
6. Fill in the pull request template.
7. Link the issue using `Closes #<issue-number>` in the description.
8. Request a review from your pair lead.

Example:

```text
Closes #12
```

When the pull request is merged, GitHub closes the linked issue automatically.

## 12. Respond to Review Comments

Your pair lead may ask for changes.

1. Make the changes on the same branch.
2. Commit and push again.
3. The pull request updates automatically.
4. Reply to the review comment when the change is done.

Do not open a new pull request for every small correction. Keep using the same branch until the pull request is merged.

## 13. Keep Your Branch Up to Date

If `main` changes while you are working:

```bash
git checkout main
git pull origin main
git checkout feature/data-preparation
git merge main
```

Resolve any conflicts, test your work, then commit and push.

If you are unsure how to resolve a conflict, ask your pair lead before deleting or overwriting someone else's work.

## 14. Notebook Guidelines

- One notebook should have one clear owner or owning pair.
- Start with a short markdown cell explaining the purpose and owner.
- Use headings to separate sections.
- Explain important decisions in markdown, not only in code comments.
- Use relative paths such as `../data/raw/airline_passenger_satisfaction.csv`, not absolute paths from your computer.
- Run the notebook from top to bottom before opening a pull request.
- Clear large or unnecessary outputs if the notebook becomes too large.
- Do not commit datasets.
- Do not leave broken or half-finished cells in a pull request.
- If a result is important, write a short interpretation below the output.

### Data leakage rule

All preprocessing that learns from data must be fitted **after** the train/test split and **only on the training set**.

This includes:

- Missing-value imputation.
- Categorical encoding.
- Scaling and normalization.
- Any other transformation that calculates statistics from the data.

Never fit these operations on the full dataset or the test set.

## 15. Pair Lead Review Checklist

Before approving a pull request, the pair lead should check:

- [ ] The pull request is linked to the correct issue.
- [ ] The changes match the issue's deliverable.
- [ ] The notebook runs from top to bottom.
- [ ] No dataset, secrets, or unrelated files are included.
- [ ] Markdown explanations are clear.
- [ ] The train/test split is created before preprocessing is fitted.
- [ ] Preprocessing is fitted only on training data.
- [ ] The work uses the agreed prepared dataset and split, where relevant.
- [ ] The member can explain their contribution.
- [ ] The pull request is ready to merge into `main`.

If something is missing, request changes with a clear comment.

## 16. Shared Classification Review

All six members participate in classification review.

- Pair 1 implements Logistic Regression.
- Pair 2 implements Random Forest.
- Pair 3 implements Gradient Boosting.
- Pair 3 coordinates the comparison, but every pair reviews at least one other model.
- Every member should be able to explain the evaluation metrics, the confusion matrix, and the main influential features.

## 17. Do Not Commit

Do not commit:

- Raw or processed datasets.
- ZIP archives of data.
- Virtual environments.
- `.env` files or credentials.
- Personal absolute paths.
- Large generated model files unless the team explicitly agrees.
- Unrelated changes from other projects.

## 18. Common Problems

### I committed the dataset by mistake

Tell the pair lead immediately. Do not try to rewrite Git history on your own. The team will decide how to remove it safely.

### My push was rejected

Pull the latest changes first:

```bash
git pull origin main
```

Then resolve conflicts, commit, and push again.

### I am on the wrong branch

Check your branch:

```bash
git branch
```

Switch to the correct branch:

```bash
git checkout feature/data-preparation
```

### I do not know which issue to work on

Open the GitHub Issues tab, filter by your pair's label, and ask your pair lead to confirm priorities.

## 19. Team Principle

Everyone contributes. Every pair delivers. Every lead is accountable. The entire team understands the work.
