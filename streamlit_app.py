import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Bubble Laundry", page_icon="🫧", layout="wide")
st.markdown("<style>.block-container{padding:0;} header{visibility:hidden;}</style>", unsafe_allow_html=True)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=1100, scrolling=True)
