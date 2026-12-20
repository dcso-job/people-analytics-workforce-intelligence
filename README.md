# Predictive People Analytics and Workforce Intelligence in the Global CFD, Forex and iGaming Industries

**Dickson Channel | HR leadership × Data Science × AI × Business Strategy**

> **Synthetic-data portfolio case study.** All 5,000 employee records, outcomes, compensation and business assumptions are fictional. This is a reproducible learning project, not a claim of real-world industry performance or a tool for individual employment decisions.

## Executive overview

How could a regional People leadership team identify workforce patterns, improve aggregate retention planning and assess a predictive model responsibly?

The case study represents three hypothetical business archetypes across four regions and seven departments. Analysis combines workforce composition, annualized USD base payroll, descriptive exit rates, compensation by level, two supervised machine-learning models, a dummy benchmark, and fairness screening.

**Prediction horizon:** snapshot at 31 December 2025; simulated voluntary departure during 2026 (binary outcome).

### Workforce at a glance

| Metric | Synthetic cohort |
|---|---:|
| Baseline employees | 5,000 |
| Simulated voluntary exits | 1,212 |
| 12-month exit prevalence | 24.24% |
| Baseline annualized base payroll | USD 255,618,900 |
| Regions | 4 |
| Departments | 7 |

The exit rate is baseline-cohort incidence, not a turnover ratio calculated using average headcount. Payroll excludes bonuses, benefits, taxes and FX variation; it is not a market estimate.

![Synthetic exit rates by industry and department](outputs/01_exit_patterns.png)

Training-sample patterns: Customer Operations (34.2%) and Sales & Partnerships (30.8%) show the highest simulated department rates. The 20–40 hour overtime group shows a higher exit rate than the 0–5 hour group. These patterns were deliberately embedded into the generator; they do not establish industry trends or causation.

## Predictive performance

The 80/20 stratified split yields 4,000 training and 1,000 holdout records. Five-fold cross-validation selects by ROC-AUC. Preprocessing is included inside each pipeline and fitted only on training folds.

| Model | Mean CV ROC-AUC | CV average precision |
|---|---:|---:|
| Logistic regression | 0.780 | 0.566 |
| Random forest | 0.765 | 0.535 |
| Dummy prevalence baseline | 0.500 | 0.243 |

**Selected model: logistic regression.** Holdout ROC-AUC 0.798, average precision 0.575, Brier score 0.142, accuracy 79.7%, precision 65.6%, recall 33.9%, and F1 0.447 at the predetermined demonstration threshold of 0.50.

The baseline accuracy is already 75.8%; the classifier misses 160 of 242 exits. Good ranking performance does not imply a good decision threshold or trustworthy deployment. No test data was used to choose the model or tune its threshold.

![Holdout model evaluation](outputs/03_model_evaluation.png)

Read the [executive recommendations](EXECUTIVE_BRIEF.md) and [model card](MODEL_CARD.md) before interpreting these outputs.

## Repository contents

- [Executed notebook with code and results](notebooks/workforce_intelligence.ipynb) — beginner-friendly, sequential analysis and charts.
- [Synthetic workforce CSV](data/synthetic_workforce.csv) and [data dictionary](data/data_dictionary.csv) — 5,000 records, 20 columns.
- [Dataset generator](src/generate_data.py) — deterministic seed 42, with simulated missingness.
- [Outputs](outputs/) — five PNG figures, aggregate CSV tables, cross-validation and holdout metrics, model associations, fairness audit and test log.
- [Requirements](requirements.txt) and [smoke test](tests/run_notebook.py).

## Quick start: Google Colab on Mac

1. Download the original `people-analytics-portfolio.zip`. Keep a copy of the ZIP, then extract another copy on your Mac.
2. Open [Google Colab](https://colab.research.google.com/) and sign in with Google. From the open-notebook dialog, choose Upload and select `notebooks/workforce_intelligence.ipynb` from the extracted project.
3. Select Run all in the Runtime menu. At the first cell's upload prompt, choose the **original ZIP** with its original filename. The notebook extracts only the two expected data CSVs into its runtime.
4. Wait for all cells to finish. Scroll through results. No GPU is required; common Python packages are normally preinstalled. If a package is missing, use a new cell at the top: `%pip install numpy pandas matplotlib scikit-learn`, then restart the runtime and run again.
5. In Colab's Files sidebar, outputs are under `people-analytics-portfolio/outputs/`. To save the regenerated charts and CSVs, run:
   ```python
   import shutil
   from google.colab import files
   files.download(shutil.make_archive('workforce-results','zip', ROOT / 'outputs'))
   ```
6. Save a copy of the notebook to Drive or download it if you change any code. Colab runtime files may be temporary.

### Local Python alternative

From Terminal in the extracted project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/generate_data.py
python tests/run_notebook.py
jupyter notebook
```

Open `notebooks/workforce_intelligence.ipynb`. The smoke test runs the Python code cells sequentially and stores notebook outputs; it is not a full browser/Colab integration test.

### Upload to GitHub (no command line)

1. Create a GitHub account at [github.com/signup](https://github.com/signup).
2. Create a repository called `people-analytics-workforce-intelligence` (public if ready to showcase; private until reviewed). Suggested description: *Synthetic global workforce analytics and 12-month attrition prediction across CFD, Forex and iGaming archetypes.*
3. Do not initialize an auto-generated README; this project already has one.
4. Extract the portfolio ZIP. Upload the **contents** of the `people-analytics-portfolio` directory, including its subdirectories, not the outer ZIP itself. The README should be visible at the repository root. Use GitHub's file upload page; drag files and folders into it. If folder drag-and-drop is not supported in your browser, use GitHub Desktop or the terminal option below.
5. Enter the commit message `Initial portfolio: synthetic workforce intelligence case study` and commit. Check rendered README, notebook and both data files.

Terminal alternative after creating a blank repository (replace YOUR-USERNAME):

```bash
git init -b main
git add .
git commit -m "Initial portfolio: synthetic workforce intelligence case study"
git remote add origin https://github.com/YOUR-USERNAME/people-analytics-workforce-intelligence.git
git push -u origin main
```

See the official [GitHub upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) and [Colab guide](https://developers.google.com/earth-engine/guides/python_install-colab).

## Responsible use

- No real employee data or source company materials are included.
- Gender, age band and region are excluded from model inputs; retained only to audit aggregate outcomes and disparities.
- Small subgroup error rates are suppressed. Proxies and biased labels can still cause harm.
- The synthetic train/test data share one generator. There is no evidence of generalization to actual companies, regions or future periods.
- Model outputs are unsuitable for individual hiring, dismissal, promotion, compensation or surveillance decisions.
- Before using this portfolio in an interview, run it yourself, understand the concepts, and disclose AI assistance where applicable. The starter dataset and coding were developed with AI assistance; the project is intended for ongoing learning and modification.

Suggested next step: reproduce the notebook, add a data-quality check of your own, and document your interpretation of the precision/recall tradeoff.
