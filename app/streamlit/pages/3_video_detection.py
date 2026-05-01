"""
Video-based crack detection page
"""

import streamlit as st
import cv2
import numpy as np
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.core.detector import CrackDetector
from src.utils.helpers import get_frame_stats

st.set_page_config(page_title="Video Detection", page_icon="🎥", layout="wide")

st.title("🎥 Video-Based Crack Detection")

st.markdown("Upload a video to detect road cracks")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Upload Video")
    uploaded_file = st.file_uploader("Choose a video", type=['mp4', 'avi', 'mov', 'mkv'])

with col2:
    st.subheader("⚙️ Settings")
    confidence = st.slider("Confidence Threshold", 0.0, 1.0, 0.5, 0.05)
    process_every_n = st.number_input("Process every N frames", 1, 30, 5)

if uploaded_file is not None:
    # Save uploaded video temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp:
        tmp.write(uploaded_file.read())
        video_path = tmp.name
    
    try:
        # Open video
        cap = cv2.VideoCapture(video_path)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        st.subheader(f"📊 Video Info")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Frames", total_frames)
        with col2:
            st.metric("FPS", f"{fps:.2f}")
        with col3:
            duration = total_frames / fps if fps > 0 else 0
            st.metric("Duration", f"{duration:.1f}s")
        
        # Process video
        if st.button("▶️ Process Video"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            detector = CrackDetector()
            frame_count = 0
            detected_frames = 0
            results_frames = []
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_count += 1
                
                # Process every N frames
                if frame_count % process_every_n == 0:
                    results = detector.detect_cracks_yolo(frame)
                    if results['count'] > 0:
                        detected_frames += 1
                    results_frames.append(results['frame'])
                
                # Update progress
                progress = min(frame_count / total_frames, 1.0)
                progress_bar.progress(progress)
                status_text.text(f"Processing: {frame_count}/{total_frames} frames")
            
            cap.release()
            
            # Show results
            st.success("✅ Processing complete!")
            
            stats = get_frame_stats(frame_count, detected_frames)
            st.subheader("📈 Results")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Frames Processed", stats['total'])
            with col2:
                st.metric("Cracks Detected", stats['detected'])
            with col3:
                st.metric("Detection Rate", f"{stats['percentage']:.2f}%")
            
            # Display sample frames
            if results_frames:
                st.subheader("🖼️ Sample Detected Frames")
                cols = st.columns(min(3, len(results_frames)))
                for idx, frame in enumerate(results_frames[:3]):
                    with cols[idx % 3]:
                        st.image(cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
    
    except Exception as e:
        st.error(f"❌ Error processing video: {e}")
    finally:
        Path(video_path).unlink(missing_ok=True)
