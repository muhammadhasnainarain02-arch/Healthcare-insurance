import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import time

# Set page configuration
st.set_page_config(
    page_title="Healthcare Insights",
    page_icon="✨",
    layout="wide"
)

# Set style for seaborn
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Loading Animation
def show_loading_animation():
    placeholder = st.empty()
    
    # Title animation
    with placeholder.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<h1 style='text-align: center; color: #FF6B6B;'>✨ Healthcare Insights</h1>", 
                       unsafe_allow_html=True)
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Animated loading bar
            for i in range(101):
                progress_bar.progress(i)
                status_text.text(f"Loading dashboard... {i}%")
                time.sleep(0.01)
            
            status_text.text("✅ Dashboard Ready!")
            time.sleep(1)
    
    placeholder.empty()

# Show animation on page load
if 'animation_shown' not in st.session_state:
    show_loading_animation()
    st.session_state.animation_shown = True

# Load the data
@st.cache_data
def load_data():
    df = pd.read_csv('insurance.csv')
    return df

df = load_data()

# Title and description
st.title("✨ Healthcare Insights")
st.markdown("---")
st.write("Advanced data analytics platform for healthcare insurance insights and trends.")

# Sidebar for navigation and filters
st.sidebar.title("📊 Dashboard Filters")
st.sidebar.markdown("---")

# Filter by smoker status
smoker_filter = st.sidebar.multiselect(
    "Filter by Smoker Status:",
    options=df['smoker'].unique(),
    default=list(df['smoker'].unique())
)

# Filter by region
region_filter = st.sidebar.multiselect(
    "Filter by Region:",
    options=df['region'].unique(),
    default=list(df['region'].unique())
)

# Filter by sex
sex_filter = st.sidebar.multiselect(
    "Filter by Sex:",
    options=df['sex'].unique(),
    default=list(df['sex'].unique())
)

# Check if any filter is empty — do NOT auto-refill, only warn
empty_filters = not (smoker_filter and region_filter and sex_filter)
if empty_filters:
    st.sidebar.warning("⚠️ Please select at least one option in each filter!")

# Apply filters (will result in empty `filtered_df` if any filter list is empty)
filtered_df = df[
    (df['smoker'].isin(smoker_filter if smoker_filter else [])) & 
    (df['region'].isin(region_filter if region_filter else [])) & 
    (df['sex'].isin(sex_filter if sex_filter else []))
]

# Key metrics
st.sidebar.markdown("---")
st.sidebar.subheader("📈 Key Statistics")
st.sidebar.metric("Total Records", len(filtered_df))
st.sidebar.metric("Average Charges", f"${filtered_df['charges'].mean():,.2f}")
st.sidebar.metric("Average Age", f"{filtered_df['age'].mean():.1f} years")
st.sidebar.metric("Average BMI", f"{filtered_df['bmi'].mean():.2f}")

# Display basic statistics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", len(filtered_df))

with col2:
    st.metric("Avg Insurance Charges", f"${filtered_df['charges'].mean():,.0f}")

with col3:
    st.metric("Min Charges", f"${filtered_df['charges'].min():,.0f}")

with col4:
    st.metric("Max Charges", f"${filtered_df['charges'].max():,.0f}")

# Row 1-4: Charts (render once or show single warning)
st.markdown("---")
if empty_filters:
    st.error("⚠️ To view the charts, please ensure that at least one option is selected for Smoker Status, Region, and Sex. The visualizations will only appear once all required filters have a selection.")
