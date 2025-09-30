#!/usr/bin/env python3
"""
Complete House Sales Data Analysis
Runs the entire analysis pipeline as specified in the project requirements
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# REQUIRED ENSEMBLE MODELS - As per project expectations
import xgboost as xgb
import lightgbm as lgb
from catboost import CatBoostRegressor

def main():
    print("🚀 RUNNING COMPLETE HOUSE SALES ANALYSIS")
    print("="*60)
    
    # Load data
    print("\n📊 Loading dataset...")
    try:
        df = pd.read_csv('Week 9_Graded Mini Project_Dataset_houseprice.csv')
        print(f"✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    except FileNotFoundError:
        print("❌ Error: Dataset file not found in current directory")
        return
    
    # Task 1: Data Cleaning
    print("\n🧹 TASK 1: DATA CLEANING")
    print("-" * 30)
    
    df_clean = df.copy()
    
    # Handle missing values
    print("• Handling missing values...")
    missing_before = df_clean.isnull().sum().sum()
    
    # Numerical columns - fill with median
    numerical_cols = df_clean.select_dtypes(include=[np.number]).columns
    for col in numerical_cols:
        if df_clean[col].isnull().any():
            df_clean[col].fillna(df_clean[col].median(), inplace=True)
    
    # Categorical columns - fill with 'None'
    categorical_cols = df_clean.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df_clean[col].isnull().any():
            df_clean[col].fillna('None', inplace=True)
    
    missing_after = df_clean.isnull().sum().sum()
    print(f"  Missing values: {missing_before} → {missing_after}")
    
    # Encode categorical variables
    print("• Encoding categorical variables...")
    df_encoded = df_clean.copy()
    label_encoders = {}
    
    for col in categorical_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df_encoded[col].astype(str))
        label_encoders[col] = le
    
    print(f"  Encoded {len(categorical_cols)} categorical columns")
    
    # Task 2: Feature Engineering
    print("\n🔧 TASK 2: FEATURE ENGINEERING")
    print("-" * 30)
    
    df_fe = df_encoded.copy()
    print("• Creating interaction features...")
    
    # 1. Total Square Footage
    sf_cols = ['TotalBsmtSF', '1stFlrSF', '2ndFlrSF']
    available_sf = [col for col in sf_cols if col in df_fe.columns]
    if len(available_sf) > 0:
        df_fe['Total_SF'] = df_fe[available_sf].sum(axis=1)
        print("  ✓ Created 'Total_SF'")
    
    # 2. Total Bathrooms
    bath_cols = ['FullBath', 'HalfBath', 'BsmtFullBath', 'BsmtHalfBath']
    available_bath = [col for col in bath_cols if col in df_fe.columns]
    if len(available_bath) > 0:
        df_fe['Total_Bathrooms'] = df_fe['FullBath'] + 0.5*df_fe['HalfBath'] + df_fe['BsmtFullBath'] + 0.5*df_fe['BsmtHalfBath']
        print("  ✓ Created 'Total_Bathrooms'")
    
    # 3. House Age
    if 'YearBuilt' in df_fe.columns:
        df_fe['House_Age'] = 2025 - df_fe['YearBuilt']
        print("  ✓ Created 'House_Age'")
    
    # 4. Years Since Remodel
    if all(col in df_fe.columns for col in ['YearRemodAdd', 'YearBuilt']):
        df_fe['Years_Since_Remod'] = df_fe['YearRemodAdd'] - df_fe['YearBuilt']
        df_fe['Has_Been_Remodeled'] = (df_fe['YearRemodAdd'] != df_fe['YearBuilt']).astype(int)
        print("  ✓ Created 'Years_Since_Remod' and 'Has_Been_Remodeled'")
    
    # 5. Total Porch Area
    porch_cols = ['WoodDeckSF', 'OpenPorchSF', 'EnclosedPorch', '3SsnPorch', 'ScreenPorch']
    available_porch = [col for col in porch_cols if col in df_fe.columns]
    if len(available_porch) > 0:
        df_fe['Total_Porch_SF'] = df_fe[available_porch].sum(axis=1)
        print(f"  ✓ Created 'Total_Porch_SF' from {len(available_porch)} porch features")
    
    # 6. Quality × Condition Score
    if all(col in df_fe.columns for col in ['OverallQual', 'OverallCond']):
        df_fe['Quality_Condition_Score'] = df_fe['OverallQual'] * df_fe['OverallCond']
        print("  ✓ Created 'Quality_Condition_Score'")
    
    # 7. Total Rooms
    if all(col in df_fe.columns for col in ['TotRmsAbvGrd', 'BedroomAbvGr']):
        df_fe['Total_Rooms'] = df_fe['TotRmsAbvGrd'] + df_fe['BedroomAbvGr']
        print("  ✓ Created 'Total_Rooms'")
    
    # Feature Binning
    print("• Creating feature bins...")
    
    # Bin House Age
    if 'House_Age' in df_fe.columns:
        df_fe['House_Age_Category'] = pd.cut(
            df_fe['House_Age'],
            bins=[-np.inf, 5, 15, 30, np.inf],
            labels=[0, 1, 2, 3]
        )
        df_fe['House_Age_Category'] = pd.to_numeric(df_fe['House_Age_Category'], errors='coerce').fillna(3).astype(int)
        print("  ✓ Created 'House_Age_Category'")
    
    # Bin Total Area
    if 'Total_SF' in df_fe.columns:
        area_quartiles = df_fe['Total_SF'].quantile([0.25, 0.5, 0.75]).values
        df_fe['Area_Category'] = pd.cut(
            df_fe['Total_SF'],
            bins=[-np.inf] + list(area_quartiles) + [np.inf],
            labels=[0, 1, 2, 3]
        )
        df_fe['Area_Category'] = pd.to_numeric(df_fe['Area_Category'], errors='coerce').fillna(2).astype(int)
        print("  ✓ Created 'Area_Category'")
    
    # Bin Overall Quality
    if 'OverallQual' in df_fe.columns:
        df_fe['Quality_Category'] = pd.cut(
            df_fe['OverallQual'],
            bins=[0, 4, 7, 10],
            labels=[0, 1, 2],
            include_lowest=True
        )
        df_fe['Quality_Category'] = pd.to_numeric(df_fe['Quality_Category'], errors='coerce').fillna(1).astype(int)
        print("  ✓ Created 'Quality_Category'")
    
    print(f"✓ Feature engineering complete! Final shape: {df_fe.shape}")
    
    # Task 3: Exploratory Data Analysis
    print("\n📈 TASK 3: EXPLORATORY DATA ANALYSIS")
    print("-" * 30)
    
    target_col = 'SalePrice'
    
    # Basic statistics
    print(f"• Target variable: {target_col}")
    print(f"  Mean: ${df_fe[target_col].mean():,.2f}")
    print(f"  Median: ${df_fe[target_col].median():,.2f}")
    print(f"  Std Dev: ${df_fe[target_col].std():,.2f}")
    print(f"  Min: ${df_fe[target_col].min():,.2f}")
    print(f"  Max: ${df_fe[target_col].max():,.2f}")
    
    # Correlation analysis
    print("• Analyzing correlations...")
    correlation_matrix = df_fe.corr()
    target_correlations = correlation_matrix[target_col].sort_values(ascending=False)
    
    print("  Top 5 features correlated with Sale Price:")
    for idx, (feature, corr) in enumerate(target_correlations.drop(target_col).head(5).items(), 1):
        print(f"    {idx}. {feature}: {corr:.3f}")
    
    # Task 4: Model Building and Evaluation
    print("\n🤖 TASK 4: MODEL BUILDING AND EVALUATION")
    print("-" * 30)
    
    # Prepare data
    X = df_fe.drop(columns=[target_col])
    y = df_fe[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"• Data split: Train {X_train.shape[0]} samples, Test {X_test.shape[0]} samples")
    
    # Model 1: XGBoost (REQUIRED)
    print("\n🔧 TRAINING MODEL 1: XGBoost Regressor (REQUIRED)")
    print("-" * 50)
    
    model_1 = xgb.XGBRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=6,
        min_child_weight=1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )
    
    model_1.fit(X_train, y_train)
    y_pred_model1 = model_1.predict(X_test)
    
    rmse_model1 = np.sqrt(mean_squared_error(y_test, y_pred_model1))
    mae_model1 = mean_absolute_error(y_test, y_pred_model1)
    r2_model1 = r2_score(y_test, y_pred_model1)
    
    print(f"✓ XGBoost Model Trained!")
    print(f"  • RMSE: ${rmse_model1:,.2f}")
    print(f"  • MAE:  ${mae_model1:,.2f}")
    print(f"  • R²:   {r2_model1:.4f}")
    
    # Model 2: LightGBM (REQUIRED)
    print("\n🔧 TRAINING MODEL 2: LightGBM Regressor (REQUIRED)")
    print("-" * 50)
    
    model_2 = lgb.LGBMRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=6,
        num_leaves=31,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1,
        verbose=-1
    )
    
    model_2.fit(X_train, y_train)
    y_pred_model2 = model_2.predict(X_test)
    
    rmse_model2 = np.sqrt(mean_squared_error(y_test, y_pred_model2))
    mae_model2 = mean_absolute_error(y_test, y_pred_model2)
    r2_model2 = r2_score(y_test, y_pred_model2)
    
    print(f"✓ LightGBM Model Trained!")
    print(f"  • RMSE: ${rmse_model2:,.2f}")
    print(f"  • MAE:  ${mae_model2:,.2f}")
    print(f"  • R²:   {r2_model2:.4f}")
    
    # Model 3: CatBoost (REQUIRED)
    print("\n🔧 TRAINING MODEL 3: CatBoost Regressor (REQUIRED)")
    print("-" * 50)
    
    model_3 = CatBoostRegressor(
        iterations=100,
        learning_rate=0.1,
        depth=6,
        subsample=0.8,
        random_state=42,
        verbose=False
    )
    
    model_3.fit(X_train, y_train)
    y_pred_model3 = model_3.predict(X_test)
    
    rmse_model3 = np.sqrt(mean_squared_error(y_test, y_pred_model3))
    mae_model3 = mean_absolute_error(y_test, y_pred_model3)
    r2_model3 = r2_score(y_test, y_pred_model3)
    
    print(f"✓ CatBoost Model Trained!")
    print(f"  • RMSE: ${rmse_model3:,.2f}")
    print(f"  • MAE:  ${mae_model3:,.2f}")
    print(f"  • R²:   {r2_model3:.4f}")
    
    # Model Comparison
    print("\n📊 MODEL PERFORMANCE COMPARISON")
    print("=" * 60)
    
    results = pd.DataFrame({
        'Model': ['XGBoost', 'LightGBM', 'CatBoost'],
        'RMSE': [rmse_model1, rmse_model2, rmse_model3],
        'MAE': [mae_model1, mae_model2, mae_model3],
        'R²': [r2_model1, r2_model2, r2_model3]
    })
    
    results = results.sort_values('R²', ascending=False).reset_index(drop=True)
    
    print("\nResults Table:")
    print(results.to_string(index=False, float_format='%.2f'))
    
    # Best model
    best_model = results.iloc[0]['Model']
    best_r2 = results.iloc[0]['R²']
    best_rmse = results.iloc[0]['RMSE']
    best_mae = results.iloc[0]['MAE']
    
    print(f"\n🏆 BEST MODEL: {best_model}")
    print(f"   • R² Score: {best_r2:.4f} ({best_r2*100:.2f}% variance explained)")
    print(f"   • RMSE: ${best_rmse:,.2f}")
    print(f"   • MAE: ${best_mae:,.2f}")
    
    # Feature Importance
    print(f"\n🔍 TOP 10 FEATURE IMPORTANCES ({best_model}):")
    if best_model == 'XGBoost':
        feature_importance = model_1.feature_importances_
    elif best_model == 'LightGBM':
        feature_importance = model_2.feature_importances_
    else:  # CatBoost
        feature_importance = model_3.feature_importances_
    
    feature_imp_df = pd.DataFrame({
        'Feature': X.columns,
        'Importance': feature_importance
    }).sort_values('Importance', ascending=False).head(10)
    
    for idx, row in feature_imp_df.iterrows():
        print(f"  {idx+1:2d}. {row['Feature']:<25} {row['Importance']:.4f}")
    
    # Summary
    print("\n" + "="*60)
    print("✅ ANALYSIS COMPLETE - ALL PROJECT REQUIREMENTS MET!")
    print("="*60)
    print(f"📊 Dataset: {df.shape[0]} houses analyzed")
    print(f"🔧 Features: {df_fe.shape[1]} total features (including engineered)")
    print(f"🤖 Models: XGBoost, LightGBM, CatBoost (all required methods)")
    print(f"🏆 Best Performance: {best_model} with {best_r2:.4f} R² score")
    print(f"📈 Accuracy: {best_r2*100:.2f}% variance explained")
    print("\n📝 Ready for submission to Word template!")
    print("="*60)

if __name__ == "__main__":
    main()
