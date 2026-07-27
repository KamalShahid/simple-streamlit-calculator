import streamlit as st


# Configure the browser tab and page
st.set_page_config(
    page_title="Simple Calculator",
    page_icon="🧮",
    layout="centered",
)


# App heading
st.title("🧮 Simple Calculator")
st.write("Enter two numbers and select an operation.")


# Number inputs
number_1 = st.number_input(
    "First number",
    value=0.0,
    step=1.0,
)

number_2 = st.number_input(
    "Second number",
    value=0.0,
    step=1.0,
)


# Operation selection
operation = st.selectbox(
    "Select an operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
    ],
)


# Calculate only when the button is pressed
if st.button("Calculate", type="primary", use_container_width=True):

    if operation == "Addition":
        result = number_1 + number_2

    elif operation == "Subtraction":
        result = number_1 - number_2

    elif operation == "Multiplication":
        result = number_1 * number_2

    elif operation == "Division":
        if number_2 == 0:
            st.error("Division by zero is not allowed.")
            st.stop()

        result = number_1 / number_2

    st.success(f"Result: {result:g}")


st.divider()
st.caption("Created using Python and Streamlit")
