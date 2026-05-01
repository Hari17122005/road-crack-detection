"""
Main Streamlit application for Road Crack Detection
Provides real-time detection, image analysis, and video processing
"""

import streamlit as st
import logging
import sys
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set page config
st.set_page_config(
    page_title="Road Crack Detection",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Styling
st.markdown("""
<style>
    .main {
        padding: 0rem 0rem;
    }
    .metric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("🛣️ Road Crack Detection System")
st.markdown("Automated road damage detection using YOLOv8")

# Sidebar navigation
with st.sidebar:
    st.logo("docs/assets/logo.png", size="large") if Path("docs/assets/logo.png").exists() else None
    
    page = st.radio(
        "Select Mode",
        ["Home", "Real-time Detection", "Image Detection", "Video Detection", "About"],
        icons=["house", "camera", "image", "film", "info"]
    )

# Load selected page
if page == "Home":
    st.header("Welcome to Road Crack Detection")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📊 Features")
        st.write("""
        - ✨ Real-time crack detection using YOLOv8
        - 📷 Image analysis
        - 🎥 Video processing
        - 📍 GPS integration
        - 🤖 Autonomous vehicle control
        - 📬 Telegram alerts
        """)
    with col2:
        st.subheader("🚀 Getting Started")
        st.write("""
        1. Configure your ESP32 camera IP
        2. Select detection mode
        3. View results and alerts
        4. Export reports
        """)
    
    st.info("ℹ️ Use the sidebar to navigate to different detection modes.")

elif page == "About":
    st.header("About This Project")
    st.markdown("""
    ## Road Crack Detection System
    
    This project uses advanced computer vision and machine learning to detect road damage in real-time.
    
    ### Technology Stack
    - **Model**: YOLOv8 (Ultralytics)
    - **Framework**: Streamlit
    - **Hardware**: ESP32-CAM, Arduino
    - **Notifications**: Telegram Bot API
    
    ### Features
    - Real-time video stream processing
    - High-accuracy crack detection
    - Severity classification
    - GPS location tracking
    - Automated alerts
    - Data logging and reporting
    
    ### Use Cases
    - Road maintenance planning
    - Infrastructure monitoring
    - Autonomous vehicle inspection
    - Insurance assessment
    """)

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 10px;'>
    <p>🔗 <a href='https://github.com' target='_blank'>GitHub</a> | 
       📧 <a href='mailto:contact@example.com'>Contact</a></p>
    <p style='font-size: 0.8em;'>© 2024 Road Crack Detection. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
