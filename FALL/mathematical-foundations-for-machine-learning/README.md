# Mathematical Foundations for Machine Learning

From mathematical derivations to from-scratch implementations in Python.

This project documents my learning from the **Mathematical Foundations for
Machine Learning** course. It connects linear algebra, multivariable calculus,
probability, statistics, and numerical optimization to practical machine
learning algorithms.

The centerpiece is a single, fully worked Jupyter notebook containing the
derivations, implementations, experiments, visualizations, and interpretations:

**[Open the project notebook](notebooks/mathematical_foundations_for_machine_learning.ipynb)**

> After publishing this folder on GitHub, add your repository URL and optional
> Colab or Binder badge here.

## Project overview

Rather than treating machine learning algorithms as black boxes, this project
examines their objectives, assumptions, numerical behavior, and failure modes.
Core algorithms are implemented with NumPy and compared with trusted library
implementations where appropriate.

![Integrated machine-learning pipeline](figures/pipeline/pipeline_architecture.png)

## What I learned

- How least-squares regression follows from a convex quadratic objective.
- Why normal equations, gradient descent, and QR can return the same solution
  while behaving differently under ill-conditioning.
- How singular values reveal rank, sensitivity, and numerical stability.
- How logistic regression follows from Bernoulli maximum likelihood and why
  binary cross-entropy is its natural loss.
- How feature scaling, learning rates, and L2 regularization affect optimization.
- How prediction thresholds control the precision-recall trade-off.
- How PCA follows from covariance eigendecomposition and from the SVD.
- Why K-means is sensitive to initialization, scale, outliers, and local minima.
- How to prevent data leakage in an end-to-end machine-learning pipeline.

## Notebook map

| Part | Topic | Main dataset |
|---|---|---|
| A | Linear regression, matrix decompositions, conditioning | Diabetes |
| B | Probability, logistic regression, vector calculus | Breast cancer |
| C | Covariance, eigendecomposition, PCA, SVD | Iris |
| D | K-means clustering, evaluation, scaling, PCA | Iris |
| E | Integrated PCA, K-means features, and logistic regression pipeline | Breast cancer |

## Selected findings

- On the moderately conditioned diabetes design, normal equations, batch
  gradient descent, and QR produced effectively the same regression solution.
- Forming \(X^T X\) squares the 2-norm condition number, explaining why QR or
  SVD is preferable for sensitive least-squares problems.
- The custom logistic-regression gradient agreed with a finite-difference check
  to approximately \(10^{-10}\).
- Two principal components retained about 95.7% of the Iris training variance.
- K-means results changed with feature scaling, and repeated starts were needed
  because the objective is non-convex.
- Every fitted transformation in the integrated pipeline was learned from the
  training data only.

## Repository structure

```text
mathematical-foundations-for-machine-learning/
|-- README.md
|-- LICENSE
|-- CITATION.cff
|-- requirements.txt
|-- environment.yml
|-- CONTRIBUTING.md
|-- notebooks/
|   `-- mathematical_foundations_for_machine_learning.ipynb
|-- figures/
|   |-- linear-regression/
|   |-- logistic-regression/
|   `-- pipeline/
|-- docs/
|   |-- LINKEDIN_POST.md
|   `-- NOTEBOOK_GUIDE.md
`-- .github/
    |-- ISSUE_TEMPLATE/
    `-- pull_request_template.md
```

The datasets are bundled with scikit-learn and are downloaded or loaded by its
dataset utilities, so no separate data directory is required.

## Running the notebook

### Option 1: `venv` and `pip`

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

On macOS or Linux:

```bash
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

Open `notebooks/mathematical_foundations_for_machine_learning.ipynb`, restart
the kernel, and run all cells from top to bottom.

### Option 2: Conda

```bash
conda env create -f environment.yml
conda activate mf4ml
jupyter lab
```

## Reproducibility notes

- Train/test splits and randomized experiments use explicit random seeds.
- Preprocessing is fitted only on training data where held-out evaluation is
  used.
- The notebook includes saved outputs for convenient review on GitHub.
- Re-run the notebook from a fresh kernel before publishing substantive changes.
- Small numerical differences can occur across Python, BLAS, and package versions.

## Use of external libraries

NumPy is used for the principal from-scratch implementations. scikit-learn is
used to load datasets, split data, calculate selected evaluation metrics, and
provide reference implementations for verification. Matplotlib and pandas are
used for presentation and analysis.

## AI-assistance disclosure

AI tools assisted with selected code organization, experiment scaffolding, and
editorial review. The mathematical arguments, implementation choices, outputs,
and interpretations were reviewed and tested by the author. Cells explicitly
marked `AI - ASSISTED` identify material for which this support was especially
direct.

## Acknowledgments

I sincerely thank **[Lecturer's full name]** for their instruction, guidance,
and commitment throughout the Mathematical Foundations for Machine Learning
course.

I am also deeply grateful to the teaching assistants—**[TA 1]**, **[TA 2]**,
and **[add any remaining names]**—whose explanations, feedback, and continued
support were pivotal to my learning and to the completion of this project.

> Replace the bracketed placeholders before publishing.

## Author

**Wilfred Wtagha**

- GitHub: [add GitHub profile]
- LinkedIn: [add LinkedIn profile]

## Citation

If this project supports your work, please use the metadata in
[`CITATION.cff`](CITATION.cff).

## License

This project is released under the [MIT License](LICENSE). Course materials or
third-party datasets and libraries remain subject to their original terms.
