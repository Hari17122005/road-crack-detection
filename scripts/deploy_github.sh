#!/bin/bash
# GitHub deployment script for Road Crack Detection

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Road Crack Detection - GitHub Deployment${NC}"
echo "================================================"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo -e "${YELLOW}⚠️ Git is not installed. Please install Git first.${NC}"
    echo "Visit: https://git-scm.com/downloads"
    exit 1
fi

# Initialize git repository
echo -e "${BLUE}📦 Initializing Git repository...${NC}"
git init

# Add all files
echo -e "${BLUE}📝 Adding files to staging...${NC}"
git add .

# Initial commit
echo -e "${BLUE}💾 Creating initial commit...${NC}"
git config user.email "you@example.com"
git config user.name "Your Name"
git commit -m "Initial commit: Road Crack Detection System

- Scalable project structure
- YOLOv8-based crack detection
- Streamlit dashboard and Flask API
- ESP32 hardware integration
- Comprehensive documentation
- Unit tests"

# Ask for GitHub repository URL
echo -e "${YELLOW}📌 GitHub Repository Setup${NC}"
read -p "Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): " repo_url

if [ -z "$repo_url" ]; then
    echo -e "${YELLOW}⚠️ No repository URL provided. Skipping remote setup.${NC}"
    echo "To push later, run:"
    echo "  git remote add origin <repo_url>"
    echo "  git branch -M main"
    echo "  git push -u origin main"
else
    # Add remote
    echo -e "${BLUE}🔗 Adding remote repository...${NC}"
    git remote add origin "$repo_url"
    
    # Rename branch to main
    echo -e "${BLUE}🌿 Renaming branch to main...${NC}"
    git branch -M main
    
    # Push to GitHub
    echo -e "${BLUE}⬆️ Pushing to GitHub...${NC}"
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ Successfully deployed to GitHub!${NC}"
        echo -e "${GREEN}Repository: $repo_url${NC}"
    else
        echo -e "${YELLOW}⚠️ Push failed. Please check your credentials and try again.${NC}"
    fi
fi

echo -e "${GREEN}✅ Deployment setup complete!${NC}"
echo "================================================"
echo "Next steps:"
echo "1. Visit your GitHub repository"
echo "2. Configure repository settings"
echo "3. Enable GitHub Actions for CI/CD"
echo "4. Share repository with collaborators"
