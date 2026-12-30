import streamlit as st

st.title("Marvellous Infosystems")

st.header("Addition Calculator")

no1 = st.number_input("Enter the First Number:",value=0,step=1)
no2 = st.number_input("Enter the Second Number:",value=0,step=1)

if st.button("Addition"):
    result = no1 + no2

    st.success