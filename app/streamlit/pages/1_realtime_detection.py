"""
Real-time crack detection page
"""

import streamlit as st
import cv2
import numpy as np
import logging
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.core.detector import CrackDetector
from src.camera.esp32_camera import ESP32Camera
from src.utils.helpers import setup_logging, get_frame_stats

logger = logging.getLogger(__name__)

st.set_page_config(page_title="Real-time Detection", page_icon="📹", layout="wide")

st.title("📹 Real-time Crack Detection")

col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("Live Stream")
    video_placeholder = st.empty()
    stats_placeholder = st.empty()

with col2:
    st.subheader("⚙️ Settings")
    
    esp32_ip = st.text_input(
        "ESP32-CAM Stream URL",
        value="http://192.168.1.100:81/stream"
    )
    confidence = st.slider("Confidence Threshold", 0.0, 1.0, 0.5, 0.05)
    detection_timeout = st.number_input("Timeout (seconds)", 5, 300, 30)
    
    start_btn = st.button("▶️ Start Detection", key="start")
    stop_btn = st.button("⏹️ Stop Detection", key="stop")

if start_btn:
    try:
        with st.spinner("Connecting to ESP32-CAM..."):
            camera = ESP32Camera(esp32_ip)
            if not camera.connect():
                st.error("❌ Failed to connect to ESP32-CAM")
            else:
                st.success("✅ Connected to ESP32-CAM")
                
                detector = CrackDetector()
                
                import time
                start_time = time.time()
                total_frames = 0
                detected_frames = 0
                
                while time.time() - start_time < detection_timeout:
                    ret, frame = camera.read_frame()
                    if not ret:
                        st.warning("⚠️ Failed to read frame")
                        break
                    
                    total_frames += 1
                    
                    # Detect cracks
                    results = detector.detect_cracks_yolo(frame)
                    if results['count'] > 0:
                        detected_frames += 1
                    
                    # Display
                    output_frame = cv2.cvtColor(results['frame'], cv2.COLOR_RGB2BGR)
                    video_placeholder.image(output_frame, use_column_width=True)
                    
                    # Update stats
                    stats = get_frame_stats(total_frames, detected_frames)
                    with stats_placeholder.container():
                        st.metric("Total Frames", stats['total'])
                        st.metric("Detected", stats['detected'])
                        st.metric("Detection Rate", f"{stats['percentage']:.2f}%")
                
                camera.disconnect()
                st.success("✅ Detection complete!")
                
    except Exception as e:
        st.error(f"❌ Error: {e}")
        logger.error(f"Detection error: {e}")
