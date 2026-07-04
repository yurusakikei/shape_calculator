import streamlit as st

# Fungsi menghitung luas
def square(number1):
    return number1 ** 2

def rectangle(number1, number2):
    return number1 * number2

def triangle(number1, number2):
    return (number1 * number2) / 2

def circle(number1):
    return 3.14 * (number1 ** 2)

def kite(number1, number2):
    return (number1 * number2) / 2

def trapezium(number1, number2, number3):
    return ((number1 + number2) * number3) / 2


# Judul aplikasi
st.title("Shape Area Calculator")

# Pilihan bangun datar
shape = st.selectbox(
    "Choose a shape:",
    (
        "Square",
        "Rectangle",
        "Triangle",
        "Circle",
        "Kite",
        "Trapezium"
    )
)

# Input dan perhitungan
if shape == "Square":
    side = st.number_input("Please enter square side:", min_value=0.0)
    if st.button("Calculate"):
        st.success(f"Area of Square = {square(side)}")

elif shape == "Rectangle":
    width = st.number_input("Please enter rectangle width:", min_value=0.0)
    length = st.number_input("Please enter rectangle length:", min_value=0.0)

    if st.button("Calculate"):
        st.success(f"Area of Rectangle = {rectangle(width, length)}")

elif shape == "Triangle":
    base = st.number_input("Please enter triangle base:", min_value=0.0)
    height = st.number_input("Please enter triangle height:", min_value=0.0)

    if st.button("Calculate"):
        st.success(f"Area of Triangle = {triangle(base, height)}")

elif shape == "Circle":
    radius = st.number_input("Please enter circle radius:", min_value=0.0)

    if st.button("Calculate"):
        st.success(f"Area of Circle = {circle(radius)}")

elif shape == "Kite":
    diagonal1 = st.number_input("Please enter the first diagonal:", min_value=0.0)
    diagonal2 = st.number_input("Please enter the second diagonal:", min_value=0.0)

    if st.button("Calculate"):
        st.success(f"Area of Kite = {kite(diagonal1, diagonal2)}")

elif shape == "Trapezium":
    side1 = st.number_input("Please enter one of the trapezium sides:", min_value=0.0)
    side2 = st.number_input("Please enter the other trapezium side:", min_value=0.0)
    height = st.number_input("Please enter trapezium height:", min_value=0.0)

    if st.button("Calculate"):
        st.success(f"Area of Trapezium = {trapezium(side1, side2, height)}")
