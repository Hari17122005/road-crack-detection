"""
Core crack detection module using YOLOv8
Handles model loading, inference, and crack detection
"""

import logging
import cv2
import numpy as np
import requests
from pathlib import Path
from ultralytics import YOLO
from datetime import datetime
from .config import (
    MODEL_PATH,
    MODEL_URL,
    MODEL_CONFIDENCE_THRESHOLD,
    MIN_CRACK_AREA,
    SEVERITY_THRESHOLD,
    PIXEL_TO_MM,
    OUTPUT_DIR,
)

logger = logging.getLogger(__name__)


class CrackDetector:
    """Detects road cracks using YOLOv8 model"""

    def __init__(self, model_path=None):
        """
        Initialize the crack detector
        
        Args:
            model_path (Path): Path to YOLO model file
        """
        self.model_path = model_path or MODEL_PATH
        self.model = None
        self.load_model()

    def load_model(self):
        """Load or download the YOLO model"""
        if not self.model_path.exists():
            logger.info(f"Downloading model from {MODEL_URL}...")
            self._download_model()
        
        try:
            self.model = YOLO(str(self.model_path))
            logger.info(f"Model loaded successfully: {self.model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise

    @staticmethod
    def _download_model():
        """Download model from URL"""
        try:
            response = requests.get(MODEL_URL, stream=True, timeout=30)
            response.raise_for_status()
            
            MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
            with open(MODEL_PATH, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            logger.info("Model downloaded successfully")
        except Exception as e:
            logger.error(f"Failed to download model: {e}")
            raise

    def detect_cracks_yolo(self, frame):
        """
        Detect cracks using YOLO model
        
        Args:
            frame: Input image frame
            
        Returns:
            dict: Detection results
        """
        if self.model is None:
            raise RuntimeError("Model not loaded")
        
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Resize for faster inference
            resized = cv2.resize(rgb_frame, (640, 640))
            
            # Run detection
            results = self.model.predict(
                resized,
                conf=MODEL_CONFIDENCE_THRESHOLD,
                verbose=False
            )
            
            detections = []
            if results[0].boxes:
                for box in results[0].boxes:
                    detections.append({
                        'confidence': float(box.conf),
                        'class': int(box.cls),
                        'coords': box.xyxy.cpu().numpy()[0]
                    })
            
            return {
                'detections': detections,
                'frame': results[0].plot(),
                'count': len(detections)
            }
        except Exception as e:
            logger.error(f"Detection error: {e}")
            return {'detections': [], 'frame': frame, 'count': 0}

    @staticmethod
    def detect_cracks_traditional(frame):
        """
        Traditional crack detection using edge detection
        Fallback method if YOLO fails
        
        Args:
            frame: Input image frame
            
        Returns:
            dict: Detection results
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (7, 7), 0)
        edges = cv2.Canny(blur, 40, 120)
        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )
        
        crack_data = {
            'detected': False,
            'area': 0,
            'length': 0,
            'severity': 'None',
            'contour': None
        }
        
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > MIN_CRACK_AREA:
                crack_data['detected'] = True
                crack_data['area'] = area
                crack_data['length'] = round(
                    cv2.arcLength(cnt, True) * PIXEL_TO_MM, 2
                )
                crack_data['severity'] = (
                    'Severe' if area > SEVERITY_THRESHOLD else 'Moderate'
                )
                crack_data['contour'] = cnt
                break
        
        return crack_data

    @staticmethod
    def calculate_severity(area):
        """Determine severity level based on crack area"""
        if area > SEVERITY_THRESHOLD:
            return 'Severe'
        elif area > MIN_CRACK_AREA:
            return 'Moderate'
        return 'Minor'

    @staticmethod
    def save_frame(frame, prefix='detection'):
        """
        Save detected frame to disk
        
        Args:
            frame: Image frame to save
            prefix: Filename prefix
            
        Returns:
            Path: Path to saved file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{prefix}_{timestamp}.jpg"
        filepath = OUTPUT_DIR / "detected_frames" / filename
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        cv2.imwrite(str(filepath), frame)
        logger.info(f"Frame saved: {filepath}")
        return filepath
