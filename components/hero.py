import streamlit as st
from utils.helpers import get_base64_of_bin_file

def render_hero():
    logo_img = get_base64_of_bin_file("assets/KKBox logo.png")
    
    logo_html = f'<img src="data:image/png;base64,{logo_img}" style="max-width: 250px; margin-bottom: 20px;" alt="KKBOX Logo"/>' if logo_img else ""
    
    st.markdown(f"""
<div style="text-align: center; padding: 60px 20px 40px; max-width: 900px; margin: auto;">
    {logo_html}
    <h1 style="font-size: 3rem; font-weight: 700; margin-bottom: 20px;">
        Customer Churn Analytics Dashboard
    </h1>
    <p style="font-size: 1.2rem; margin-bottom: 30px; color: var(--text-muted);">
        End-to-End Customer Analytics & Business Intelligence Project
    </p>
    <div style="display: flex; justify-content: center; gap: 15px; flex-wrap: wrap;">
        <a href="https://github.com/Lavinasonp/kkbox_analysis.git" target="_blank" class="cta-button">View on GitHub</a>
    </div>
</div>
""", unsafe_allow_html=True)
