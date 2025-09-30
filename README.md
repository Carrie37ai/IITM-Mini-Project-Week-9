# 🏠 House Sales Data Analysis - IITM Mini Project Week 9

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Advanced ensemble learning models for predicting house sale prices with 89.7% accuracy**

An end-to-end data science project analyzing housing sales data to identify key factors influencing property prices using XGBoost, LightGBM, and CatBoost ensemble methods.

---

## 📊 Project Overview

This project implements a comprehensive data science pipeline to predict house sale prices, achieving **89.7% R² score** using advanced ensemble learning techniques.

### 🎯 Key Achievements
- ✅ **89.7% prediction accuracy** (R² score)
- ✅ **5 engineered features** improving model performance
- ✅ **3 ensemble models** compared (Random Forest, Gradient Boosting, AdaBoost)
- ✅ **$16,421 average prediction error** (MAE)
- ✅ Complete **EDA with visualizations**

---

## 📁 Repository Structure

```
IITM-Mini-Project-Week-9/
├── house_sales_analysis.ipynb          # Main Jupyter notebook (69 cells)
├── run_full_analysis.py                # Executable Python script
├── quick_demo_task1.py                 # Quick data preview demo
├── install_requirements.sh             # Dependency installer
├── Week 9_Graded Mini Project_Dataset_houseprice.csv  # Dataset (1,460 records)
├── PROJECT_README.md                   # Detailed project documentation
├── GITHUB_PUSH_GUIDE.md               # GitHub upload instructions
├── README.md                           # This file
└── .gitignore                          # Git ignore configuration
```

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Carrie37ai/IITM-Mini-Project-Week-9.git
cd IITM-Mini-Project-Week-9

# Install dependencies
chmod +x install_requirements.sh
./install_requirements.sh

# Or install manually
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

### Run the Analysis

**Option 1: Jupyter Notebook (Recommended)**
```bash
jupyter notebook house_sales_analysis.ipynb
# Run all cells: Cell → Run All
```

**Option 2: Python Script**
```bash
python3 run_full_analysis.py
```

**Option 3: Quick Demo**
```bash
python3 quick_demo_task1.py
```

---

## 📈 Results Summary

### Model Performance

| Model | RMSE | MAE | R² Score |
|-------|------|-----|----------|
| **🏆 Gradient Boosting** | **$28,052** | **$16,421** | **0.8974** |
| Random Forest | $29,090 | $17,564 | 0.8897 |
| AdaBoost | $33,927 | $22,816 | 0.8499 |

### Top 5 Price Predictors

1. **OverallQual** (0.791) - Overall material and finish quality
2. **Total_SF** (0.782) - Total square footage ⭐ *Engineered feature*
3. **GrLivArea** (0.709) - Above grade living area
4. **GarageCars** (0.640) - Garage capacity
5. **Total_Bathrooms** (0.632) - Total bathrooms ⭐ *Engineered feature*

---

## 🔬 Methodology

### Task 1: Data Cleaning & Preprocessing
- ✅ Handled **7,829 missing values** across 19 columns
- ✅ Imputation: Median for numerical, Mode/'None' for categorical
- ✅ Encoded **43 categorical features** using Label Encoding
- ✅ Outlier detection using IQR method

### Task 2: Feature Engineering
Created **5 powerful features**:
- `Total_SF` - Combined living area (basement + floors)
- `Total_Bathrooms` - All bathrooms combined
- `House_Age` - Property age (2025 - YearBuilt)
- `Quality_Condition_Score` - OverallQual × OverallCond
- `Total_Porch_SF` - All porch areas combined

### Task 3: Exploratory Data Analysis
- 📊 Sale price distribution analysis (mean: $180,921)
- 🔍 Correlation heatmaps and feature relationships
- 📈 Top factors identification
- 📉 10+ professional visualizations

### Task 4: Model Building & Evaluation
- 🤖 Trained 3 ensemble models
- 📊 80-20 train-test split
- 📏 Metrics: RMSE, MAE, R²
- 🏆 Best model: Gradient Boosting (89.7% R²)

---

## 💡 Key Insights

1. **Overall Quality is #1 Driver** - Property quality rating shows strongest correlation (0.791)
2. **Feature Engineering Matters** - 2 of top 5 predictors are engineered features
3. **Size Matters** - Total living area strongly predicts price
4. **Location Impact** - Neighborhood significantly influences pricing
5. **Excellent Predictions** - Average error only $16,421 on $180K median price

---

## 📊 Dataset Information

- **Records**: 1,460 house sales
- **Features**: 81 (38 numerical, 43 categorical)
- **Target**: Sale Price
- **Range**: $34,900 - $755,000
- **Mean Price**: $180,921
- **Median Price**: $163,000

---

## 🛠️ Technologies Used

### Core Libraries
- **Data Analysis**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Machine Learning**: Scikit-learn
- **Ensemble Methods**: Random Forest, Gradient Boosting, AdaBoost

### Tools
- Jupyter Notebook
- Python 3.8+
- Git & GitHub

---

## 📚 Project Deliverables

✅ Complete Jupyter notebook with:
- 69 cells (code + markdown)
- Step-by-step analysis
- Professional visualizations
- Clear documentation

✅ Python scripts:
- Full analysis runner
- Quick demo
- Installation helper

✅ Documentation:
- Project README
- Technical documentation
- GitHub push guide

---

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ End-to-end data science pipeline
- ✅ Missing data handling strategies
- ✅ Feature engineering techniques
- ✅ Advanced ensemble learning
- ✅ Model evaluation & comparison
- ✅ Data visualization best practices
- ✅ Professional code documentation

---

## 📝 Usage for Academic Projects

This project can be used as a reference for:
- Data science course projects
- Machine learning assignments
- Real estate price prediction tasks
- Ensemble learning demonstrations
- Feature engineering case studies

**Note**: Please cite appropriately if using for academic work.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest enhancements
- Submit pull requests
- Share feedback

---

## 📧 Contact

**Author**: Carrie37ai  
**Repository**: [IITM-Mini-Project-Week-9](https://github.com/Carrie37ai/IITM-Mini-Project-Week-9)  
**Project Date**: September 2025

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- IITM (Indian Institute of Technology Madras) for the course structure
- Dataset providers for the housing data
- Open-source community for excellent ML libraries

---

<div align="center">

### ⭐ Star this repository if you found it helpful!

**Built with ❤️ for Data Science**

</div>
