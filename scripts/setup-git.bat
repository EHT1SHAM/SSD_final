@echo off
REM Git Setup and Push Script for Windows
REM This script initializes git repository and pushes to remote

setlocal enabledelayedexpansion

REM Configuration
set /p GITHUB_USER=Enter your GitHub username: 
set /p REPO_NAME=Enter repository name (default: library-management-system): 
if "%REPO_NAME%"=="" set REPO_NAME=library-management-system

echo 🚀 Setting up Git repository...

REM Initialize git if not already initialized
if not exist ".git" (
    git init
    if %errorlevel% neq 0 (
        echo ❌ Failed to initialize git repository. Make sure Git is installed.
        pause
        exit /b 1
    )
    echo ✅ Git repository initialized
) else (
    echo ✅ Git repository already exists
)

REM Configure git if not configured
for /f "tokens=*" %%i in ('git config --get user.name 2^>nul') do set USER_NAME_CHECK=%%i
if "!USER_NAME_CHECK!"=="" (
    set /p USER_NAME=Enter your name for git commits: 
    git config user.name "!USER_NAME!"
)

for /f "tokens=*" %%i in ('git config --get user.email 2^>nul') do set USER_EMAIL_CHECK=%%i
if "!USER_EMAIL_CHECK!"=="" (
    set /p USER_EMAIL=Enter your email for git commits: 
    git config user.email "!USER_EMAIL!"
)

REM Add all files
git add .

REM Commit changes
git commit -m "Initial commit: Flask Library Management System with Docker and Jenkins CI/CD"
if %errorlevel% neq 0 (
    echo ⚠️  Nothing new to commit or commit failed
)

REM Add remote origin
git remote remove origin >nul 2>&1
set REMOTE_URL=https://github.com/!GITHUB_USER!/!REPO_NAME!.git
git remote add origin !REMOTE_URL!

echo 📡 Remote repository set to: !REMOTE_URL!
echo.
echo Next steps:
echo 1. Create repository '!REPO_NAME!' on GitHub
echo 2. Run: git push -u origin main
echo 3. Set up GitHub Actions (optional)
echo 4. Configure Jenkins webhook to your repository

echo ✅ Git setup completed!
pause

endlocal