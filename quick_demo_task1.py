#!/usr/bin/env python3
"""
Quick Demo - Task 1: Data Cleaning and Preprocessing
This demonstrates the first part of the analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("="*80)
print("HOUSE SALES DATA ANALYSIS - TASK 1 DEMO")
print("="*80)
print()

# Load dataset
print("📂 Loading dataset...")
df = pd.read_csv('Week 9_Graded Mini Project_Dataset_houseprice.csv')

print(f"✓ Dataset loaded successfully!")
print(f"\n📊 Dataset Shape: {df.shape}")
print(f"   • Rows: {df.shape[0]:,}")
print(f"   • Columns: {df.shape[1]}")

# Missing values analysis
print("\n" + "="*80)
print("MISSING VALUES ANALYSIS")
print("="*80)

missing_values = df.isnull().sum()
missing_percentage = (df.isnull().sum() / len(df)) * 100

missing_summary = pd.DataFrame({
    'Column': df.columns,
    'Missing_Count': missing_values.values,
    'Missing_Percentage': missing_percentage.values
})

missing_summary = missing_summary[missing_summary['Missing_Count'] > 0].sort_values(
    by='Missing_Percentage', ascending=False
).reset_index(drop=True)

print(f"\nTotal columns with missing values: {len(missing_summary)}")
print(f"Total missing entries: {missing_values.sum():,}\n")

if len(missing_summary) > 0:
    print("Top 10 columns with missing values:")
    print(missing_summary.head(10).to_string(index=False))

# Basic statistics
print("\n" + "="*80)
print("SALE PRICE STATISTICS")
print("="*80)

if 'SalePrice' in df.columns:
    print(f"\n💰 Sale Price Analysis:")
    print(f"   • Mean:   ${df['SalePrice'].mean():,.2f}")
    print(f"   • Median: ${df['SalePrice'].median():,.2f}")
    print(f"   • Min:    ${df['SalePrice'].min():,.2f}")
    print(f"   • Max:    ${df['SalePrice'].max():,.2f}")
    print(f"   • Std Dev: ${df['SalePrice'].std():,.2f}")

# Feature types
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

print("\n" + "="*80)
print("FEATURE TYPES")
print("="*80)
print(f"\n✓ Numerical features: {len(numerical_cols)}")
print(f"✓ Categorical features: {len(categorical_cols)}")

# Sample of numerical features
print(f"\nSample numerical features (first 5):")
for col in numerical_cols[:5]:
    print(f"   • {col}")

# Sample of categorical features
print(f"\nSample categorical features (first 5):")
for col in categorical_cols[:5]:
    print(f"   • {col}")

print("\n" + "="*80)
print("✅ TASK 1 PREVIEW COMPLETE!")
print("="*80)
print("\nThis is a preview of Task 1. The full notebook includes:")
print("  • Complete data cleaning and imputation")
print("  • Outlier detection and handling")
print("  • Feature engineering (10+ new features)")
print("  • Comprehensive EDA with visualizations")
print("  • 3 ensemble models (XGBoost, LightGBM, CatBoost)")
print("  • Model comparison and evaluation")
print("\nTo run the full analysis, open: house_sales_analysis.ipynb")
print("="*80)
