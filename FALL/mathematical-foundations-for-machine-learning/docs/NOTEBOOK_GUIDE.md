# Notebook reading guide

The notebook is designed to be read sequentially, but each major part has a
clear focus.

## Recommended route

1. **Part A — Linear regression and decompositions**  
   Begin here for least squares, gradient descent, QR, SVD, conditioning, and
   numerical sensitivity.

2. **Part B — Logistic regression**  
   Follow the path from probability and Bernoulli likelihood to binary
   cross-entropy, gradients, regularization, thresholding, and evaluation.

3. **Part C — PCA**  
   Study covariance, eigendecomposition, explained variance, projection,
   reconstruction, and the equivalence with SVD-based PCA.

4. **Part D — K-means**  
   Explore the objective, alternating minimization, initialization, empty
   clusters, scaling, local minima, outliers, and clustering after PCA.

5. **Part E — Integrated pipeline**  
   See the earlier ideas combined into a leakage-controlled classification
   workflow.

## For a quick review

Read the introduction and the summary at the end of each part, then inspect the
Part E pipeline. Return to the derivations and experiments relevant to your
interests.

## Re-running the work

Install the dependencies from the repository root, open the notebook, restart
the kernel, and run all cells. The notebook relies on state established by
earlier cells, so running isolated later cells first may fail.

## Known publishing checklist

Before making the repository public:

- Replace every bracketed identity or URL placeholder in `README.md`.
- Replace `USERNAME/REPOSITORY` in `CITATION.cff`.
- Confirm that the lecturer and teaching-assistant names are spelled correctly.
- Run every notebook cell from a fresh kernel.
- Review the explicit AI-assistance disclosure.
- Confirm that no credentials, student identifiers, or private feedback appear.
