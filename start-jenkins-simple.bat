@echo off
echo 🚀 Simple Jenkins Setup (No Docker Required)
echo.

REM Create jenkins directory
if not exist "jenkins-standalone" mkdir jenkins-standalone
cd jenkins-standalone

REM Check if Jenkins WAR exists
if not exist "jenkins.war" (
    echo 📦 Downloading Jenkins WAR file...
    curl -L -o jenkins.war https://get.jenkins.io/war-stable/latest/jenkins.war
    if %errorlevel% neq 0 (
        echo ❌ Failed to download Jenkins. Check internet connection.
        pause
        exit /b 1
    )
)

echo ✅ Jenkins WAR file ready

REM Check if Java is installed
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Java is not installed. Please install Java 11 or higher:
    echo 📦 Download from: https://www.oracle.com/java/technologies/downloads/
    pause
    exit /b 1
)

echo ✅ Java is available

echo 🏗️  Starting Jenkins...
echo 📱 Jenkins will be available at: http://localhost:8080
echo.
echo ⚠️  IMPORTANT: Keep this window open while using Jenkins
echo.

REM Start Jenkins
java -jar jenkins.war --httpPort=8080

pause