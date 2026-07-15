from flask import Flask, request
import joblib

# Create the Flask application
app = Flask(__name__)

# Load the trained model
model = joblib.load("score_model.pkl")

# Home page
@app.route("/")
def home():
    return """
    <h1>📚 Student Exam Score Predictor</h1>

    <form action="/predict" method="post">

        <label>Study Hours:</label><br>
        <input type="number" name="study_hours" step="0.1" required><br><br>

        <label>Attendance (%):</label><br>
        <input type="number" name="attendance" step="0.1" required><br><br>

        <input type="submit" value="Predict Score">

    </form>
    """

# Prediction page
@app.route("/predict", methods=["POST"])
def predict():

    study_hours = float(request.form["study_hours"])
    attendance = float(request.form["attendance"])

    prediction = model.predict([[study_hours, attendance]])

    return f"""
    <h2>Predicted Exam Score: {prediction[0]:.2f}</h2>

    <a href="/">Try Again</a>
    """

# Run the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
