import streamlit as st

from utils.analyzer import *
from utils.charts import *

st.set_page_config(
    page_title="Dashboard",
    layout="wide",
)

st.markdown("""

# 🩺 MediInsight AI

### Smart Medical Data Analysis Platform

---

""")

df = load_data()

search = st.text_input(
    "🔍 Search Patient"
)

if search:

    df = df[
        df["Name"].str.contains(
            search,
            case=False
        )
    ]

gender = st.selectbox(

    "Gender",

    ["All","Male","Female"]

)

if gender!="All":

    df=df[df["Gender"]==gender]

disease=st.selectbox(

    "Disease",

    ["All"]+list(df["Disease"].unique())

)

if disease!="All":

    df=df[df["Disease"]==disease]   

st.download_button(

    "⬇ Download Dataset",

    df.to_csv(index=False),

    "patients.csv",

    "text/csv"
)         

summary = get_summary(df)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Patients", summary["Total Patients"])
c2.metric("Average Age", summary["Average Age"])
c3.metric("Average BMI", summary["Average BMI"])
c4.metric("Diabetes %", summary["Diabetes %"])

c5, c6, c7 = st.columns(3)

c5.metric("Hypertension %", summary["Hypertension %"])
c6.metric("Male", summary["Male"])
c7.metric("Female", summary["Female"])

st.divider()

left, right = st.columns(2)

left.plotly_chart(
    age_histogram(df),
    use_container_width=True,
)

right.plotly_chart(
    gender_pie(df),
    use_container_width=True,
)

left.plotly_chart(
    bmi_histogram(df),
    use_container_width=True,
)

right.plotly_chart(
    disease_bar(df),
    use_container_width=True,
)

st.plotly_chart(
    glucose_scatter(df),
    use_container_width=True,
)

st.subheader("Dataset Preview")

st.dataframe(df.head(20), use_container_width=True)