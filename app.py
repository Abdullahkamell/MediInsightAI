import streamlit as st

from utils.theme import load_css

load_css()

st.set_page_config(
    page_title="MediInsight AI",
    page_icon="🩺",
    layout="wide",
)

with st.sidebar:

    st.image(
        "assets/logo.png",
        width=120
    )

    st.markdown("# MediInsight AI")

    st.info("Medical Data Analysis")

st.title("🩺 MediInsight AI")
st.markdown("### Smart Medical Data Analysis Platform")

st.success("Select a page from the sidebar.")