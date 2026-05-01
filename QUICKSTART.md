# Quick Start Guide

Get started with Road Crack Detection in minutes!

## Installation (5 minutes)

### 1. Install Python 3.8+
- Download: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

### 2. Install Git (for GitHub deployment)
- Download: https://git-scm.com/download/
- Use default installation options

### 3. Setup Project

**Windows (Command Prompt):**
```cmd
# Navigate to project
cd "C:\Users\HARIHARAN\Downloads\Live in Lab\Hari\road-crack-detection"

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env
# Edit .env with your settings (optional)
```

**macOS/Linux (Terminal):**
```bash
# Navigate to project
cd ~/path/to/road-crack-detection

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your settings (optional)
```

## Running Applications

### Streamlit Dashboard (Interactive UI)
```bash
streamlit run app/streamlit/app.py
```
- Opens at: http://localhost:8501
- Features: Real-time detection, image analysis, video processing

### Flask Web API (REST API)
```bash
python app/web/app.py
```
- Runs at: http://localhost:5000
- Access dashboard at: http://localhost:5000
- API endpoint: http://localhost:5000/api/

### Command-line Detection
```bash
python scripts/run_detection.py
```

## GitHub Deployment

### Prerequisites
1. Create GitHub account: https://github.com
2. Install Git: https://git-scm.com/download/

### Deploy (Steps)

#### Windows:
```cmd
cd scripts
deploy_github.bat
```

#### macOS/Linux:
```bash
cd scripts
bash deploy_github.sh
```

#### Manual:
```bash
git init
git add .
git config user.name "Your Name"
git config user.email "your.email@example.com"
git commit -m "Initial commit"
git remote add origin https://github.com/username/road-crack-detection.git
git branch -M main
git push -u origin main
```

## Configuration

Edit `.env` file:
```env
# ESP32 Camera
ESP32_CAMERA_URL=http://192.168.1.100:81/stream

# Telegram Alerts
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# Detection
MIN_CRACK_AREA=500
SEVERITY_THRESHOLD=3000
```

## Testing Your Setup

```bash
# Test Python
python --version

# Test imports
python -c "from src.core.detector import CrackDetector; print('✅ OK')"

# Test with sample image
python scripts/run_detection.py
```

## Common Issues

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `git not found` | Install Git from https://git-scm.com/download/ |
| No camera connected | Use image detection or video file instead |
| Out of memory | Reduce frame resolution in .env |

## File Structure

```
road-crack-detection/
├── src/              # Core application code
├── app/              # Web applications (Streamlit, Flask)
├── hardware/         # Arduino firmware
├── training/         # Model training notebooks
├── tests/            # Unit tests
├── docs/             # Documentation
├── scripts/          # Utility scripts
├── models/           # Pre-trained models
└── README.md         # Full documentation
```

## Next Steps

1. ✅ Install dependencies
2. ✅ Configure .env file
3. ✅ Run Streamlit dashboard
4. ✅ Try image/video detection
5. ✅ Setup ESP32 hardware (optional)
6. ✅ Configure Telegram alerts (optional)
7. ✅ Deploy to GitHub

## Documentation

- [README.md](README.md) - Project overview
- [SETUP.md](docs/SETUP.md) - Detailed setup guide
- [API.md](docs/API.md) - REST API documentation
- [HARDWARE.md](docs/HARDWARE.md) - ESP32 setup
- [GITHUB_DEPLOYMENT.md](docs/GITHUB_DEPLOYMENT.md) - GitHub deployment

## Support

- 📚 Check [docs/](docs/) folder for detailed guides
- 🐛 Report issues on GitHub
- 📧 Contact: contact@example.com

## Video Tutorial (Coming Soon)
- Setup guide video
- Feature demonstration
- Hardware assembly guide

---

**Ready to detect some cracks?** 🛣️

```bash
streamlit run app/streamlit/app.py
```

Enjoy! 🚀
