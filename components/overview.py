import streamlit as st

def render_overview():
    st.markdown("""
<div style="padding: 20px 0; max-width: 1100px; margin: auto;">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px;">
        <!-- Business Problem -->
        <div class="glass-card">
            <h3 style="color: var(--primary-color) !important; margin-bottom: 15px;">Business Context</h3>
            <p style="font-size: 1.1rem; line-height: 1.6;">
                Music streaming platforms face customer churn, making it challenging to maximize subscriber retention.<br><br>
                This project analyzes customer demographics, engagement behavior, subscription activity, and renewal patterns to identify retention opportunities.
            </p>
        </div>
        <!-- Executive Summary -->
        <div class="glass-card">
            <h3 style="color: var(--primary-color) !important; margin-bottom: 15px;">Project Scope</h3>
            <ul style="list-style-type: none; padding: 0; font-size: 1.1rem; line-height: 1.8;">
                <li>✓ 725K+ Customers Analysed</li>
                <li>✓ 18M+ User Activity Records</li>
                <li>✓ Python (Data Engineering)</li>
                <li>✓ Power BI (Visualization)</li>
            </ul>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
