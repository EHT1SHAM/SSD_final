#!/bin/bash

# Jenkins Setup Script
# This script sets up Jenkins with Docker

set -e

echo "🏗️  Setting up Jenkins with Docker..."

# Create Jenkins directories
mkdir -p jenkins/data
mkdir -p jenkins/logs

# Set proper permissions
sudo chown -R 1000:1000 jenkins/

# Start Jenkins
echo "🚀 Starting Jenkins..."
docker-compose -f jenkins/docker-compose-jenkins.yml up -d

echo "⏳ Waiting for Jenkins to start..."
sleep 30

# Get initial admin password
echo "🔑 Jenkins Initial Admin Password:"
docker exec jenkins-master cat /var/jenkins_home/secrets/initialAdminPassword

echo "✅ Jenkins setup completed!"
echo "📱 Access Jenkins at: http://localhost:8080"
echo "👤 Default credentials: admin / admin123"
echo ""
echo "Next steps:"
echo "1. Access Jenkins at http://localhost:8080"
echo "2. Install suggested plugins"
echo "3. Create your first pipeline job"
echo "4. Point it to your Git repository"
echo "5. Use the Jenkinsfile in the project root"