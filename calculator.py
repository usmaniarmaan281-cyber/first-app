import streamlit as st

st.title("Simple Calculator")

a = st.number_input("Enter first number", value=0.0)
b = st.number_input("Enter second number", value=0.0)

op = st.selectbox("Operation", ["+", "-", "×", "÷"])

if st.button("Calculate"):
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "×":
        result = a * b
    elif op == "÷":
        result = "Error: Division by Zero" if b == 0 else a / b

    st.success(f"Result = {result}")
