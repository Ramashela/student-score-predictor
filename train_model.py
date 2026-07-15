import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load the dataset
data = pd.read_csv("student_scores.csv")

# Inputs (features)
X = data[["study_hours", "attendance"]]

# Output (target)
y = data["score"]

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "score_model.pkl")

print("Model trained and saved successfully!")
