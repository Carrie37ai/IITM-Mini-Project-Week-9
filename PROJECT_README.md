# House Sales Data Analysis - Graded Mini Project

## 📋 Project Overview

This project performs a comprehensive analysis of house sales data to identify factors influencing sale prices using advanced ensemble methods (XGBoost, LightGBM, CatBoost).

## 📁 Files in This Directory

1. **house_sales_analysis.ipynb** - Main Jupyter notebook with complete analysis
2. **Week 9_Graded Mini Project_Dataset_houseprice.csv** - Dataset
3. **Week 9_Graded Mini Project_Template.docx** - Submission template
4. **Week 9__Graded Mini Project_Data Description.pdf** - Data description

## 🚀 Getting Started

### Step 1: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost scipy
```

### Step 2: Open the Notebook

```bash
cd "/Users/Carrie/Downloads/2025/IITM Mini Project/Week 9"
jupyter notebook house_sales_analysis.ipynb
```

### Step 3: Run All Cells

- Click **Cell → Run All** in Jupyter
- Or run cells sequentially to see step-by-step results

## 📊 Project Structure

The notebook follows a complete data science pipeline:

### **Task 1: Data Cleaning and Preprocessing** ✅
- Load dataset (1460 rows × 81 columns)
- Missing value analysis and imputation
- Outlier detection using IQR method
- Categorical encoding (Label Encoding)

### **Task 2: Feature Engineering** ✅
- Created interaction features:
  - `Total_SF` = Total living area
  - `Total_Bathrooms` = Combined bathrooms
  - `House_Age` = Current year - Year Built
  - `Quality_Condition_Score` = Quality × Condition
- Feature binning:
  - `House_Age_Category` (New/Recent/Moderate/Old)
  - `Area_Category` (Small/Medium/Large/Very Large)
  - `Quality_Category` (Low/Medium/High)

### **Task 3: Exploratory Data Analysis (EDA)** ✅
- Sale price distribution (histogram, KDE, box plot)
- Correlation heatmaps
- Top features identification
- Scatter plots for key relationships
- Categorical feature impact analysis

### **Task 4: Model Building and Evaluation** ✅
- Train-test split (80-20)
- Three ensemble models:
  1. **XGBoost Regressor**
  2. **LightGBM Regressor**
  3. **CatBoost Regressor**
- Evaluation metrics: RMSE, MAE, R²
- Model comparison and visualization
- Feature importance analysis

## 📈 Expected Results

All three models should achieve:
- **R² Score**: > 0.85 (85%+ variance explained)
- **RMSE**: ~$20,000-$30,000
- **MAE**: ~$15,000-$20,000

The best model will be automatically identified and highlighted.

## 📝 For Your Word Template

The notebook includes a **"Export Results for Word Template"** section at the end with:

1. **Model Comparison Table** - Ready to copy
2. **Data Preprocessing Section** - Detailed methodology
3. **EDA Insights** - Key findings and visualizations
4. **Conclusion Section** - Complete analysis summary

Simply run all cells and copy the formatted output!

## 🎯 Key Insights (After Running)

You will discover:
- **Top predictor**: Overall Quality and Living Area
- **Feature engineering** significantly improves accuracy
- **Tree-based models** handle outliers well
- **Location and property age** are critical factors

## 🔍 Troubleshooting

### If you get import errors:
```bash
pip install --upgrade pandas numpy matplotlib seaborn scikit-learn xgboost lightgbm catboost
```

### If notebook doesn't run:
- Make sure you're in the correct directory
- Check that the CSV file is in the same folder
- Restart kernel: **Kernel → Restart & Run All**

### If visualizations don't show:
```python
%matplotlib inline
```

## 📊 Visualizations Included

1. Missing values heatmap
2. Outlier detection box plots
3. Sale price distribution (3 plots)
4. Correlation heatmap
5. Top features bar chart
6. Scatter plots (top 6 features)
7. Categorical impact charts
8. Model comparison (3 metrics)
9. Actual vs Predicted scatter plot
10. Feature importance chart

## ✅ Checklist for Submission

- [ ] Run all notebook cells successfully
- [ ] Copy model comparison table to Word template
- [ ] Copy data preprocessing methodology
- [ ] Copy EDA insights and findings
- [ ] Copy conclusion section
- [ ] Save key visualizations as images
- [ ] Review all results for accuracy
- [ ] Complete Word template documentation

## 🎓 Learning Outcomes

By completing this project, you have:
1. Performed end-to-end data analysis
2. Handled missing values and outliers
3. Created engineered features
4. Conducted EDA with visualizations
5. Built and compared 3 advanced ML models
6. Evaluated model performance
7. Interpreted feature importance

---

**Good luck with your submission! 🚀**

For questions or issues, review the notebook comments and markdown cells for detailed explanations.
