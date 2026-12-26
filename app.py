import streamlit as st

from basic_algebra_geometry import (
    area_of_ellipse,
    area_of_rectangle,
    area_of_triangle,
    arithmetic_mean,
    compound_interest_one_period,
    hypotenuse_length,
    linear_equation_solver,
    percentage_increase,
    perimeter_of_rectangle,
    slope_of_line,
)


st.set_page_config(page_title="Algebra & Geometry Calculator", page_icon="📐")
st.title("Basic Algebra & Geometry Calculator")
st.write("Choose a formula, enter its values, and calculate the result.")

formulas = {
    "Solve a linear equation (ax + b = 0)": {
        "description": "Find x in ax + b = 0.",
        "inputs": [("a", "Coefficient a"), ("b", "Constant b")],
        "function": linear_equation_solver,
        "result": "x",
    },
    "Slope of a line": {
        "description": "Calculate slope from the rise and run.",
        "inputs": [("y_diff", "Rise (change in y)"), ("x_diff", "Run (change in x)")],
        "function": slope_of_line,
        "result": "Slope",
    },
    "Percentage increase": {
        "description": "Calculate the percentage change from an original value.",
        "inputs": [("original", "Original value"), ("new", "New value")],
        "function": percentage_increase,
        "result": "Percentage increase",
    },
    "Compound interest (one year)": {
        "description": "Calculate the amount after one year of annual compounding.",
        "inputs": [("principal", "Principal"), ("rate", "Annual interest rate (%)")],
        "function": compound_interest_one_period,
        "result": "Amount after one year",
    },
    "Arithmetic mean of two numbers": {
        "description": "Find the average of two numbers.",
        "inputs": [("a", "First number"), ("b", "Second number")],
        "function": arithmetic_mean,
        "result": "Mean",
    },
    "Area of a rectangle": {
        "description": "Calculate length × width.",
        "inputs": [("length", "Length"), ("width", "Width")],
        "function": area_of_rectangle,
        "result": "Area",
        "nonnegative": True,
    },
    "Area of a triangle": {
        "description": "Calculate ½ × base × height.",
        "inputs": [("base", "Base"), ("height", "Height")],
        "function": area_of_triangle,
        "result": "Area",
        "nonnegative": True,
    },
    "Hypotenuse of a right triangle": {
        "description": "Find the hypotenuse from the two perpendicular sides.",
        "inputs": [("a", "First side"), ("b", "Second side")],
        "function": hypotenuse_length,
        "result": "Hypotenuse",
        "nonnegative": True,
    },
    "Perimeter of a rectangle": {
        "description": "Calculate 2 × (length + width).",
        "inputs": [("length", "Length"), ("width", "Width")],
        "function": perimeter_of_rectangle,
        "result": "Perimeter",
        "nonnegative": True,
    },
    "Area of an ellipse": {
        "description": "Calculate π × semi-major axis × semi-minor axis.",
        "inputs": [("semi_major", "Semi-major axis"), ("semi_minor", "Semi-minor axis")],
        "function": area_of_ellipse,
        "result": "Area",
        "nonnegative": True,
    },
}

selected_formula = st.selectbox("Select a formula", list(formulas))
formula = formulas[selected_formula]
st.write(formula["description"])

with st.form("formula_inputs"):
    values = {}
    for key, label in formula["inputs"]:
        values[key] = st.number_input(
            label,
            value=0.0,
            min_value=0.0 if formula.get("nonnegative") else None,
            key=f"{selected_formula}_{key}",
        )
    submitted = st.form_submit_button("Calculate")

if submitted:
    try:
        if selected_formula == "Compound interest (one year)":
            values["rate"] /= 100
        result = formula["function"](**values)
    except ValueError as error:
        st.error(str(error))
    else:
        if formula["result"] == "Percentage increase":
            st.metric(formula["result"], f"{result:.12g}%")
        else:
            st.metric(formula["result"], f"{result:.12g}")
