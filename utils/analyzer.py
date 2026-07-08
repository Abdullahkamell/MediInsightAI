import pandas as pd


def load_data(file_path="data/patients.csv"):
    """Load dataset from CSV."""
    return pd.read_csv(file_path)


def get_summary(df):
    """Return basic statistics for dashboard."""

    total_patients = len(df)
    avg_age = round(df["Age"].mean(), 1)
    avg_bmi = round(df["BMI"].mean(), 1)

    diabetes_rate = round(
        (df["Diabetes"] == "Yes").mean() * 100, 1
    )

    hypertension_rate = round(
        (df["Hypertension"] == "Yes").mean() * 100, 1
    )

    male = (df["Gender"] == "Male").sum()
    female = (df["Gender"] == "Female").sum()

    return {
        "Total Patients": total_patients,
        "Average Age": avg_age,
        "Average BMI": avg_bmi,
        "Diabetes %": diabetes_rate,
        "Hypertension %": hypertension_rate,
        "Male": male,
        "Female": female,
    }


def disease_distribution(df):
    return df["Disease"].value_counts()


def gender_distribution(df):
    return df["Gender"].value_counts()


def correlation_data(df):
    return df[
        [
            "Age",
            "BMI",
            "Glucose",
            "Cholesterol",
            "Heart_Rate",
        ]
    ].corr()