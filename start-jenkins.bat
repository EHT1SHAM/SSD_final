@echo off
echo 🚀 Jenkins Docker Setup Script
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker Desktop first:
    echo 📦 Download from: https://www.docker.com/products/docker-desktop/
    echo.
    pause
    exit /b 1
)

echo ✅ Docker is available

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running. Please start Docker Desktop
    pause
    exit /b 1
)

echo ✅ Docker is running

REM Create Jenkins directories
if not exist "jenkins\data" mkdir jenkins\data
if not exist "jenkins\logs" mkdir jenkins\logs

echo 🏗️  Starting Jenkins with Docker...
docker-compose -f jenkins\docker-compose-jenkins.yml up -d

echo ⏳ Waiting for Jenkins to start (30 seconds)...
timeout /t 30 /nobreak >nul

echo.
echo 🎉 Jenkins is starting up!
echo.
echo 📱 Access Jenkins at: http://localhost:8080
echo.
echo 🔑 Getting initial admin password:
docker exec jenkins-master cat /var/jenkins_home/secrets/initialAdminPassword

echo.
echo ✅ Setup completed! Next steps:
echo 1. Open http://localhost:8080 in your browser
echo 2. Use the password shown above
echo 3. Install suggested plugins
echo 4. Create your first pipeline job
echo.
pause