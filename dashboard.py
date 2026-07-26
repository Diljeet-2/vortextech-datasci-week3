import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Interactive Sales Data Dashboard")

# 4. Load dataset
# Using @st.cache_data to improve performance
@st.cache_data
def load_data():
    df = pd.read_csv('dataset.csv')
    return df

df = load_data()

st.sidebar.header("Filter Options")

# 6. Add a dropdown filter
category = st.sidebar.selectbox('Select Category', df['Category'].unique())

# Filter initially by category
filtered_df_cat = df[df['Category'] == category]

# 7. Add a slider filter for a numeric column (Price)
min_val, max_val = st.sidebar.slider(
    'Price Range',
    float(df['Price'].min()), 
    float(df['Price'].max()), 
    (float(df['Price'].min()), float(df['Price'].max()))
)

# Apply final filtering based on slider
filtered_df = filtered_df_cat[
    (filtered_df_cat['Price'] >= min_val) & 
    (filtered_df_cat['Price'] <= max_val)
]

# 9. Show the filtered raw data
st.subheader(f"{category} Sales Data")
st.dataframe(filtered_df)

# 8. Display visualizations using the filtered data
st.subheader("Data Visualizations")

if not filtered_df.empty:
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### Quantity by Date")
        # Creating a copy to set index for chart
        chart_data_q = filtered_df[['Date', 'Quantity']].set_index('Date')
        st.bar_chart(chart_data_q)
        
    with col2:
        st.write("### Rating by Date")
        chart_data_r = filtered_df[['Date', 'Rating']].set_index('Date')
        st.line_chart(chart_data_r)
        
    st.write("### Price vs Rating Scatterplot")
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.scatterplot(data=filtered_df, x='Price', y='Rating', size='Quantity', sizes=(50, 200), ax=ax, color='teal')
    st.pyplot(fig)
else:
    st.warning("No data matches the selected filters. Please adjust the range.")
