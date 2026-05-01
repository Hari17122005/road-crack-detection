"""
ESP32 camera module for video stream handling
"""

import logging
import cv2
import numpy as np
from src.core.config import ESP32_CAMERA_URL

logger = logging.getLogger(__name__)


class ESP32Camera:
    """Handles ESP32-CAM video stream capture"""

    def __init__(self, stream_url=None):
        """
        Initialize ESP32 camera
        
        Args:
            stream_url (str): MJPEG stream URL
        """
        self.stream_url = stream_url or ESP32_CAMERA_URL
        self.cap = None

    def connect(self):
        """
        Connect to ESP32-CAM stream
        
        Returns:
            bool: True if connection successful
        """
        try:
            self.cap = cv2.VideoCapture(self.stream_url)
            if not self.cap.isOpened():
                logger.error("Failed to open ESP32-CAM stream")
                return False
            logger.info(f"Connected to ESP32-CAM: {self.stream_url}")
            return True
        except Exception as e:
            logger.error(f"Connection error: {e}")
            return False

    def read_frame(self):
        """
        Read frame from stream
        
        Returns:
            tuple: (success, frame) where success is bool and frame is numpy array
        """
        if self.cap is None or not self.cap.isOpened():
            logger.error("Camera not connected")
            return False, None
        
        try:
            ret, frame = self.cap.read()
            if not ret:
                logger.warning("Failed to read frame from camera")
            return ret, frame
        except Exception as e:
            logger.error(f"Error reading frame: {e}")
            return False, None

    def disconnect(self):
        """Disconnect from stream"""
        if self.cap is not None:
            self.cap.release()
            logger.info("Camera disconnected")

    def get_frame_info(self):
        """
        Get frame resolution and properties
        
        Returns:
            dict: Frame properties
        """
        if self.cap is None or not self.cap.isOpened():
            return None
        
        return {
            'width': int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'fps': int(self.cap.get(cv2.CAP_PROP_FPS))
        }

    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()
