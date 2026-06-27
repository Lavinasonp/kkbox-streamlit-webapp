import base64
import streamlit as st
import os

def get_base64_of_bin_file(bin_file):
    if not os.path.exists(bin_file):
        return ""
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def load_css(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def inject_html(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        st.markdown(f.read(), unsafe_allow_html=True)
