"""
Flask-based web API for crack detection
"""

import logging
from flask import Flask, render_template, jsonify, request, send_file
from pathlib import Path
import sys
import os
import cv2
from io import BytesIO

sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from src.core.detector import CrackDetector
from src.camera.esp32_camera import ESP32Camera
from src.camera.esp32_controller import ESP32Controller
from src.alerts.telegram_notifier import TelegramNotifier
from src.utils.helpers import setup_logging

# Setup
app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False
setup_logging()
logger = logging.getLogger(__name__)

# Initialize components
detector = CrackDetector()
esp32_ctrl = ESP32Controller()
notifier = TelegramNotifier()


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Road Crack Detection API'
    })


@app.route('/api/config')
def config():
    """Get current configuration"""
    return jsonify({
        'model': 'YOLOv8',
        'confidence_threshold': 0.5,
        'esp32_status': 'connected' if esp32_ctrl.health_check() else 'disconnected'
    })


@app.route('/api/detect/image', methods=['POST'])
def detect_image():
    """Detect cracks in uploaded image"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read image
        image_data = file.read()
        nparr = np.frombuffer(image_data, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Detect
        results = detector.detect_cracks_yolo(image)
        
        # Save result
        output_path = Path('output/api_results') / f"detection_{int(time.time())}.jpg"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(output_path), results['frame'])
        
        return jsonify({
            'success': True,
            'detections': results['count'],
            'image_path': str(output_path)
        })
    
    except Exception as e:
        logger.error(f"Detection error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/esp32/status')
def esp32_status():
    """Get ESP32 status"""
    try:
        is_healthy = esp32_ctrl.health_check()
        lat, lon = esp32_ctrl.get_gps()
        
        return jsonify({
            'healthy': is_healthy,
            'gps': {'latitude': lat, 'longitude': lon} if lat else None
        })
    except Exception as e:
        logger.error(f"ESP32 status error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/esp32/command/<cmd>', methods=['POST'])
def esp32_command(cmd):
    """Send command to ESP32"""
    try:
        result = esp32_ctrl.send_command(cmd.upper())
        return jsonify({'command': cmd, 'response': result})
    except Exception as e:
        logger.error(f"Command error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/alert/send', methods=['POST'])
def send_alert():
    """Send Telegram alert"""
    try:
        data = request.json
        message = data.get('message', 'Alert from Road Crack Detection')
        
        import asyncio
        asyncio.run(notifier.send_message(message))
        
        return jsonify({'success': True, 'message': 'Alert sent'})
    except Exception as e:
        logger.error(f"Alert error: {e}")
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
