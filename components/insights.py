import streamlit as st

def render_insights():
    st.markdown("""
<div style="max-width: 1100px; margin: auto; padding: 40px 0;">
    <h2 style="font-size: 2.5rem; text-align: center; margin-bottom: 50px;">Key Business Insights</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px;">
        <div class="glass-card">
            <h4 style="margin-bottom: 10px; color: var(--primary-color) !important;">Auto-Renew Advantage</h4>
            <p>Auto-Renew customers have significantly better retention rates compared to manual renewals.</p>
        </div>
        <div class="glass-card">
            <h4 style="margin-bottom: 10px; color: var(--primary-color) !important;">Acquisition Channels</h4>
            <p>Web Browser is the largest and most effective acquisition channel for new subscriptions.</p>
        </div>
        <div class="glass-card">
            <h4 style="margin-bottom: 10px; color: var(--primary-color) !important;">Core Demographics</h4>
            <p>Customers aged 26–35 form the largest known customer segment, representing the core audience.</p>
        </div>
        <div class="glass-card">
            <h4 style="margin-bottom: 10px; color: var(--primary-color) !important;">Customer Tenure</h4>
            <p>Long-tenure customers show higher retention, indicating strong loyalty once past the initial period.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
