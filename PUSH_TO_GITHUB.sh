#!/bin/bash

echo "=========================================================================="
echo "  PUSH TO GITHUB - IITM Mini Project Week 9"
echo "=========================================================================="
echo ""
echo "Repository: https://github.com/Carrie37ai/IITM-Mini-Project-Week-9"
echo "Account: Carrie37ai"
echo ""
echo "=========================================================================="
echo ""

# Navigate to project directory
cd "/Users/Carrie/Downloads/2025/IITM Mini Project/Week 9"

# Show what will be pushed
echo "Files ready to push (11 files):"
git ls-files
echo ""
echo "=========================================================================="
echo ""

# Method 1: Try direct push (will prompt for credentials)
echo "Attempting to push to GitHub..."
echo "If prompted, enter your GitHub credentials for Carrie37ai:"
echo ""

git push -u origin main 2>&1 | tee /tmp/git_push_output.txt

# Check if push was successful
if [ ${PIPESTATUS[0]} -eq 0 ]; then
    echo ""
    echo "=========================================================================="
    echo "✅ SUCCESS! Files pushed to GitHub"
    echo "=========================================================================="
    echo ""
    echo "View your repository at:"
    echo "https://github.com/Carrie37ai/IITM-Mini-Project-Week-9"
    echo ""
else
    echo ""
    echo "=========================================================================="
    echo "⚠️  Authentication Required"
    echo "=========================================================================="
    echo ""
    echo "Option 1: Push with Personal Access Token"
    echo "----------------------------------------"
    echo "1. Create token: https://github.com/settings/tokens"
    echo "2. Run this command (replace YOUR_TOKEN):"
    echo ""
    echo "   git push https://YOUR_TOKEN@github.com/Carrie37ai/IITM-Mini-Project-Week-9.git main"
    echo ""
    echo "Option 2: Use GitHub Desktop (EASIEST)"
    echo "---------------------------------------"
    echo "1. Download: https://desktop.github.com/"
    echo "2. Sign in as Carrie37ai"
    echo "3. Add this folder as repository"
    echo "4. Click 'Publish repository'"
    echo ""
    echo "Option 3: Upload Files Manually"
    echo "--------------------------------"
    echo "1. Go to: https://github.com/Carrie37ai/IITM-Mini-Project-Week-9"
    echo "2. Click 'uploading an existing file'"
    echo "3. Drag all files from this folder"
    echo "4. Commit changes"
    echo ""
fi
