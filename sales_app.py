import streamlit as st
import pandas as pd
st.title("📊 Sales Summary Dashboard")
st.subheader("Interactive view of product sales filtered by category")
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor", "Keyboard"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories", "Accessories"],
    "Sales": [1200, 800, 400, 150, 300, 100]
}

df = pd.DataFrame(data)
st.sidebar.header("🔍 Filter Options")

categories = df["Category"].unique()
selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)
filtered_df = df[df["Category"] == selected_category]
st.write(f"### Showing data for: {selected_category}")
st.dataframe(filtered_df)
st.write("### Sales Trend")
st.line_chart(filtered_df.set_index("Product")["Sales"])