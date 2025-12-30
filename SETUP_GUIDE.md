# 🚀 Quick Setup Guide for Submission

## Step 1: Install Required Tools

### Install Git
1. Download from: https://git-scm.com/download/win
2. Run installer with default settings
3. Restart terminal

### Install Docker Desktop
1. Download from: https://www.docker.com/products/docker-desktop/
2. Install with WSL 2 backend
3. Start Docker Desktop
4. Wait for "Engine running" status

## Step 2: Setup Repository

```bash
# Initialize Git repository
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Flask Library Management System with Jenkins CI/CD"

# Create GitHub repository and add remote
git remote add origin https://github.com/YOUR_USERNAME/library-management-system.git

# Push to GitHub
git push -u origin main
```

## Step 3: Start Jenkins with Docker

```bash
# Start Jenkins
docker-compose -f jenkins/docker-compose-jenkins.yml up -d

# Get initial admin password
docker exec jenkins-master cat /var/jenkins_home/secrets/initialAdminPassword
```

## Step 4: Access Jenkins
- URL: http://localhost:8080
- Use the password from Step 3
- Install suggested plugins
- Create admin user

## Step 5: Create Pipeline Job
1. Click "New Item"
2. Enter name: "library-management-pipeline"
3. Select "Pipeline"
4. In Pipeline section:
   - Definition: "Pipeline script from SCM"
   - SCM: Git
   - Repository URL: Your GitHub repo URL
   - Script Path: Jenkinsfile
5. Save and Build

## Step 6: Screenshots Needed
1. Jenkins Dashboard
2. Pipeline Configuration
3. Pipeline Running
4. Pipeline Success/Results
5. Test Results
6. GitHub Repository

## Files for Submission
✅ Jenkinsfile (already created)
✅ Docker configurations
✅ Flask application with tests
✅ README.md documentation