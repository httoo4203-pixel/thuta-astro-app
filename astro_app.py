import streamlit as st

st.set_page_config(page_title="Thuta's Space App", page_icon="🚀")

st.title("🚀 Astro-Calc Pro")
st.write("Future NASA Scientist: **Thuta**")

weight = st.number_input("Earth ပေါ်က မင်းအလေးချိန် (kg):", value=50.0)

col1, col2 = st.columns(2)
with col1:
    st.metric("Moon 🌙", f"{weight * 0.165:.2f} kg")
with col2:
    st.metric("Mars 🔴", f"{weight * 0.38:.2f} kg")

st.info("💡 Physics Note: Mass is constant, but Weight changes with Gravity!")


