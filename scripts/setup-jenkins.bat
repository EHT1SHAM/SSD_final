@echo off
REM Jenkins Setup Script for Windows
REM This script sets up Jenkins with Docker

echo 🏗️  Setting up Jenkins with Docker...

REM Create Jenkins directories
if not exist "jenkins\data" mkdir jenkins\data
if not exist "jenkins\logs" mkdir jenkins\logs

REM Start Jenkins
echo 🚀 Starting Jenkins...
docker-compose -f jenkins\docker-compose-jenkins.yml up -d

if %errorlevel% neq 0 (
    echo ❌ Failed to start Jenkins
    exit /b 1
)

echo ⏳ Waiting for Jenkins to start...
timeout /t 30 /nobreak >nul

REM Get initial admin password
echo 🔑 Jenkins Initial Admin Password:
docker exec jenkins-master cat /var/jenkins_home/secrets/initialAdminPassword

echo ✅ Jenkins setup completed!
echo 📱 Access Jenkins at: http://localhost:8080
echo 👤 Default credentials: admin / admin123
echo.
echo Next steps:
echo 1. Access Jenkins at http://localhost:8080
echo 2. Install suggested plugins
echo 3. Create your first pipeline job
echo 4. Point it to your Git repository
echo 5. Use the Jenkinsfile in the project root