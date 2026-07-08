from faker import Faker
import pandas as pd
import os
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_dataset(num_patients=1000):

    data = []

    diseases = [
        "Healthy",
        "Diabetes",
        "Hypertension",
        "Heart Disease",
        "Kidney Disease"
    ]

    for i in range(1, num_patients + 1):

        age = random.randint(18, 85)

        gender = random.choice(["Male", "Female"])

        height = random.randint(150, 195)

        weight = random.randint(50, 120)

        bmi = round(weight / ((height / 100) ** 2), 1)

        smoking = random.choice(["Yes", "No"])

        exercise = random.choice(["Low", "Moderate", "High"])

        glucose = random.randint(80, 110)

        if bmi > 30:
            glucose += random.randint(20, 70)

        cholesterol = random.randint(150, 220)

        if smoking == "Yes":
            cholesterol += random.randint(20, 60)

        systolic = random.randint(105, 125)

        if age > 55:
            systolic += random.randint(10, 35)

        diastolic = random.randint(70, 85)

        diabetes = "Yes" if glucose > 140 else "No"

        hypertension = "Yes" if systolic > 140 else "No"

        disease = "Healthy"

        if diabetes == "Yes":
            disease = "Diabetes"

        if hypertension == "Yes":
            disease = "Hypertension"

        if diabetes == "Yes" and hypertension == "Yes":
            disease = random.choice(
                [
                    "Heart Disease",
                    "Kidney Disease"
                ]
            )

        heart_rate = random.randint(60, 100)

        admission = fake.date_between(
            start_date="-365d",
            end_date="today"
        )

        data.append(
            {
                "Patient_ID": i,
                "Name": fake.name(),
                "Gender": gender,
                "Age": age,
                "Height_cm": height,
                "Weight_kg": weight,
                "BMI": bmi,
                "Blood_Pressure": f"{systolic}/{diastolic}",
                "Heart_Rate": heart_rate,
                "Glucose": glucose,
                "Cholesterol": cholesterol,
                "Smoking": smoking,
                "Exercise_Level": exercise,
                "Diabetes": diabetes,
                "Hypertension": hypertension,
                "Disease": disease,
                "Admission_Date": admission,
            }
        )

    return pd.DataFrame(data)


if __name__ == "__main__":

    print("Generating dataset...")

    os.makedirs("data", exist_ok=True)

    df = generate_dataset(1000)

    output_path = os.path.join("data", "patients.csv")

    df.to_csv(output_path, index=False)

    print(f"Dataset Created Successfully: {output_path}")
    print(df.head())