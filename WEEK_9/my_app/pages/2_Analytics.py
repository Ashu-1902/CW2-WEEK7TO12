import streamlit as st
import pandas as pd
import numpy as np

# Page guard
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.error("You must be logged in to view this page")
    if st.button("Go to Login"):
        st.switch_page("Home.py")
    st.stop()

def main():
    st.title("📈 Advanced Analytics")
    
    st.header("Data Exploration")
    
    # Sample data
    np.random.seed(42)
    data = pd.DataFrame({
        'Feature_A': np.random.randn(100),
        'Feature_B': np.random.randn(100),
        'Feature_C': np.random.randn(100),
        'Category': np.random.choice(['A', 'B', 'C'], 100)
    })
    
    # Data preview
    st.subheader("Data Preview")
    st.dataframe(data.head(10))
    
    # Statistics
    st.subheader("Descriptive Statistics")
    st.dataframe(data.describe())
    
    # Filters
    st.subheader("Data Filters")
    col1, col2 = st.columns(2)
    
    with col1:
        category_filter = st.multiselect(
            "Select Categories",
            options=data['Category'].unique(),
            default=data['Category'].unique()
        )
    
    with col2:
        feature_range = st.slider(
            "Feature A Range",
            float(data['Feature_A'].min()),
            float(data['Feature_A'].max()),
            (float(data['Feature_A'].min()), float(data['Feature_A'].max()))
        )
    
    # Apply filters
    filtered_data = data[
        (data['Category'].isin(category_filter)) &
        (data['Feature_A'].between(feature_range[0], feature_range[1]))
    ]
    
    st.metric("Filtered Rows", len(filtered_data))
    
    # Visualization
    st.subheader("Visualizations")
    
    tab1, tab2, tab3 = st.tabs(["Scatter Plot", "Distribution", "Correlation"])
    
    with tab1:
        st.scatter_chart(filtered_data, x='Feature_A', y='Feature_B')
    
    with tab2:
        st.bar_chart(filtered_data['Category'].value_counts())
    
    with tab3:
        corr_matrix = filtered_data.select_dtypes(include=[np.number]).corr()
        st.dataframe(corr_matrix)

if __name__ == "__main__":
    main()