import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
    classification_report
)

data = {
    "study_hours": [
        1, 2, 1, 3, 2,
        4, 3, 5, 4, 6,
        5, 7, 6, 8, 7,
        9, 8, 10, 9, 10
    ],

    "attendance": [
        30, 40, 25, 50, 45,
        55, 60, 65, 70, 75,
        80, 65, 85, 90, 75,
        95, 80, 100, 90, 100
    ],

    "passed": [
        0, 0, 0, 0, 0,
        0, 0, 1, 0, 1,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)

print(df)

X = df[["study_hours", "attendance"]]

y = df["passed"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)
model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual:", y_test.values)

print("Predicted:", predictions)

new_student = pd.DataFrame({
    "study_hours": [7],
    "attendance": [85]
})

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("Predicted result: Pass")
else:
    print("Predicted result: Fail")
    
probability = model.predict_proba(new_student)

print("Fail probability:", probability[0][0])

print("Pass probability:", probability[0][1])


accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

matrix = confusion_matrix(y_test, predictions)

print(matrix)

print("Accuracy:", accuracy_score(y_test, predictions))

print("Precision:", precision_score(y_test, predictions))

print("Recall:", recall_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))