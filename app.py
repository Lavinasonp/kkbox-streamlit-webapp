import streamlit as st

st.set_page_config(
    page_title="KKBOX Churn Analytics | Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from utils.helpers import load_css
from components.hero import render_hero
from components.overview import render_overview
from components.showcase import render_showcase
from components.insights import render_insights

def main():
    # Load custom CSS (simplified for light weight)
    load_css("styles/main.css")
    
    # 1. Hero
    render_hero()
    
    # 2. Overview
    render_overview()
    
    # 3. Dashboard Showcase
    render_showcase()
    
    # 4. Insights
    render_insights()

if __name__ == "__main__":
    main()
