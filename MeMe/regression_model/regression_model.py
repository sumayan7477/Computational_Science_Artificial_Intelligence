import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,  r2_score

data = {
    "study_hours": [1, 2, 3, 4, 5,
                    6, 7, 8, 9, 10],

    "exam_score": [35, 40, 50, 55, 60,
                   65, 75, 80, 85, 95]
}

df = pd.DataFrame(data)

print(df)

X = df[["study_hours"]]

y = df["exam_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(predictions)

print("Actual:", y_test.values)

print("Predicted:", predictions)

print("MAE:", mean_absolute_error(y_test, predictions))

print("R2:", r2_score(y_test, predictions))

plt.scatter(X, y, label="Actual data")

plt.plot(
    X,
    model.predict(X),
    color="red",
    label="Prediction line"
)

plt.xlabel("Study Hours")
plt.ylabel("Exam Score")

plt.title("Student Score Prediction")

plt.legend()
plt.show()


new_student = pd.DataFrame({
    "study_hours": [7.5]
})

predicted_score = model.predict(new_student)

print("Predicted exam score:", predicted_score[0])