# calculator_app.py (NEW RELIABLE VERSION)

import streamlit as st

st.set_page_config(page_title="Python Web Calculator", layout="centered")

# --- Initialize Session State ---
# This makes sure the calculator's memory is not lost
if 'expression' not in st.session_state:
    st.session_state.expression = ""

# --- Display Area ---
# This text box shows the current calculation. It is disabled so you can't type in it.
st.text_input("Calculation", value=st.session_state.expression, disabled=True)

# --- Button Layout ---
col1, col2, col3, col4 = st.columns(4)

# This new logic checks IF a button is clicked, then updates the expression.
# This is a more direct way to handle clicks.

with col1:
    if st.button("AC", use_container_width=True, type="primary"):
        st.session_state.expression = ""
        st.rerun() # Rerun the app to show the change immediately

with col2:
    if st.button("DEL", use_container_width=True):
        st.session_state.expression = st.session_state.expression[:-1]
        st.rerun()

with col3:
    if st.button("%", use_container_width=True):
        st.session_state.expression += "%"
        st.rerun()

with col4:
    if st.button("/", use_container_width=True):
        st.session_state.expression += "/"
        st.rerun()

# --- Number and Operator Buttons ---
buttons = ["7", "8", "9", "*",
           "4", "5", "6", "-",
           "1", "2", "3", "+",
           "0", "."]

# Create a grid for the buttons
for i in range(0, len(buttons), 4):
    row = st.columns(4)
    for j in range(4):
        if i + j < len(buttons):
            # Place each button in a column
            if row[j].button(buttons[i+j], use_container_width=True):
                st.session_state.expression += buttons[i+j]
                st.rerun()

# --- Equals Button ---
if st.button("=", use_container_width=True, type="primary"):
    try:
        # Evaluate the math expression
        result = eval(st.session_state.expression)
        st.session_state.expression = str(result)
    except Exception:
        st.session_state.expression = "Error"
    st.rerun()