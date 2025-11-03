#!/bin/bash

# Script to set up GitHub repository for SensorShare3
# This script will help you create and push to GitHub

echo "🚀 Setting up GitHub repository for SensorShare3..."
echo ""

# Check if GitHub CLI is installed
if ! command -v gh &> /dev/null; then
    echo "❌ GitHub CLI (gh) is not installed."
    echo "   Please install it first or follow the manual instructions below."
    exit 1
fi

# Check if authenticated
if ! gh auth status &> /dev/null; then
    echo "🔐 You need to authenticate with GitHub first."
    echo "   Running: gh auth login"
    echo ""
    gh auth login
    echo ""
fi

# Create the repository
echo "📦 Creating GitHub repository 'SensorShare3'..."
gh repo create SensorShare3 --public --source=. --remote=origin --push

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Repository created and code pushed successfully!"
    echo "🌐 Your repository is available at: https://github.com/$(gh api user --jq .login)/SensorShare3"
else
    echo ""
    echo "⚠️  Repository might already exist or there was an error."
    echo "   You can manually push with: git push -u origin master"
fi