else:
    # Row 1: Charts
    col1, col2 = st.columns(2)

    # 1. Age vs Charges scatter plot
    with col1:
        st.subheader("Age vs Insurance Charges")
        fig, ax = plt.subplots(figsize=(10, 5))
        smokers = filtered_df[filtered_df['smoker'] == 'yes']
        non_smokers = filtered_df[filtered_df['smoker'] == 'no']

        ax.scatter(non_smokers['age'], non_smokers['charges'], alpha=0.6, label='Non-Smoker', s=50)
        ax.scatter(smokers['age'], smokers['charges'], alpha=0.6, label='Smoker', s=50, color='red')

        ax.set_xlabel('Age (years)', fontsize=11)
        ax.set_ylabel('Charges ($)', fontsize=11)
        ax.legend()
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)

    # 2. Distribution of charges by smoker status
    with col2:
        st.subheader("Charges Distribution by Smoker Status")
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.boxplot(data=filtered_df, x='smoker', y='charges', ax=ax, palette=['lightblue', 'lightcoral'])
        ax.set_xlabel('Smoker Status', fontsize=11)
        ax.set_ylabel('Charges ($)', fontsize=11)
        st.pyplot(fig)

    st.markdown("---")

    # Row 2: Charts
    col1, col2 = st.columns(2)

    # 3. BMI vs Charges
    with col1:
        st.subheader("BMI vs Insurance Charges")
        fig, ax = plt.subplots(figsize=(10, 5))
        smokers = filtered_df[filtered_df['smoker'] == 'yes']
        non_smokers = filtered_df[filtered_df['smoker'] == 'no']

        ax.scatter(non_smokers['bmi'], non_smokers['charges'], alpha=0.6, label='Non-Smoker', s=50)
        ax.scatter(smokers['bmi'], smokers['charges'], alpha=0.6, label='Smoker', s=50, color='red')

        ax.set_xlabel('BMI', fontsize=11)
        ax.set_ylabel('Charges ($)', fontsize=11)
        ax.legend()
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)

    # 4. Average charges by region
    with col2:
        st.subheader("Average Charges by Region")
        fig, ax = plt.subplots(figsize=(10, 5))
        region_charges = filtered_df.groupby('region')['charges'].mean().sort_values(ascending=False)
        if len(region_charges) > 0:
            colors = plt.cm.Set3(np.linspace(0, 1, len(region_charges)))
            region_charges.plot(kind='bar', ax=ax, color=colors)
        else:
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center')
        ax.set_xlabel('Region', fontsize=11)
        ax.set_ylabel('Average Charges ($)', fontsize=11)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
        st.pyplot(fig)

    st.markdown("---")

    # Row 3: Charts
    col1, col2 = st.columns(2)

    # 5. Age distribution
    with col1:
        st.subheader("Age Distribution")
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.hist(filtered_df['age'], bins=20, color='skyblue', edgecolor='black', alpha=0.7)
        ax.set_xlabel('Age (years)', fontsize=11)
        ax.set_ylabel('Frequency', fontsize=11)
        ax.grid(True, alpha=0.3, axis='y')
        st.pyplot(fig)

    # 6. Gender distribution and charges
    with col2:
        st.subheader("Average Charges by Gender")
        fig, ax = plt.subplots(figsize=(10, 5))
        gender_charges = filtered_df.groupby('sex')['charges'].agg(['mean', 'count'])

        if len(gender_charges) > 0:
            colors_gender = ['#FF69B4', '#4169E1'][:len(gender_charges)]
            gender_charges['mean'].plot(kind='bar', ax=ax, color=colors_gender)
            ax.set_xlabel('Gender', fontsize=11)
            ax.set_ylabel('Average Charges ($)', fontsize=11)
            ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
        else:
            ax.text(0.5, 0.5, 'No data available for selected filters', ha='center', va='center', fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
        st.pyplot(fig)

    st.markdown("---")

    # Row 4: Charts
    col1, col2 = st.columns(2)

    # 7. Children distribution
    with col1:
        st.subheader("Average Charges by Number of Children")
        fig, ax = plt.subplots(figsize=(10, 5))
        children_charges = filtered_df.groupby('children')['charges'].mean()

        if len(children_charges) > 0:
            children_charges.plot(kind='bar', ax=ax, color='lightgreen', edgecolor='black')
            ax.set_xlabel('Number of Children', fontsize=11)
            ax.set_ylabel('Average Charges ($)', fontsize=11)
            ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
        else:
            ax.text(0.5, 0.5, 'No data available for selected filters', ha='center', va='center', fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
        st.pyplot(fig)

    # 8. Smoker status distribution
    with col2:
        st.subheader("Smoker Status Distribution")
        fig, ax = plt.subplots(figsize=(10, 5))
        smoker_counts = filtered_df['smoker'].value_counts()

        if len(smoker_counts) > 0:
            colors_pie = ['#FFD700', '#FF6347'][:len(smoker_counts)]
            ax.pie(smoker_counts.values, labels=smoker_counts.index, autopct='%1.1f%%', 
                   colors=colors_pie, startangle=90, textprops={'fontsize': 11})
            ax.set_title('Smoker Status Distribution', fontsize=12, fontweight='bold')
        else:
            ax.text(0.5, 0.5, 'No data available for selected filters', ha='center', va='center', fontsize=12)
            ax.set_xticks([])
            ax.set_yticks([])
        st.pyplot(fig)

    st.markdown("---")

# Row 5: Correlation heatmap (render only when filters are filled)
if not empty_filters:
    st.subheader("Correlation Heatmap")
    fig, ax = plt.subplots(figsize=(10, 6))

    # Create a numerical version for correlation
    df_numeric = filtered_df.copy()
    df_numeric['smoker'] = (df_numeric['smoker'] == 'yes').astype(int)
    df_numeric['sex'] = (df_numeric['sex'] == 'male').astype(int)

    correlation_matrix = df_numeric.corr(numeric_only=True)
    sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', ax=ax, 
                cbar_kws={'label': 'Correlation'}, center=0)
    ax.set_title('Feature Correlation Matrix', fontsize=12, fontweight='bold')
    st.pyplot(fig)

st.markdown("---")

# Data Table
st.subheader("📋 Detailed Data View")
st.dataframe(filtered_df, use_container_width=True)

# Summary statistics
st.subheader("📊 Summary Statistics")
col1, col2 = st.columns(2)

with col1:
    st.write("**Numerical Summary:**")
    st.dataframe(filtered_df.describe(), use_container_width=True)

with col2:
    st.write("**Categorical Summary:**")
    categorical_summary = pd.DataFrame({
        'Sex': [filtered_df['sex'].value_counts().to_dict()],
        'Smoker': [filtered_df['smoker'].value_counts().to_dict()],
        'Region': [filtered_df['region'].value_counts().to_dict()]
    })
    
    for col in categorical_summary.columns:
        st.write(f"**{col}:**")
        st.write(categorical_summary[col][0])

st.markdown("---")
st.write("© 2026 Healthcare Insights | Data-driven Insights")
