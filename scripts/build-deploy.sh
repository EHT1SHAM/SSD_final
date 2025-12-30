#!/bin/bash

# Build and Deploy Script for Library Management System
# Usage: ./scripts/build-deploy.sh [environment]
# Environment options: dev, staging, prod

set -e

ENVIRONMENT=${1:-dev}
APP_NAME="library-management-system"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

echo "🚀 Building and deploying Library Management System - Environment: $ENVIRONMENT"

# Function to check if Docker is running
check_docker() {
    if ! docker info >/dev/null 2>&1; then
        echo "❌ Docker is not running. Please start Docker and try again."
        exit 1
    fi
    echo "✅ Docker is running"
}

# Function to run tests
run_tests() {
    echo "🧪 Running tests..."
    python -m pytest -v --tb=short
    if [ $? -eq 0 ]; then
        echo "✅ All tests passed"
    else
        echo "❌ Tests failed. Aborting deployment."
        exit 1
    fi
}

# Function to build Docker image
build_image() {
    echo "🏗️  Building Docker image..."
    docker build -t $APP_NAME:$TIMESTAMP .
    docker tag $APP_NAME:$TIMESTAMP $APP_NAME:latest
    echo "✅ Docker image built successfully"
}

# Function to deploy to different environments
deploy() {
    case $ENVIRONMENT in
        "dev")
            echo "🏃 Deploying to development..."
            docker-compose up -d --build
            ;;
        "staging")
            echo "🏃 Deploying to staging..."
            docker-compose -f docker-compose.staging.yml up -d --build
            ;;
        "prod")
            echo "🏃 Deploying to production..."
            read -p "Are you sure you want to deploy to production? (y/N): " -n 1 -r
            echo
            if [[ $REPLY =~ ^[Yy]$ ]]; then
                docker-compose -f docker-compose.prod.yml up -d --build
            else
                echo "❌ Production deployment cancelled"
                exit 1
            fi
            ;;
        *)
            echo "❌ Invalid environment. Use: dev, staging, or prod"
            exit 1
            ;;
    esac
}

# Function to check deployment health
check_health() {
    echo "🔍 Checking application health..."
    sleep 10
    
    case $ENVIRONMENT in
        "dev")
            PORT=5000
            ;;
        "staging")
            PORT=5001
            ;;
        "prod")
            PORT=80
            ;;
    esac
    
    if curl -f http://localhost:$PORT/ >/dev/null 2>&1; then
        echo "✅ Application is healthy and running on port $PORT"
    else
        echo "❌ Application health check failed"
        docker-compose logs
        exit 1
    fi
}

# Main execution
main() {
    check_docker
    
    if [ "$ENVIRONMENT" != "prod" ]; then
        run_tests
    fi
    
    build_image
    deploy
    check_health
    
    echo "🎉 Deployment completed successfully!"
    echo "📱 Access your application at: http://localhost:$([ "$ENVIRONMENT" = "staging" ] && echo "5001" || ([ "$ENVIRONMENT" = "prod" ] && echo "80" || echo "5000"))"
}

# Execute main function
main