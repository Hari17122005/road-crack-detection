# Road Crack Detection System

A comprehensive automated road crack detection system using YOLOv8, ESP32-CAM, and autonomous vehicle control.

## 🎯 Features

- **Real-time Detection**: YOLOv8-based crack detection from live camera streams
- **Multi-modal Processing**: Image, video, and real-time stream analysis
- **Autonomous Navigation**: ESP32-based vehicle control for autonomous inspection
- **GPS Tracking**: Location-based damage mapping and reporting
- **Alerts**: Real-time Telegram notifications with detection images
- **Web Dashboard**: Flask-based REST API and web interface
- **Streamlit UI**: Interactive multi-page detection interface

## 🏗️ Project Structure

```
road-crack-detection/
├── src/                          # Core application code
│   ├── core/                     # Detection logic
│   │   ├── config.py            # Configuration management
│   │   └── detector.py          # YOLOv8 detector class
│   ├── camera/                   # Camera & vehicle control
│   │   ├── esp32_camera.py      # ESP32-CAM stream handler
│   │   └── esp32_controller.py  # Vehicle command controller
│   ├── alerts/                   # Notification system
│   │   └── telegram_notifier.py # Telegram integration
│   └── utils/                    # Utility functions
│       └── helpers.py            # Helper functions
├── app/                          # Applications
│   ├── streamlit/               # Streamlit dashboard
│   │   ├── app.py              # Main app
│   │   └── pages/              # Multi-page UI
│   └── web/                     # Flask web API
│       ├── app.py              # API server
│       └── templates/          # HTML templates
├── hardware/                     # Arduino code
│   ├── esp32_camera/           # ESP32-CAM firmware
│   └── esp32_controller/       # ESP32 controller firmware
├── training/                     # Model training
│   ├── notebooks/              # Jupyter notebooks
│   └── dataset/                # Training dataset
├── tests/                        # Unit tests
├── docs/                         # Documentation
├── models/                       # Pre-trained models
├── output/                       # Detection results
└── scripts/                      # Utility scripts
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda
- ESP32-CAM or local webcam

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/road-crack-detection.git
   cd road-crack-detection
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

### Running the Applications

**Streamlit Dashboard**:
```bash
streamlit run app/streamlit/app.py
```

**Flask Web API**:
```bash
python app/web/app.py
```

**Real-time Detection** (Command line):
```bash
python scripts/run_detection.py
```

## 🔧 Configuration

Edit `.env` file to configure:

```env
# Model
MODEL_NAME=YOLOv8_Small_RDD.pt
MODEL_CONFIDENCE_THRESHOLD=0.5

# ESP32 Camera
ESP32_CAMERA_URL=http://192.168.1.100:81/stream
ESP32_CONTROLLER_IP=http://192.168.1.101

# Telegram Alerts
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# Detection
MIN_CRACK_AREA=500
SEVERITY_THRESHOLD=3000
DETECTION_TIMEOUT=20
```

## 📡 API Documentation

See [API.md](docs/API.md) for complete API documentation.

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Detect Cracks in Image
```bash
curl -X POST -F "image=@test.jpg" http://localhost:5000/api/detect/image
```

### ESP32 Control
```bash
curl -X POST http://localhost:5000/api/esp32/command/F
```

## 🛠️ Development

### Setup Development Environment
```bash
pip install -r requirements-dev.txt
```

### Run Tests
```bash
pytest tests/
```

### Code Style
```bash
black src/ app/
flake8 src/ app/
```

## 📚 Documentation

- [Setup Guide](docs/SETUP.md) - Detailed setup instructions
- [API Reference](docs/API.md) - REST API documentation
- [Configuration](docs/CONFIGURATION.md) - Configuration options
- [Hardware Setup](docs/HARDWARE.md) - ESP32 setup guide

## 🤖 Hardware Setup

### ESP32-CAM
- Requires Arduino IDE
- Install ESP32 board support
- See [Hardware Guide](docs/HARDWARE.md)

### ESP32 Controller (for autonomous vehicle)
- Connect to motor driver
- Flash Hari_client.ino firmware

## 📊 Model Information

- **Model**: YOLOv8 Small (Road Damage Detection)
- **Dataset**: Japanese and Indian road damage dataset
- **Accuracy**: High precision on diverse road conditions
- **Size**: ~89.5MB

## 🔔 Notifications

The system supports Telegram alerts with:
- Detection statistics
- Sample detected images
- GPS location (if available)
- Severity classification

Configure with your bot token and chat ID in `.env`.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to the branch
5. Open a Pull Request

See [CONTRIBUTING.md](docs/CONTRIBUTING.md) for details.

## 📝 License

MIT License - see LICENSE file for details.

## 📧 Contact

For questions or support, contact: contact@example.com

## 🙏 Acknowledgments

- Ultralytics for YOLOv8
- Japanese and Indian road damage datasets
- Open source community

---

**Last Updated**: 2024
**Status**: ✅ Production Ready
