import streamlit as st
from agent import get_info

st.set_page_config(page_title="AI Info App")

st.title("AI Information App 🤖")

topic = st.text_input("Enter Topic:", "Artificial Intelligence")

if st.button("Get Information"):
    with st.spinner("Thinking..."):

        result = get_info(topic)

        st.success("Done!")

        st.write(result)
