import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

MODEL_FILE = "linear_risk_model.pkl"

# ------------------ TRAIN MODEL ------------------


def train_model(data_path):
    raw_data = pd.read_csv(data_path)

    processed_data = []
    subjects_list = ["DE", "DSA", "Physics", "Python", "EVS", "AIML", "Maths"]

    for _, row in raw_data.iterrows():
        student_id = row["Student_ID"]
        study_hours = row["Study_Hours_Per_Day"]

        for subject in subjects_list:
            mid_col = f"{subject}_MidSem"
            internal_col = f"{subject}_Internal"
            att_col = f"{subject}_Attendance"
            final_col = f"{subject}_EndSem"

            mid_marks = row[mid_col]
            internal_marks = row[internal_col]
            attendance = row[att_col]
            final_score = row[final_col]

            processed_data.append({
                "Student_ID": student_id,
                "Subject_Name": subject,
                "mid_marks": mid_marks,
                "attendance": attendance,
                "internals": internal_marks,
                "study_hours": study_hours,
                "end_marks": final_score
            })

    df_processed = pd.DataFrame(processed_data)

    # Features
    X = df_processed[["mid_marks", "attendance", "internals", "study_hours"]]

    # Target
    y = df_processed["end_marks"]

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Model
    model = LinearRegression()
    model.fit(X_train, y_train)

    joblib.dump(model, MODEL_FILE)
    print("✅ Model trained & saved")

    return model

if __name__ == "__main__":
    train_model(
        "./student_performance.csv")
