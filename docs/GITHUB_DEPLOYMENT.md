# GitHub Deployment Guide

Complete guide for deploying Road Crack Detection to GitHub.

## Prerequisites

1. **GitHub Account**: Create at https://github.com
2. **Git**: Download and install from https://git-scm.com/download
3. **SSH Key or Personal Access Token** (recommended)

## Option 1: Using the Deployment Script

### Windows
```cmd
cd scripts
deploy_github.bat
```

### macOS/Linux
```bash
cd scripts
bash deploy_github.sh
```

## Option 2: Manual Deployment

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Fill in repository details:
   - **Repository name**: `road-crack-detection`
   - **Description**: `Automated road crack detection using YOLOv8`
   - **Public**: Yes (for sharing)
   - Do NOT initialize with README, .gitignore, or license
3. Click "Create repository"

### Step 2: Setup Git Locally

```bash
# Navigate to project
cd road-crack-detection

# Initialize git
git init

# Add all files
git add .

# Configure git (first time only)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Create initial commit
git commit -m "Initial commit: Road Crack Detection System"
```

### Step 3: Add Remote and Push

```bash
# Add remote repository (replace with your URL)
git remote add origin https://github.com/username/road-crack-detection.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 4: Authentication (if needed)

**HTTPS with Personal Access Token:**
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Click "Generate new token"
3. Grant `repo` scope
4. Copy the token
5. Use token as password when prompted

**SSH Key (recommended):**
1. Generate SSH key:
   ```bash
   ssh-keygen -t ed25519 -C "your.email@example.com"
   ```
2. Add to GitHub Settings → SSH and GPG keys
3. Change repository remote:
   ```bash
   git remote set-url origin git@github.com:username/road-crack-detection.git
   ```

## After Deployment

### 1. Configure Repository Settings

1. Go to repository Settings
2. Set default branch to `main`
3. Enable branch protection rules
4. Configure collaborators

### 2. Add README Badge (Optional)

Add to README.md:
```markdown
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub last commit](https://img.shields.io/github/last-commit/username/road-crack-detection.svg)](https://github.com/username/road-crack-detection/commits)
```

### 3. Enable GitHub Pages (Optional)

To host documentation:
1. Settings → Pages
2. Select `main` branch
3. Select `/docs` folder
4. Save

Documentation will be available at: `https://username.github.io/road-crack-detection/`

### 4. Setup GitHub Actions (CI/CD)

Create `.github/workflows/tests.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest tests/
```

### 5. Add Topics (Tags)

On GitHub repository page:
1. Click "Add topics"
2. Add relevant topics:
   - `yolo`
   - `computer-vision`
   - `crack-detection`
   - `esp32`
   - `autonomous-vehicle`

### 6. Add Collaborators

Settings → Collaborators → Add people

## Common Commands

```bash
# Check status
git status

# View commits
git log --oneline

# Create new branch
git checkout -b feature/new-feature

# Stage and commit changes
git add .
git commit -m "Description of changes"

# Push changes
git push origin main

# Pull latest changes
git pull origin main

# Undo last commit (before push)
git reset --soft HEAD~1

# View remote
git remote -v
```

## Troubleshooting

### Authentication Failed

```bash
# Try with SSH
git remote set-url origin git@github.com:username/repo.git

# Or cache credentials (HTTPS)
git config --global credential.helper store
```

### Merge Conflicts

```bash
# Check conflicts
git status

# Edit conflicted files
# Then:
git add .
git commit -m "Resolve conflicts"
git push origin main
```

### Large Files

Add to `.gitignore`:
```
models/
*.mp4
output/
logs/
```

Use Git LFS for large files:
```bash
git lfs install
git lfs track "*.pt"
git add .gitattributes
```

### Branch Issues

```bash
# List branches
git branch -a

# Delete local branch
git branch -d branch-name

# Delete remote branch
git push origin --delete branch-name
```

## GitHub Repository Tips

1. **Write good commit messages**: Use present tense, be descriptive
2. **Keep commits focused**: One feature per commit
3. **Update documentation**: Keep README and docs current
4. **Tag releases**: Use semantic versioning
5. **Review pull requests**: Before merging to main

## Sharing Repository

Share link:
```
https://github.com/username/road-crack-detection
```

Clone command:
```bash
git clone https://github.com/username/road-crack-detection.git
```

## Next Steps

1. ✅ Deploy to GitHub
2. 📝 Update repository description and topics
3. 🔔 Configure branch protection rules
4. ✨ Setup GitHub Actions for CI/CD
5. 📚 Publish documentation
6. 🤝 Invite collaborators
7. 🏷️ Create first release

## Resources

- [GitHub Docs](https://docs.github.com)
- [Git Cheat Sheet](https://github.github.com/training-kit/downloads/github-git-cheat-sheet.pdf)
- [GitHub Actions](https://github.com/features/actions)
- [Semantic Versioning](https://semver.org/)

---

Last Updated: 2024
