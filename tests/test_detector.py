"""
Unit tests for crack detector
"""

import unittest
import cv2
import numpy as np
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.detector import CrackDetector
from src.core.config import MIN_CRACK_AREA, SEVERITY_THRESHOLD


class TestCrackDetector(unittest.TestCase):
    """Test cases for CrackDetector class"""
    
    @classmethod
    def setUpClass(cls):
        """Setup test fixtures"""
        cls.detector = CrackDetector()
    
    def test_detector_initialization(self):
        """Test detector loads successfully"""
        self.assertIsNotNone(self.detector)
        self.assertIsNotNone(self.detector.model)
    
    def test_detect_cracks_returns_dict(self):
        """Test detect_cracks returns proper structure"""
        # Create dummy frame
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        
        result = self.detector.detect_cracks_yolo(frame)
        
        self.assertIsInstance(result, dict)
        self.assertIn('detections', result)
        self.assertIn('count', result)
        self.assertIn('frame', result)
    
    def test_severity_calculation(self):
        """Test severity calculation"""
        # Severe
        severity = self.detector.calculate_severity(SEVERITY_THRESHOLD + 100)
        self.assertEqual(severity, 'Severe')
        
        # Moderate
        severity = self.detector.calculate_severity(MIN_CRACK_AREA + 100)
        self.assertEqual(severity, 'Moderate')
        
        # Minor
        severity = self.detector.calculate_severity(MIN_CRACK_AREA - 100)
        self.assertEqual(severity, 'Minor')
    
    def test_save_frame(self):
        """Test frame saving"""
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        
        path = self.detector.save_frame(frame, 'test')
        
        self.assertTrue(path.exists())
        self.assertIn('test', path.name)
        
        # Cleanup
        path.unlink()


if __name__ == '__main__':
    unittest.main()
