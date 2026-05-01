"""
Image-based crack detection page
"""

import streamlit as st
import cv2
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.core.detector import CrackDetector
from src.utils.helpers import get_severity_action

st.set_page_config(page_title="Image Detection", page_icon="🖼️", layout="wide")

st.title("🖼️ Image-Based Crack Detection")

st.markdown("Upload an image to detect road cracks")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Upload Image")
    uploaded_file = st.file_uploader("Choose an image", type=['jpg', 'jpeg', 'png', 'bmp'])

with col2:
    st.subheader("⚙️ Settings")
    method = st.radio("Detection Method", ["YOLO", "Traditional"])
    confidence = st.slider("Confidence Threshold", 0.0, 1.0, 0.5, 0.05)

if uploaded_file is not None:
    # Read image
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    
    # Display original
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Original Image")
        st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    
    # Process
    with st.spinner("Analyzing image..."):
        detector = CrackDetector()
        
        if method == "YOLO":
            results = detector.detect_cracks_yolo(image)
            detection_count = results['count']
            processed_frame = results['frame']
        else:
            crack_data = detector.detect_cracks_traditional(image)
            detection_count = 1 if crack_data['detected'] else 0
            processed_frame = image.copy()
            if crack_data['contour'] is not None:
                cv2.drawContours(processed_frame, [crack_data['contour']], 0, (0, 0, 255), 2)
    
    # Display results
    with col2:
        st.subheader("Detection Results")
        st.image(cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB))
    
    # Show metrics
    st.markdown("---")
    st.subheader("📊 Results")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Detections", detection_count)
    with col2:
        severity = "High" if detection_count > 0 else "None"
        st.metric("Severity", severity)
    with col3:
        st.metric("Confidence", f"{confidence:.2f}")
    
    if detection_count > 0:
        st.info("ℹ️ " + get_severity_action("Severe" if detection_count > 1 else "Moderate"))
    else:
        st.success("✅ No cracks detected")
