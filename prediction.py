import random
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np

MODEL_FILE = "linear_risk_model.pkl"

# ------------------ LOAD MODEL ------------------

def load_model():
    return joblib.load(MODEL_FILE)


# ------------------ RISK LOGIC ------------------

def calculate_risk(score):
    threshold = 35   # passing marks
    k = 0.2      # curve steepness

    # Logistic function
    pass_prob = 1 / (1 + np.exp(-k * (score - threshold)))
    fail_prob = 1 - pass_prob

    pass_p = round(pass_prob * 100)
    fail_p = round(fail_prob * 100)

    # Risk categorization
    if pass_prob >= 0.75:
        status = "Safe"
        risk = "Low"
    elif pass_prob >= 0.5:
        status = "Borderline"
        risk = "Medium"
    else:
        status = "Fail"
        risk = "High"

    return status, pass_p, fail_p, risk
# ------------------ SGPA LOGIC ------------------

def marks_to_grade_point(marks):
    if marks >= 85:
        return 10
    elif marks >= 75:
        return 9
    elif marks >= 65:
        return 8
    elif marks >= 55:
        return 7
    elif marks >= 45:
        return 6
    elif marks >= 35:
        return 5
    else:
        return 0


def calculate_sgpa(subject_scores, credits):
    total_points = 0
    total_credits = 0
    print(subject_scores)
    print(credits)

    for subject, score in subject_scores.items():
        grade_point = marks_to_grade_point(score)
        credit = credits.get(subject, 3)

        total_points += grade_point * credit
        total_credits += credit

    print(total_points)
    print(total_credits)

    if total_credits == 0:
        return 0

    return round(total_points / total_credits, 2)


# ------------------ PREDICTION ------------------

def predict_risk(model, student_data):
    results = {}
    subject_scores = {}

    feature_names = ["mid_marks", "attendance", "internals", "study_hours"]

    for subject, values in student_data.items():
        mid, att, internal, study = values

        input_df = pd.DataFrame(
            [[mid, att, internal, study]], columns=feature_names
        )

        score = float(model.predict(input_df)[0])
        subject_scores[subject] = score

        status, pass_p, fail_p, risk = calculate_risk(score)

        results[subject] = {
            "predicted_score": round(score, 2),
            "status": status,
            "pass_probability_%": pass_p,
            "fail_probability_%": fail_p,
            "risk_level": risk
        }

    credits = {
        "DE": 3,
        "DSA": 5,
        "Python": 4,
        "AIML": 3,
        "Maths": 4,
        "EVS": 2,
        "Physics": 5
    }

    sgpa = calculate_sgpa(subject_scores, credits)

    return results, sgpa


def predict_from_ui(student_data):
    model = load_model()
    return predict_risk(model, student_data)


def get_frequency(risk):
    if risk == "High":
        return 5
    elif risk == "Medium":
        return 4
    else:
        return 3


def build_weekly_plan(results, hours_per_day):
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    weekly_plan = {day: {} for day in days}

    # Step 1: assign frequency
    subject_days = {}
    for sub, res in results.items():
        freq = get_frequency(res["risk_level"])
        subject_days[sub] = random.sample(days, freq)

    # Step 2: assign hours dynamically
    for sub, assigned_days in subject_days.items():
        risk = results[sub]["risk_level"]

        if risk == "High":
            base_hours = 2
        elif risk == "Medium":
            base_hours = 1.5
        else:
            base_hours = 1

        for day in assigned_days:
            if sub not in weekly_plan[day]:
                weekly_plan[day][sub] = base_hours

    # Step 3: normalize per day (fit into hours_per_day)
    for day in days:
        total = sum(weekly_plan[day].values())

        if total > hours_per_day:
            scale = hours_per_day / total
            for sub in weekly_plan[day]:
                weekly_plan[day][sub] = round(weekly_plan[day][sub] * scale, 1)

    return weekly_plan
