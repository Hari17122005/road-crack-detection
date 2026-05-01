"""
Setup script for Road Crack Detection package
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="road-crack-detection",
    version="1.0.0",
    description="Automated road crack detection using YOLOv8 and autonomous vehicles",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="contact@example.com",
    url="https://github.com/yourusername/road-crack-detection",
    license="MIT",
    packages=find_packages(),
    
    python_requires=">=3.8",
    
    install_requires=[
        "opencv-python>=4.8.0",
        "ultralytics>=8.0.0",
        "numpy>=1.24.0",
        "Pillow>=10.0.0",
        "streamlit>=1.28.0",
        "flask>=3.0.0",
        "flask-cors>=4.0.0",
        "python-telegram-bot>=20.3",
        "requests>=2.31.0",
        "python-dotenv>=1.0.0",
        "pyyaml>=6.0.0",
    ],
    
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.9.0",
            "flake8>=6.1.0",
            "pylint>=3.0.0",
            "jupyter>=1.0.0",
        ],
        "gpu": [
            "torch>=2.0.0",
            "torchvision>=0.15.0",
            "torchaudio>=2.0.0",
        ],
    },
    
    entry_points={
        "console_scripts": [
            "rcd-detect=scripts.run_detection:main",
        ],
    },
    
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Processing",
    ],
    
    keywords="crack detection yolo computer-vision esp32 autonomous-vehicle",
    
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/road-crack-detection/issues",
        "Documentation": "https://github.com/yourusername/road-crack-detection/docs",
        "Source Code": "https://github.com/yourusername/road-crack-detection",
    },
)
