#!/bin/bash
# Initialize project setup - Creates .env file and installs dependencies

echo
echo "======================================================"
echo "  Road Crack Detection - Project Setup"
echo "======================================================"
echo

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed or not in PATH"
    echo "Please download and install Python from: https://www.python.org/downloads/"
    exit 1
fi

echo "[OK] Python is installed"
python3 --version

# Create virtual environment
echo "[INFO] Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "[INFO] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "[INFO] Installing dependencies (this may take a few minutes)..."
pip install --upgrade pip
pip install -r requirements.txt

# Copy .env file
if [ ! -f .env ]; then
    echo "[INFO] Creating .env file from template..."
    cp .env.example .env
    echo "[WARNING] Please edit .env file with your configuration"
fi

echo
echo "======================================================"
echo "  Setup Complete!"
echo "======================================================"
echo
echo "Next steps:"
echo "1. Edit .env file with your settings"
echo "2. Run: streamlit run app/streamlit/app.py"
echo "3. Or run: python app/web/app.py"
echo
echo "To activate virtual environment later, run:"
echo "  source venv/bin/activate"
echo
