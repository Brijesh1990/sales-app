
import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Weekly Sales Report",
    page_icon="📊",
    layout="wide"
)

# Read Excel data
# IMPORTANT: Excel headings are on row 4
df = pd.read_excel(
    "SalesReport.xlsx",
    engine="openpyxl",
    sheet_name="SalesData",
    header=3
)

# Clean column names
df.columns = df.columns.astype(str).str.strip()
print("Excel Columns:", df.columns.tolist())
print(df.head())

# Dashboard title
st.title("Weekly Sales Report App 🚀🌎⚡")

st.write("Weekly Sales App provides detailed sales analysis.")

st.success("✔ Your Dashboard Created Successfully!")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Products",
        value=df["ProductID"].count()
    )

with col2:
    st.metric(
        label="Total Revenue ₹",
        value=f"₹{df['GrossRevenue'].sum():,.2f}"
    )

with col3:
    st.metric(
        label="Total Net Revenue ₹",
        value=f"₹{df['Net Revenue (₹)'].sum():,.2f}"
    )

with col4:
    st.metric(
        label="Total Gross Profit ₹",
        value=f"₹{df['Gross Profit (₹)'].sum():,.2f}"
    )

# Heading
st.header("Create Sales Report App Best for Analysis")

# Display Data
st.subheader("Weekly Sales Data")
st.dataframe(df, use_container_width=True)

# Category-wise Sales Chart
st.subheader("Category Wise Revenue")

fig = px.bar(
    df,
    x="Category",
    y="GrossRevenue",
    color="Category",
    title="Category Wise Gross Revenue",
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

# Product-wise Sales Chart
st.subheader("Top 10 Products Sales")

top_products = df.nlargest(10, "GrossRevenue")

fig2 = px.bar(
    top_products,
    x="ProductName",
    y="GrossRevenue",
    color="GrossRevenue",
    title="Top 10 Products by Revenue",
    template="plotly_white"
)


st.plotly_chart(fig2, use_container_width=True)

st.divider()
fig3 = px.pie(
    top_products,
    names="ProductName",
    values="GrossRevenue",
    color="GrossRevenue",
    title="Top 10 Products by Revenue",
    hole=0.5
)

st.plotly_chart(fig3, use_container_width=True)
