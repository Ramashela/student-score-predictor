# 📚 Student Exam Score Predictor

A Machine Learning web application that predicts a student's exam score based on:

- Study Hours
- Attendance Percentage

The application is built with Python, Scikit-learn, and Flask.

---

## Features

- Predicts student exam scores
- Machine Learning model using Linear Regression
- Simple web interface with Flask
- Docker-ready application
- Ready for deployment on Render

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Joblib
- Docker
- Git & GitHub

---

## Project Structure

```
student-score-predictor/
│
├── app.py
├── train_model.py
├── student_scores.csv
├── score_model.pkl
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Train the model

```bash
python train_model.py
```

### 3. Start the Flask application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Example

Input:

- Study Hours: 6
- Attendance: 90%

Output:

```
Predicted Exam Score: 83.24
```

(The prediction will vary depending on the trained model.)

---

## Learning Objectives

This project demonstrates:

- Machine Learning model training
- Saving and loading trained models
- Building a Flask web application
- Creating a Dockerfile
- Version control with Git
- Hosting projects with GitHub
- Deploying ML applications

---

## Author

Tonnie Leseke
