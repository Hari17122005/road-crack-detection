# Setup Guide

Detailed setup instructions for Road Crack Detection System.

## System Requirements

- **OS**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 8GB minimum (16GB recommended)
- **GPU**: Optional but recommended (NVIDIA CUDA-compatible)

## Installation Steps

### 1. Prerequisites

**Install Python 3.8+**
- Windows: https://www.python.org/downloads/
- macOS: `brew install python@3.10`
- Linux: `sudo apt-get install python3.10 python3.10-venv`

**Install Git**
- https://git-scm.com/download/

### 2. Clone Repository

```bash
git clone https://github.com/yourusername/road-crack-detection.git
cd road-crack-detection
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**For GPU support (NVIDIA CUDA):**
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 5. Configure Environment

```bash
# Copy example configuration
cp .env.example .env

# Edit .env with your settings
# Edit the file with your preferred editor
```

**Configure these variables:**
- `ESP32_CAMERA_URL`: Your ESP32-CAM stream URL
- `ESP32_CONTROLLER_IP`: Your ESP32 controller IP
- `TELEGRAM_BOT_TOKEN`: Your Telegram bot token
- `TELEGRAM_CHAT_ID`: Your Telegram chat ID

### 6. Download Model

The model will auto-download on first run, or manually:

```bash
python -c "from src.core.detector import CrackDetector; CrackDetector()"
```

## Configuration

### Environment Variables

**Model Configuration:**
```env
MODEL_NAME=YOLOv8_Small_RDD.pt
MODEL_CONFIDENCE_THRESHOLD=0.5
```

**Camera Configuration:**
```env
ESP32_CAMERA_URL=http://192.168.1.100:81/stream
ESP32_CONTROLLER_IP=http://192.168.1.101
ESP32_TIMEOUT=3
```

**Telegram Setup:**
```env
TELEGRAM_BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
TELEGRAM_CHAT_ID=1234567890
```

### Getting Telegram Credentials

1. **Bot Token:**
   - Open Telegram and chat with @BotFather
   - Send `/newbot`
   - Follow instructions to create bot
   - Copy the token

2. **Chat ID:**
   - Chat with @userinfobot on Telegram
   - It displays your chat ID
   - Copy to `TELEGRAM_CHAT_ID`

### ESP32 Configuration

**Finding ESP32 IP Address:**
1. Connect ESP32 to WiFi
2. Open router's admin panel
3. Check DHCP client list or connected devices
4. Find device named "esp32-cam" or "esp32"
5. Note the IP address

**Common Default IPs:**
- Camera: `192.168.1.100:81/stream`
- Controller: `192.168.1.101`

## Running Applications

### Streamlit Dashboard

```bash
streamlit run app/streamlit/app.py
```

Access at: `http://localhost:8501`

Features:
- Real-time detection
- Image analysis
- Video processing
- System information

### Flask Web API

```bash
python app/web/app.py
```

Access at: `http://localhost:5000`

Features:
- REST API endpoints
- Dashboard interface
- System status monitoring

### Command Line Detection

```bash
# Standard detection
python scripts/run_detection.py

# Autonomous inspection with ESP32
python scripts/run_detection.py autonomous
```

## Testing Installation

```bash
# Test imports
python -c "from src.core.detector import CrackDetector; print('✅ Core module OK')"
python -c "from src.camera.esp32_controller import ESP32Controller; print('✅ Camera module OK')"
python -c "from src.alerts.telegram_notifier import TelegramNotifier; print('✅ Alerts module OK')"

# Test health endpoint (with Flask running)
curl http://localhost:5000/api/health
```

## Troubleshooting

### Module Import Errors

**Problem:** `ModuleNotFoundError: No module named 'src'`

**Solution:**
```bash
# Make sure you're in project root
cd road-crack-detection
# Add to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### ESP32 Connection Issues

**Problem:** Cannot connect to ESP32

**Solutions:**
1. Check ESP32 is powered on
2. Verify WiFi connection
3. Confirm IP address is correct
4. Check firewall settings
5. Try accessing stream URL in browser

### Telegram Not Working

**Problem:** No alerts sent

**Solutions:**
1. Verify bot token in `.env`
2. Check chat ID is correct
3. Ensure bot has message permissions
4. Check internet connectivity
5. Review logs for errors

### Model Download Issues

**Problem:** Model fails to download

**Solutions:**
1. Check internet connectivity
2. Verify GitHub is accessible
3. Try manual download and place in `models/`
4. Check disk space (need ~500MB)

### Out of Memory Error

**Problem:** `MemoryError` during detection

**Solutions:**
1. Reduce frame resolution
2. Lower batch size
3. Use smaller model variant
4. Close other applications
5. Increase virtual memory

## Performance Optimization

### For Faster Detection

```env
# Smaller frame size
FRAME_RESIZE_WIDTH=320
FRAME_RESIZE_HEIGHT=320

# Lower confidence threshold
MODEL_CONFIDENCE_THRESHOLD=0.4
```

### For Better Accuracy

```env
# Larger frame size
FRAME_RESIZE_WIDTH=640
FRAME_RESIZE_HEIGHT=640

# Higher confidence threshold
MODEL_CONFIDENCE_THRESHOLD=0.6
```

### GPU Acceleration

Ensure CUDA is installed and PyTorch is GPU-enabled:

```bash
python -c "import torch; print(torch.cuda.is_available())"
```

## Next Steps

1. Review [API documentation](API.md)
2. Check [hardware setup guide](HARDWARE.md)
3. Read [configuration options](CONFIGURATION.md)
4. Review example notebooks in `training/notebooks/`

## Support

- 📚 Documentation: See `docs/` folder
- 🐛 Issues: GitHub Issues
- 📧 Email: contact@example.com

---

Last Updated: 2024
