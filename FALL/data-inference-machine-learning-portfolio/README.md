# Data Inference and Machine Learning Portfolio

This repository presents eight progressively more advanced projects from my Data Inference and Machine Learning course. Together they show how I move from a question to a defensible empirical design, acquire and structure data, select and evaluate models, diagnose weaknesses, and communicate a conclusion.

The notebooks preserve the submitted analysis and add a consistent portfolio layer to every project: **problem and objective, task-to-skill map, approach, reproducibility notes, implementation evidence, lessons learned, and communication takeaway**.

## Project map

| # | Notebook | Main problem | Skills demonstrated |
|---:|---|---|---|
| 1 | [Computational foundations](notebooks/01_computational_foundations.ipynb) | Translate mathematical and empirical questions into reusable calculations | Functions, recursion, simulation, sensitivity analysis, time-series reasoning |
| 2 | [Data acquisition and EDA](notebooks/02_data_acquisition_and_eda.ipynb) | Combine heterogeneous public data without losing comparability | APIs, metadata, joins, missing data, normalization, visualization |
| 3 | [Statistical inference](notebooks/03_statistical_inference.ipynb) | Move from descriptive differences to uncertainty-aware conclusions | Hypothesis tests, diagnostics, correlation, transformations, returns |
| 4 | [Regression and forecasting](notebooks/04_regression_and_forecasting.ipynb) | Decide whether explanatory and forecasting models add value | Regression, VIF, BIC, cross-validation, panel methods, ARIMA, baselines |
| 5 | [Supervised learning](notebooks/05_supervised_learning.ipynb) | Predict prices and classify storm damage | Feature engineering, leakage control, linear/logistic models, evaluation metrics |
| 6 | [Nonlinear models](notebooks/06_nonlinear_models.ipynb) | Compare tree, KNN, and regularized models | Pruning, scaling, distance metrics, Lasso, nested validation |
| 7 | [Advanced machine learning](notebooks/07_advanced_machine_learning.ipynb) | Find latent structure and compare ensembles and forecasts | PCA, clustering, random forests, ARIMA, LSTM |
| 8 | [Titanic classification](notebooks/08_titanic_classification.ipynb) | Build a reproducible Kaggle classification pipeline | Data contracts, passenger features, boosted trees, seed averaging, export validation |

## Course outcomes demonstrated

Across the eight notebooks, I demonstrate the ability to:

- design an empirical project in response to a specific objective;
- identify, acquire, and organize relevant data;
- visualize data and present its defining characteristics;
- compare the advantages, disadvantages, and assumptions of different models;
- construct and select features;
- apply machine-learning techniques for estimation and evaluation;
- select models using statistical evidence and out-of-sample tests;
- produce diagnostics that expose model behavior and weaknesses; and
- communicate model output and conclusions to technical and non-technical end-users.

## General lessons from the course

1. **Begin with the decision, not the algorithm.** A clear objective determines the data, target, validation design, and metric.
2. **Data work is part of inference.** Coverage, joins, units, metadata, missingness, and time alignment can change the population and therefore the conclusion.
3. **A model must earn its complexity.** Sophisticated methods should beat a transparent baseline on genuinely unseen data.
4. **Validation must match deployment.** Random folds suit some independent observations; time-dependent problems need chronological or rolling evaluation; feature selection belongs inside resampling.
5. **Diagnostics are evidence, not decoration.** Residuals, VIF, coefficient paths, ROC curves, stationarity tests, feature importance, and horizon errors explain why a score should or should not be trusted.
6. **Statistical significance is not practical significance.** Effect size, uncertainty, domain context, and the cost of errors determine usefulness.
7. **Communication completes the analysis.** A strong result states what was learned, what remains uncertain, and which decision the evidence supports.

## Repository structure

```text
.
├── notebooks/      # Eight numbered portfolio notebooks
├── data/           # Project-specific local inputs and cached public data
├── outputs/        # Generated figures, tables, and submissions
├── LINKEDIN_POST.md
├── requirements.txt
└── README.md
```

## Run locally

Use Python 3.11 where possible.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
python -m pip install -r requirements.txt
jupyter lab
```

Open the notebooks through the `notebooks/` directory. Their relative paths assume the notebook kernel starts with that directory as its working directory, which is JupyterLab's normal behavior when a notebook is opened there.

Some cells retrieve current data from World Bank or Yahoo Finance APIs and require internet access. Local source files and saved notebook outputs are included for the analyses that depend on submitted datasets. The deep-learning section uses PyTorch and can take longer than the other notebooks on a CPU.

## Data and responsible reuse

The repository contains course datasets and cached public-source extracts so the analytical workflow can be reviewed. Before redistributing or using any dataset beyond this educational portfolio, verify the terms of its original provider. The notebooks distinguish prediction from causation and document important assumptions, leakage risks, and validation limitations.

