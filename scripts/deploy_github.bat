@echo off
REM GitHub deployment script for Windows
REM Road Crack Detection System

echo.
echo ======================================================
echo  Road Crack Detection - GitHub Deployment (Windows)
echo ======================================================
echo.

REM Check if git is installed
where git >nul 2>nul
if errorlevel 1 (
    echo [WARNING] Git is not installed or not in PATH
    echo.
    echo Please install Git from: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

REM Initialize git repository
echo [INFO] Initializing Git repository...
git init

REM Add all files
echo [INFO] Adding files to staging...
git add .

REM Configure git
git config user.email "you@example.com"
git config user.name "Your Name"

REM Initial commit
echo [INFO] Creating initial commit...
git commit -m "Initial commit: Road Crack Detection System"

REM Ask for repository URL
echo.
echo [INPUT] GitHub Repository Setup
echo.
set /p repo_url="Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): "

if "%repo_url%"=="" (
    echo [WARNING] No repository URL provided. Skipping remote setup.
    echo.
    echo To push later, run these commands:
    echo   git remote add origin ^<repo_url^>
    echo   git branch -M main
    echo   git push -u origin main
    echo.
    pause
    exit /b 0
)

REM Add remote
echo [INFO] Adding remote repository...
git remote add origin %repo_url%

REM Rename branch to main
echo [INFO] Renaming branch to main...
git branch -M main

REM Push to GitHub
echo [INFO] Pushing to GitHub...
git push -u origin main

if errorlevel 0 (
    echo.
    echo [SUCCESS] Successfully deployed to GitHub!
    echo Repository: %repo_url%
) else (
    echo.
    echo [ERROR] Push failed. Please check your credentials and try again.
    echo You may need to set up GitHub authentication first.
)

echo.
echo ======================================================
echo  Next steps:
echo  1. Visit your GitHub repository
echo  2. Configure repository settings
echo  3. Enable GitHub Actions for CI/CD
echo  4. Share repository with collaborators
echo ======================================================
echo.
pause
