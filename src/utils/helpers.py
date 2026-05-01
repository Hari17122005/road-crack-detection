"""
Utility functions for the crack detection system
"""

import cv2
import logging
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


def setup_logging(log_file=None, level=logging.INFO):
    """
    Configure logging for the application
    
    Args:
        log_file (str/Path): Optional log file path
        level: Logging level
    """
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        log_file = Path(log_file)
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)
    
    logger.info("Logging initialized")


def draw_text(img, text, pos, color=(255, 255, 255), size=0.9, thickness=2):
    """
    Draw text with outline on image for better visibility
    
    Args:
        img: Input image
        text: Text to draw
        pos: (x, y) position
        color: Text color (B, G, R)
        size: Font size
        thickness: Text thickness
    """
    cv2.putText(
        img, text, pos,
        cv2.FONT_HERSHEY_SIMPLEX, size,
        (0, 0, 0), thickness + 2, cv2.LINE_AA
    )
    cv2.putText(
        img, text, pos,
        cv2.FONT_HERSHEY_SIMPLEX, size,
        color, thickness, cv2.LINE_AA
    )


def get_severity_action(severity):
    """
    Get action plan based on severity level
    
    Args:
        severity (str): Severity level (Minor, Moderate, Severe)
        
    Returns:
        str: Recommended action
    """
    actions = {
        'Severe': '🛑 Immediate inspection required. Possible road closure or repair.',
        'Moderate': '⚠️ Schedule maintenance. Monitor regularly.',
        'Minor': '✅ Monitor periodically.',
        'None': '✅ No action needed.'
    }
    return actions.get(severity, actions['None'])


def format_timestamp(dt=None):
    """
    Format datetime for display
    
    Args:
        dt (datetime): Datetime object, uses current time if None
        
    Returns:
        str: Formatted timestamp
    """
    if dt is None:
        dt = datetime.now()
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def get_frame_stats(total_frames, detected_frames):
    """
    Calculate detection statistics
    
    Args:
        total_frames (int): Total frames processed
        detected_frames (int): Frames with detections
        
    Returns:
        dict: Statistics
    """
    percentage = (detected_frames / total_frames * 100) if total_frames > 0 else 0
    return {
        'total': total_frames,
        'detected': detected_frames,
        'percentage': percentage,
        'clean': total_frames - detected_frames
    }


def validate_ip_address(ip):
    """
    Validate IP address format
    
    Args:
        ip (str): IP address to validate
        
    Returns:
        bool: True if valid
    """
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    try:
        return all(0 <= int(part) <= 255 for part in parts)
    except ValueError:
        return False


def ensure_dir_exists(directory):
    """
    Ensure directory exists, create if needed
    
    Args:
        directory (str/Path): Directory path
        
    Returns:
        Path: Directory path
    """
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path
