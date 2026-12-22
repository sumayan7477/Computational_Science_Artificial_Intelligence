# Day 2 — Machine Learning Revision Notes

## 1. Machine Learning
Machine Learning (ML) enables computers to learn patterns from data and make predictions without explicitly programming every rule.

## 2. Supervised Learning

| Regression | Classification |
|---|---|
| Predicts numerical values | Predicts categories |
| Exam score prediction | Pass/Fail prediction |
| House price prediction | Spam detection |
| LinearRegression | LogisticRegression |

## 3. ML Workflow
1. Collect data.
2. Separate features (X) and target (y).
3. Split training and testing data.
4. Select an algorithm.
5. Train using `fit()`.
6. Predict using `predict()`.
7. Evaluate performance.

## 4. Train/Test Split

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

- X_train: Training inputs
- X_test: Testing inputs
- y_train: Training answers
- y_test: Testing answers
- test_size=0.2: 80% training, 20% testing
- random_state=42: Reproducible split

## 5. Regression

**Goal:** Predict numerical values.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
```

Evaluation:
- MAE: Average absolute prediction error.
- R²: How much target variation the model explains.

## 6. Classification

**Goal:** Predict categories.

```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)
```

- 0 = Fail
- 1 = Pass

Evaluation:
- Accuracy: Percentage of correct predictions.
- Precision: Correct positive predictions among predicted positives.
- Recall: Correct positive predictions among actual positives.
- Confusion Matrix: Displays correct and incorrect predictions.

## 7. Important Rules
- Train using training data only.
- Test using unseen data.
- Never evaluate generalization using training data.
- Use `stratify=y` when appropriate for classification.
- Avoid data leakage.

## 8. Essential Scikit-learn Functions

| Function | Purpose |
|---|---|
| `train_test_split()` | Split dataset |
| `LinearRegression()` | Regression |
| `LogisticRegression()` | Classification |
| `fit()` | Train model |
| `predict()` | Make predictions |
| `predict_proba()` | Calculate class probabilities |
| `mean_absolute_error()` | Calculate MAE |
| `r2_score()` | Calculate R² |
| `accuracy_score()` | Calculate accuracy |
| `precision_score()` | Calculate precision |
| `recall_score()` | Calculate recall |
| `confusion_matrix()` | Classification evaluation |

## 9. Practical Projects
- `regression_model.py`: Student exam score prediction.
- `classification_model.py`: Student pass/fail prediction.

**Remember:** Regression predicts numbers; Classification predicts categories.