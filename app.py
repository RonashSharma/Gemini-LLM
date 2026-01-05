import streamlit as st
from model import prompt_llm

st.header("Gemini 2.5 LLM")
st.subheader("Generate content using Gemini 2.5")

user_input = st.text_area(
    "Enter your question ?",
    placeholder="Ask me anything"
)

if st.button('ASK LLM'):
    if user_input.strip()=="":
        st.warning("Please enter a PROMPT !!!.")
    else:
        with st.spinner("Generating response..."):
            answer = prompt_llm(user_input)

        st.success("Response generated:")
        st.write(answer)