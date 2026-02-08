# 🏥 Healthcare Insurance Dashboard

A comprehensive interactive dashboard built with Streamlit to analyze healthcare insurance data. This dashboard provides data visualization and filtering capabilities to explore relationships between age, BMI, charges, smoking status, and other factors.

## 📋 Features

### Interactive Filters
- **Smoker Status Filter**: View data for smokers, non-smokers, or both
- **Region Filter**: Select specific regions (northeast, northwest, southeast, southwest)
- **Gender Filter**: Filter by male, female, or both

### Key Metrics Display
- Total number of customers
- Average insurance charges
- Average age
- Average BMI
- Min and max charges

### Data Visualizations
1. **Age vs Insurance Charges** - Scatter plot comparing smokers vs non-smokers
2. **Charges Distribution by Smoker Status** - Box plot visualization
3. **BMI vs Insurance Charges** - Scatter plot showing BMI impact on charges
4. **Average Charges by Region** - Bar chart comparing regions
5. **Age Distribution** - Histogram showing age frequency
6. **Average Charges by Gender** - Bar chart comparing genders
7. **Average Charges by Number of Children** - Bar chart analysis
8. **Smoker Status Distribution** - Pie chart showing proportion of smokers

### Advanced Analytics
- **Correlation Heatmap** - Shows relationships between all numerical features
- **Detailed Data Table** - View filtered dataset with all variables
- **Summary Statistics** - Numerical and categorical breakdowns

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project folder:**
```bash
cd "Healthcare Insurance"
```

2. **Install required dependencies:**
```bash
pip install -r requirements.txt
```

### Running the Dashboard

Execute the following command in your terminal:

```bash
streamlit run app.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## 📦 Dependencies

- **streamlit** (1.28.0+) - Web app framework
- **pandas** (2.0.0+) - Data manipulation and analysis
- **numpy** (1.24.0+) - Numerical computing
- **matplotlib** (3.7.0+) - Data visualization
- **seaborn** (0.12.0+) - Statistical data visualization
- **Pillow** (9.0.0+) - Image processing

## 📊 Dataset

The dashboard uses the `insurance.csv` dataset containing healthcare insurance information with the following columns:

- **age**: Age of the individual (years)
- **sex**: Gender (male/female)
- **bmi**: Body Mass Index
- **children**: Number of children/dependents
- **smoker**: Smoking status (yes/no)
- **region**: Geographic region (northeast, northwest, southeast, southwest)
- **charges**: Medical charges in dollars

## 🎨 Usage Guide

### Filtering Data
1. Open the dashboard
2. Use the left sidebar to select filters
3. Visualizations update automatically based on selected filters
4. View filtered metrics in the sidebar statistics box

### Interpreting Visualizations
- **Scatter plots**: Show individual data points with color coding for smoker status
- **Box plots**: Display charge distribution quartiles and outliers
- **Bar charts**: Compare averages across categories
- **Heatmap**: Green indicates positive correlation, red indicates negative correlation

### Exporting Data
- Use the data table at the bottom to copy filtered data
- Download capability available through Streamlit's native features

## 💡 Key Insights

The dashboard helps answer questions such as:
- How does age affect insurance charges?
- What is the impact of smoking on insurance costs?
- Which regions have the highest average charges?
- How does BMI correlate with insurance charges?
- What are the demographic patterns in the insurance data?

## 🛠️ Customization

### Adding New Filters
Modify the sidebar section in `app.py` to add additional filters for any column in your dataset.

### Changing Color Schemes
Update the color definitions in each visualization function to customize the appearance.

### Modifying Data Source
Replace `insurance.csv` with your own dataset. Ensure the CSV has the same column structure.

## 📝 File Structure

```
Healthcare Insurance/
├── app.py                 # Main Streamlit application
├── insurance.csv          # Dataset
├── requirements.txt       # Python dependencies
└── README.md             # Documentation
```

## 🐛 Troubleshooting

### Issue: "ValueError: Invalid color argument"
**Solution**: Ensure you have selected at least one filter option in each category.

### Issue: "ModuleNotFoundError"
**Solution**: Run `pip install -r requirements.txt` to install all dependencies.

### Issue: Dashboard won't load
**Solution**: 
- Check that `insurance.csv` is in the same directory as `app.py`
- Ensure Python version is 3.8 or higher
- Try restarting the Streamlit app

## 📧 Support

For issues or questions, verify that:
1. All dependencies are installed correctly
2. The CSV file is in the correct location
3. Python version is compatible

## 📄 License

This project is open source and available for educational and commercial use.

## ✨ Version History

**v1.0 (2026-02-08)**
- Initial release
- 8 interactive visualizations
- Real-time filtering capabilities
- Correlation analysis
- Summary statistics

---

**Created**: February 8, 2026  
**Framework**: Streamlit  
**Data Source**: Healthcare Insurance Dataset
