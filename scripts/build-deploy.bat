@echo off
REM Build and Deploy Script for Library Management System (Windows)
REM Usage: scripts\build-deploy.bat [environment]
REM Environment options: dev, staging, prod

setlocal enabledelayedexpansion

set ENVIRONMENT=%1
if "%ENVIRONMENT%"=="" set ENVIRONMENT=dev
set APP_NAME=library-management-system

echo 🚀 Building and deploying Library Management System - Environment: %ENVIRONMENT%

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running. Please start Docker and try again.
    exit /b 1
)
echo ✅ Docker is running

REM Run tests (except for production)
if not "%ENVIRONMENT%"=="prod" (
    echo 🧪 Running tests...
    python -m pytest -v --tb=short
    if %errorlevel% neq 0 (
        echo ❌ Tests failed. Aborting deployment.
        exit /b 1
    )
    echo ✅ All tests passed
)

REM Build Docker image
echo 🏗️  Building Docker image...
docker build -t %APP_NAME%:latest .
if %errorlevel% neq 0 (
    echo ❌ Docker build failed
    exit /b 1
)
echo ✅ Docker image built successfully

REM Deploy to different environments
if "%ENVIRONMENT%"=="dev" (
    echo 🏃 Deploying to development...
    docker-compose up -d --build
    set PORT=5000
) else if "%ENVIRONMENT%"=="staging" (
    echo 🏃 Deploying to staging...
    docker-compose -f docker-compose.staging.yml up -d --build
    set PORT=5001
) else if "%ENVIRONMENT%"=="prod" (
    echo 🏃 Deploying to production...
    set /p CONFIRM=Are you sure you want to deploy to production? (y/N): 
    if /i not "%CONFIRM%"=="y" (
        echo ❌ Production deployment cancelled
        exit /b 1
    )
    docker-compose -f docker-compose.prod.yml up -d --build
    set PORT=80
) else (
    echo ❌ Invalid environment. Use: dev, staging, or prod
    exit /b 1
)

REM Check deployment health
echo 🔍 Checking application health...
timeout /t 10 /nobreak >nul

curl -f http://localhost:%PORT%/ >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Application health check failed
    docker-compose logs
    exit /b 1
)

echo ✅ Application is healthy and running on port %PORT%
echo 🎉 Deployment completed successfully!
echo 📱 Access your application at: http://localhost:%PORT%

endlocal