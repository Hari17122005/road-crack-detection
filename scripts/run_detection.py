"""
Main entry point for running crack detection
"""

import asyncio
import logging
import time
import cv2
import random
from pathlib import Path
from src.core.detector import CrackDetector
from src.camera.esp32_camera import ESP32Camera
from src.camera.esp32_controller import ESP32Controller
from src.alerts.telegram_notifier import TelegramNotifier
from src.utils.helpers import setup_logging, get_frame_stats, format_timestamp
from src.core.config import DETECTION_TIMEOUT, OUTPUT_DIR, LOG_FILE

# Setup logging
setup_logging(log_file=LOG_FILE)
logger = logging.getLogger(__name__)


async def run_detection_session(camera_url=None, timeout=None):
    """
    Run a complete detection session
    
    Args:
        camera_url (str): Optional camera URL override
        timeout (int): Optional timeout override
    """
    logger.info("Starting detection session...")
    
    timeout = timeout or DETECTION_TIMEOUT
    detector = CrackDetector()
    camera = ESP32Camera(camera_url)
    notifier = TelegramNotifier()
    
    try:
        # Connect to camera
        if not camera.connect():
            logger.error("Failed to connect to camera")
            return
        
        start_time = time.time()
        frame_count = 0
        detected_count = 0
        detected_frames = []
        
        logger.info(f"Running detection for {timeout} seconds...")
        
        while time.time() - start_time < timeout:
            ret, frame = camera.read_frame()
            if not ret:
                logger.warning("Failed to read frame")
                continue
            
            frame_count += 1
            
            # Detect cracks
            results = detector.detect_cracks_yolo(frame)
            
            if results['count'] > 0:
                detected_count += 1
                
                # Save frame
                frame_path = detector.save_frame(results['frame'], 'detection')
                detected_frames.append(str(frame_path))
                logger.info(f"Crack detected in frame {frame_count}")
            
            # Display progress
            if frame_count % 10 == 0:
                elapsed = time.time() - start_time
                logger.info(f"Processed {frame_count} frames in {elapsed:.1f}s")
        
        # Session complete
        elapsed_time = time.time() - start_time
        stats = get_frame_stats(frame_count, detected_count)
        
        logger.info("=" * 50)
        logger.info("DETECTION SESSION COMPLETE")
        logger.info("=" * 50)
        logger.info(f"Duration: {elapsed_time:.1f} seconds")
        logger.info(f"Total frames: {stats['total']}")
        logger.info(f"Detections: {stats['detected']}")
        logger.info(f"Detection rate: {stats['percentage']:.2f}%")
        logger.info("=" * 50)
        
        # Send alert if detections found
        if detected_frames:
            sample_frames = random.sample(
                detected_frames,
                min(5, len(detected_frames))
            )
            
            logger.info(f"Sending alert with {len(sample_frames)} sample images...")
            await notifier.send_alert(
                detection_percent=stats['percentage'],
                detected_count=stats['detected'],
                frame_paths=sample_frames
            )
        else:
            logger.info("No cracks detected, skipping alert")
        
    except Exception as e:
        logger.error(f"Detection error: {e}", exc_info=True)
    finally:
        camera.disconnect()
        logger.info("Detection session ended")


def run_autonomous_inspection(commands, delay=1.0):
    """
    Run autonomous inspection with ESP32 controller
    
    Args:
        commands (list): List of movement commands
        delay (float): Delay between commands
    """
    logger.info("Starting autonomous inspection...")
    
    controller = ESP32Controller()
    detector = CrackDetector()
    
    try:
        # Execute commands
        for i, cmd in enumerate(commands):
            logger.info(f"Command {i+1}/{len(commands)}: {cmd}")
            
            response = controller.send_command(cmd)
            
            # Run detection during forward movement
            if cmd.startswith("F") and response != "0":
                logger.info("Running detection during forward movement...")
                asyncio.run(run_detection_session(timeout=5))
            
            time.sleep(delay)
        
        logger.info("Autonomous inspection complete!")
        
    except Exception as e:
        logger.error(f"Autonomous inspection error: {e}", exc_info=True)


if __name__ == "__main__":
    import sys
    
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║     Road Crack Detection System - Detection Runner         ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # Example usage
    if len(sys.argv) > 1 and sys.argv[1] == "autonomous":
        # Run autonomous inspection
        commands = ["F", "F", "F", "L", "F", "F", "R", "F", "F"]
        run_autonomous_inspection(commands)
    else:
        # Run standard detection
        try:
            asyncio.run(run_detection_session())
        except KeyboardInterrupt:
            logger.info("Detection interrupted by user")
