
import streamlit as st

st.set_page_config(
    page_title="PlaneAR",
    page_icon="📐",
    layout="wide"
)

st.title("PlaneAR")
st.subheader("Computer Vision meets Linear Algebra")

st.write(
    "Интерактивная лаборатория перспективных "
    "преобразований изображений."
)

st.info(
    "Здесь мы будем экспериментировать "
    "с векторами, матрицами и компьютерным зрением."
)

st.success("Окружение PlaneAR успешно запущено!")
