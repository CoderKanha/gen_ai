# Mushroom Classification: SVM, Decision Trees & Ensemble Methods

A Jupyter notebook (`unsupervised_learning.ipynb`) that classifies mushrooms as **edible** or **poisonous** using several scikit-learn models. It also demonstrates core ML practices: train/validation/test splitting, hyperparameter tuning, cross-validation, and bagging vs. boosting.

> **Note:** Despite the filename, every technique in this notebook is **supervised** learning (classification with labeled data). No clustering or other unsupervised methods are used.

## Dataset

- **Source:** [UCI Mushroom Classification (Kaggle)](https://www.kaggle.com/datasets/uciml/mushroom-classification)
- **File required:** `mushrooms.csv` (place it in the same directory as the notebook)
- **Target:** `class` (`e` = edible, `p` = poisonous)
- **Features:** 22 categorical attributes describing the mushroom, such as cap shape/surface/color, bruises, odor, gill attributes, stalk attributes, veil, ring, spore-print color, population, and habitat.
- **Test set size:** 1,625 samples (842 edible, 783 poisonous) with an 80/20 split.

## Notebook Contents

| Task | Topic | What it does |
|------|-------|--------------|
| Setup | Data loading & preprocessing | Loads the CSV, separates features/target, and makes a stratified 80/20 train-test split (`random_state=42`). |
| 1 | Support Vector Machine | One-hot encodes features, label-encodes the target, and compares `linear` vs. `rbf` kernels. |
| 2 | Decision Tree | Builds an encoder + `DecisionTreeClassifier` pipeline, visualizes a depth-3 tree, and compares `max_depth` of 1, 3, 5, and `None`. |
| 3 | Train / Validation / Test split | Uses a 60/20/20 split, tunes Random Forest `max_depth` on the validation set, retrains on train+validation, and evaluates on the test set. |
| 4 | Cross-validation | Runs 5-fold `KFold` CV on the Random Forest and compares it with the single train-test result. |
| 5 | Bagging vs. Boosting | Explains both concepts and compares `BaggingClassifier` with `AdaBoostClassifier`. |
| 6 | Random Forest | Trains a Random Forest and compares it against the other models. |

## Results Summary

| Model / Experiment | Accuracy |
|--------------------|----------|
| SVM (linear kernel) | 100% |
| SVM (RBF kernel) | 100% |
| Decision Tree (full depth) | 100% train / 100% test |
| Decision Tree (`max_depth=1`) | ~88.6% test |
| Decision Tree (`max_depth=3`) | ~98.2% test |
| Decision Tree (`max_depth=5`) | ~99.9% test |
| Random Forest, best `max_depth=10` (validation) | 100% |
| Random Forest, final test set | 100% |
| 5-fold cross-validation | 100% mean, 0% std |
| Bagging Classifier | 100% |
| AdaBoost Classifier | 99.88% |
| Random Forest (Task 6) | 100% |

The dataset is almost perfectly separable by its categorical features, so most models reach (or come very close to) 100% accuracy. These scores reflect the dataset's simplicity and shouldn't be expected on messier real-world data.

## Key Concepts Covered

- **One-hot encoding** of categorical features (`OneHotEncoder`) and **label encoding** of the target (`LabelEncoder`)
- **Stratified splitting** to preserve class balance
- **Pipelines** (`Pipeline`, `ColumnTransformer`) to bundle preprocessing and modeling
- **Overfitting vs. underfitting** via tree depth
- **Hyperparameter tuning** with a held-out validation set
- **K-fold cross-validation** for more reliable performance estimates
- **Bagging** (parallel models, reduces variance) vs. **Boosting** (sequential models, reduces bias)

## Requirements

- Python 3.8+
- `pandas`
- `numpy`
- `matplotlib`
- `scikit-learn` (1.2 or newer, since `OneHotEncoder(sparse_output=...)` is used)
- `jupyter` / `notebook` / `jupyterlab`

Install everything with:

```bash
pip install pandas numpy matplotlib scikit-learn jupyter
```

## How to Run

1. Download `mushrooms.csv` from the [Kaggle dataset page](https://www.kaggle.com/datasets/uciml/mushroom-classification).
2. Place it in the same folder as `unsupervised_learning.ipynb`.
3. Launch Jupyter:
   ```bash
   jupyter notebook unsupervised_learning.ipynb
   ```
4. Run the cells in order from top to bottom (later tasks reuse variables from earlier ones).

## Known Issues

- **Task 6 comparison:** The line labeled "Decision Tree Classifier Accuracy" calls `model.predict(...)`, but `model` was reassigned to the Random Forest pipeline in Task 3. It therefore reports Random Forest accuracy, not a Decision Tree's. Use a dedicated Decision Tree pipeline for a true comparison.
- **Variable reuse:** `X_train`/`Y_train` (Tasks 1-2) and `x_train`/`y_train` (Tasks 3-6) are different splits that differ only by letter case. Mind the casing if you reorder cells.
- **Task 2 pipeline:** `X_train` was already one-hot encoded in Task 1 before being passed through another `OneHotEncoder` inside the Decision Tree pipeline. It works, but it is redundant.