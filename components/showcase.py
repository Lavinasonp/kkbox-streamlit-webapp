import streamlit as st
from utils.helpers import get_base64_of_bin_file

def render_showcase():
    st.markdown("""
<div id="dashboards" style="padding: 40px 0; max-width: 1100px; margin: auto;">
    <h2 style="font-size: 2.5rem; text-align: center; margin-bottom: 50px;">Dashboard Showcase</h2>
</div>
""", unsafe_allow_html=True)
    
    img1 = get_base64_of_bin_file("assets/01_KKBox_overview.png")
    if img1:
        st.markdown(f"""
<div class="glass-card" style="margin-bottom: 60px;">
    <h3 style="color: var(--primary-color) !important; margin-bottom: 20px; font-size: 1.8rem;">Executive Overview</h3>
    <img src="data:image/png;base64,{img1}" class="dashboard-img" alt="Executive Overview"/>
</div>
""", unsafe_allow_html=True)

    img2 = get_base64_of_bin_file("assets/02_KKbox_customer_insights.png")
    if img2:
        st.markdown(f"""
<div class="glass-card" style="margin-bottom: 60px;">
    <h3 style="color: var(--primary-color) !important; margin-bottom: 20px; font-size: 1.8rem;">Customer Insights</h3>
    <img src="data:image/png;base64,{img2}" class="dashboard-img" alt="Customer Insights"/>
</div>
""", unsafe_allow_html=True)

    img3 = get_base64_of_bin_file("assets/03_KKBox_churn_analysis.png")
    if img3:
        st.markdown(f"""
<div class="glass-card" style="margin-bottom: 60px;">
    <h3 style="color: var(--primary-color) !important; margin-bottom: 20px; font-size: 1.8rem;">Churn Analysis</h3>
    <img src="data:image/png;base64,{img3}" class="dashboard-img" alt="Churn Analysis"/>
</div>
""", unsafe_allow_html=True)
