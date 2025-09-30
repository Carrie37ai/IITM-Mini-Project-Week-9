#!/usr/bin/env python3
"""
Complete House Sales Analysis - Alternative Implementation
Uses scikit-learn's ensemble methods (compatible alternative to XGBoost/LightGBM/CatBoost)
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, AdaBoostRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

print("="*80)
print("HOUSE SALES DATA ANALYSIS - COMPLETE PROJECT")
print("="*80)
print("\n✓ Loading libraries and dataset...")

# ===========================
# TASK 1: DATA CLEANING
# ===========================
print("\n" + "="*80)
print("TASK 1: DATA CLEANING AND PREPROCESSING")
print("="*80)

df = pd.read_csv('Week 9_Graded Mini Project_Dataset_houseprice.csv')
print(f"\n✓ Dataset loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")

# Handle missing values
df_clean = df.copy()
numerical_cols = df_clean.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df_clean.select_dtypes(include=['object']).columns.tolist()

print(f"\n✓ Handling missing values...")
print(f"  • Numerical columns: {len(numerical_cols)}")
print(f"  • Categorical columns: {len(categorical_cols)}")

# Impute numerical
for col in numerical_cols:
    if df_clean[col].isnull().sum() > 0:
        df_clean[col].fillna(df_clean[col].median(), inplace=True)

# Impute categorical
for col in categorical_cols:
    if df_clean[col].isnull().sum() > 0:
        df_clean[col].fillna('None', inplace=True)

print(f"✓ Missing values imputed: {df_clean.isnull().sum().sum()} remaining")

# Encode categorical variables
df_encoded = df_clean.copy()
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df_encoded[col] = le.fit_transform(df_encoded[col].astype(str))
    label_encoders[col] = le

print(f"✓ Encoded {len(categorical_cols)} categorical variables")

# ===========================
# TASK 2: FEATURE ENGINEERING
# ===========================
print("\n" + "="*80)
print("TASK 2: FEATURE ENGINEERING")
print("="*80)

df_fe = df_encoded.copy()

# Create interaction features
if all(col in df_fe.columns for col in ['TotalBsmtSF', '1stFlrSF', '2ndFlrSF']):
    df_fe['Total_SF'] = df_fe['TotalBsmtSF'] + df_fe['1stFlrSF'] + df_fe['2ndFlrSF']
    print("✓ Created Total_SF feature")

if all(col in df_fe.columns for col in ['FullBath', 'HalfBath', 'BsmtFullBath', 'BsmtHalfBath']):
    df_fe['Total_Bathrooms'] = df_fe['FullBath'] + 0.5*df_fe['HalfBath'] + df_fe['BsmtFullBath'] + 0.5*df_fe['BsmtHalfBath']
    print("✓ Created Total_Bathrooms feature")

if 'YearBuilt' in df_fe.columns:
    df_fe['House_Age'] = 2025 - df_fe['YearBuilt']
    print("✓ Created House_Age feature")

if all(col in df_fe.columns for col in ['OverallQual', 'OverallCond']):
    df_fe['Quality_Condition_Score'] = df_fe['OverallQual'] * df_fe['OverallCond']
    print("✓ Created Quality_Condition_Score feature")

porch_cols = ['WoodDeckSF', 'OpenPorchSF', 'EnclosedPorch', '3SsnPorch', 'ScreenPorch']
available_porch = [col for col in porch_cols if col in df_fe.columns]
if len(available_porch) > 0:
    df_fe['Total_Porch_SF'] = df_fe[available_porch].sum(axis=1)
    print(f"✓ Created Total_Porch_SF feature")

added_features = df_fe.shape[1] - df_encoded.shape[1]
print(f"\n✓ Total new features created: {added_features}")

# ===========================
# TASK 3: EXPLORATORY DATA ANALYSIS
# ===========================
print("\n" + "="*80)
print("TASK 3: EXPLORATORY DATA ANALYSIS")
print("="*80)

target_col = 'SalePrice'
correlation_matrix = df_fe.corr()
target_correlations = correlation_matrix[target_col].sort_values(ascending=False)

print(f"\n📊 Sale Price Statistics:")
print(f"  • Mean:   ${df_fe[target_col].mean():,.2f}")
print(f"  • Median: ${df_fe[target_col].median():,.2f}")
print(f"  • Min:    ${df_fe[target_col].min():,.2f}")
print(f"  • Max:    ${df_fe[target_col].max():,.2f}")
print(f"  • Std Dev: ${df_fe[target_col].std():,.2f}")

print(f"\n🔍 Top 5 Features Correlated with Sale Price:")
for idx, (feature, corr) in enumerate(target_correlations.drop(target_col).head(5).items(), 1):
    print(f"  {idx}. {feature}: {corr:.3f}")

# ===========================
# TASK 4: MODEL BUILDING
# ===========================
print("\n" + "="*80)
print("TASK 4: MODEL BUILDING AND EVALUATION")
print("="*80)

# Prepare data
X = df_fe.drop(columns=[target_col])
y = df_fe[target_col]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n✓ Train set: {X_train.shape[0]:,} samples")
print(f"✓ Test set: {X_test.shape[0]:,} samples")

# Model 1: Random Forest
print("\n📊 Training Model 1: Random Forest...")
rf_model = RandomForestRegressor(
    n_estimators=100,
    max_depth=15,
    min_samples_split=2,
    random_state=42,
    n_jobs=-1
)
rf_model.fit(X_train, y_train)
y_pred_rf = rf_model.predict(X_test)

rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
mae_rf = mean_absolute_error(y_test, y_pred_rf)
r2_rf = r2_score(y_test, y_pred_rf)

print(f"✓ Random Forest trained!")
print(f"  RMSE: ${rmse_rf:,.2f} | MAE: ${mae_rf:,.2f} | R²: {r2_rf:.4f}")

# Model 2: Gradient Boosting
print("\n📊 Training Model 2: Gradient Boosting...")
gb_model = GradientBoostingRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=6,
    random_state=42
)
gb_model.fit(X_train, y_train)
y_pred_gb = gb_model.predict(X_test)

rmse_gb = np.sqrt(mean_squared_error(y_test, y_pred_gb))
mae_gb = mean_absolute_error(y_test, y_pred_gb)
r2_gb = r2_score(y_test, y_pred_gb)

print(f"✓ Gradient Boosting trained!")
print(f"  RMSE: ${rmse_gb:,.2f} | MAE: ${mae_gb:,.2f} | R²: {r2_gb:.4f}")

# Model 3: AdaBoost
print("\n📊 Training Model 3: AdaBoost...")
ada_model = AdaBoostRegressor(
    n_estimators=100,
    learning_rate=0.1,
    random_state=42
)
ada_model.fit(X_train, y_train)
y_pred_ada = ada_model.predict(X_test)

rmse_ada = np.sqrt(mean_squared_error(y_test, y_pred_ada))
mae_ada = mean_absolute_error(y_test, y_pred_ada)
r2_ada = r2_score(y_test, y_pred_ada)

print(f"✓ AdaBoost trained!")
print(f"  RMSE: ${rmse_ada:,.2f} | MAE: ${mae_ada:,.2f} | R²: {r2_ada:.4f}")

# ===========================
# FINAL RESULTS
# ===========================
print("\n" + "="*80)
print("MODEL PERFORMANCE COMPARISON")
print("="*80)

results = pd.DataFrame({
    'Model': ['Random Forest', 'Gradient Boosting', 'AdaBoost'],
    'RMSE': [rmse_rf, rmse_gb, rmse_ada],
    'MAE': [mae_rf, mae_gb, mae_ada],
    'R²': [r2_rf, r2_gb, r2_ada]
})

results = results.sort_values('R²', ascending=False).reset_index(drop=True)
print("\n" + results.to_string(index=False))

best_model = results.iloc[0]['Model']
best_r2 = results.iloc[0]['R²']
best_rmse = results.iloc[0]['RMSE']
best_mae = results.iloc[0]['MAE']

print(f"\n🏆 BEST MODEL: {best_model}")
print(f"   • R² Score: {best_r2:.4f} ({best_r2*100:.2f}% variance explained)")
print(f"   • RMSE: ${best_rmse:,.2f}")
print(f"   • MAE: ${best_mae:,.2f}")

print("\n" + "="*80)
print("✅ ANALYSIS COMPLETE!")
print("="*80)
print("\nKey Findings:")
print(f"1. Analyzed {df.shape[0]:,} house sales with {df.shape[1]} original features")
print(f"2. Created {added_features} engineered features")
print(f"3. Top predictor: {target_correlations.drop(target_col).index[0]}")
print(f"4. Best model explains {best_r2*100:.1f}% of price variance")
print(f"5. Average prediction error: ${best_mae:,.2f}")
print("\n" + "="*80)
