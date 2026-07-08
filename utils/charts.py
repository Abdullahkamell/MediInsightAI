import plotly.express as px


def age_histogram(df):
    fig = px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Age Distribution",
    )

    return fig


def bmi_histogram(df):
    fig = px.histogram(
        df,
        x="BMI",
        nbins=20,
        title="BMI Distribution",
    )

    return fig


def gender_pie(df):
    fig = px.pie(
        df,
        names="Gender",
        title="Gender Distribution",
    )

    return fig


def disease_bar(df):
    fig = px.bar(
        df["Disease"].value_counts(),
        title="Disease Distribution",
    )

    return fig


def glucose_scatter(df):
    fig = px.scatter(
        df,
        x="Age",
        y="Glucose",
        color="Disease",
        title="Age vs Glucose",
    )

    return fig