#!/bin/bash

echo "=================================================="
echo "House Sales Analysis - Installing Requirements"
echo "=================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python first."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Install required packages
echo "Installing required packages..."
echo ""

pip3 install --upgrade pip

packages=(
    "pandas>=1.3.0"
    "numpy>=1.21.0"
    "matplotlib>=3.4.0"
    "seaborn>=0.11.0"
    "scikit-learn>=0.24.0"
    "xgboost>=1.4.0"
    "lightgbm>=3.2.0"
    "catboost>=0.26.0"
    "scipy>=1.7.0"
    "jupyter>=1.0.0"
)

for package in "${packages[@]}"; do
    echo "Installing $package..."
    pip3 install "$package" --quiet
done

echo ""
echo "=================================================="
echo "✅ Installation Complete!"
echo "=================================================="
echo ""
echo "To start the analysis:"
echo "1. cd \"/Users/Carrie/Downloads/2025/IITM Mini Project/Week 9\""
echo "2. jupyter notebook house_sales_analysis.ipynb"
echo ""
echo "Or run in JupyterLab:"
echo "2. jupyter lab house_sales_analysis.ipynb"
echo ""
echo "=================================================="
