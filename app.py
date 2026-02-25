# app.py

import streamlit as st
from agent import CalculatorAgent

st.title("🧮 Structured Calculator Tool Agent")

goal = st.text_input("Enter your question")

if st.button("Run Agent"):
    agent = CalculatorAgent()
    result = agent.run(goal)
    st.write(result)