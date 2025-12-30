#!/bin/bash

# Git Setup and Push Script
# This script initializes git repository and pushes to remote

set -e

# Configuration
read -p "Enter your GitHub username: " GITHUB_USER
read -p "Enter repository name (default: library-management-system): " REPO_NAME
REPO_NAME=${REPO_NAME:-library-management-system}

echo "🚀 Setting up Git repository..."

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

# Configure git if not configured
if [ -z "$(git config --get user.name)" ]; then
    read -p "Enter your name for git commits: " USER_NAME
    git config user.name "$USER_NAME"
fi

if [ -z "$(git config --get user.email)" ]; then
    read -p "Enter your email for git commits: " USER_EMAIL
    git config user.email "$USER_EMAIL"
fi

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Flask Library Management System with Docker and Jenkins CI/CD" || echo "Nothing new to commit"

# Add remote origin
REMOTE_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"
git remote remove origin 2>/dev/null || true
git remote add origin $REMOTE_URL

echo "📡 Remote repository set to: $REMOTE_URL"
echo ""
echo "Next steps:"
echo "1. Create repository '$REPO_NAME' on GitHub"
echo "2. Run: git push -u origin main"
echo "3. Set up GitHub Actions (optional)"
echo "4. Configure Jenkins webhook to your repository"

echo "✅ Git setup completed!"