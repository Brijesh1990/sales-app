
import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #f3f6fc;
}

[data-testid="stHeader"] {
    background: transparent;
}

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

.dashboard-header {
    background: linear-gradient(120deg,#101c3a,#174ea6,#3978e8);
    padding: 28px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(20,50,100,.15);
}

.dashboard-header h1 {
    font-size: 30px;
    color: white;
    margin: 0;
}

.dashboard-header p {
    color: #dbeafe;
    margin-top: 8px;
    font-size: 15px;
}

.kpi-card {
    padding: 20px;
    border-radius: 16px;
    color: white;
    min-height: 125px;
    box-shadow: 0 5px 15px rgba(0,0,0,.08);
    margin-bottom: 10px;
}

.kpi-card h4 {
    font-size: 14px;
    margin: 0;
    opacity: .9;
}

.kpi-card h2 {
    font-size: 25px;
    margin-top: 15px;
    margin-bottom: 0;
    color: white;
}

.blue {background:linear-gradient(135deg,#2563eb,#60a5fa);}
.green {background:linear-gradient(135deg,#059669,#34d399);}
.orange {background:linear-gradient(135deg,#ea580c,#fb923c);}
.purple {background:linear-gradient(135deg,#7c3aed,#a78bfa);}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #172554;
    margin: 15px 0;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

[data-testid="stSidebar"] {
    background: #101c3a;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 12px;
    border-radius: 12px;
}

@media(max-width:768px) {
    .dashboard-header h1 {
        font-size: 23px;
    }
    .kpi-card h2 {
        font-size: 20px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# READ EXCEL DATA
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_excel(
        "SalesReport.xlsx",
        engine="openpyxl",
        sheet_name="SalesData",
        header=3
    )

    df.columns = df.columns.astype(str).str.strip()

    # Convert numeric columns
    numeric_columns = [
        "GrossRevenue",
        "Net Revenue (₹)",
        "Gross Profit (₹)"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col].astype(str).str.replace(",", "", regex=False)
                .str.replace("₹", "", regex=False),
                errors="coerce"
            ).fillna(0)

    return df


df = load_data()


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="dashboard-header">
    <h1>📊 Weekly Sales Analytics Dashboard</h1>
    <p>Professional Business Intelligence | Sales Performance | Revenue Insights</p>
    <p>🚀 Real-time Excel Data Analytics Dashboard</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

st.sidebar.markdown("---")

st.sidebar.subheader("📁 Sales Filters")

filtered_df = df.copy()

if "Category" in df.columns:

    categories = df["Category"].dropna().unique().tolist()

    selected_categories = st.sidebar.multiselect(
        "Select Category",
        categories,
        default=categories
    )

    filtered_df = filtered_df[
        filtered_df["Category"].isin(selected_categories)
    ]

if "ProductName" in df.columns:

    search = st.sidebar.text_input(
        "🔍 Search Product"
    )

    if search:
        filtered_df = filtered_df[
            filtered_df["ProductName"].astype(str)
            .str.contains(search, case=False, na=False)
        ]

st.sidebar.markdown("---")

st.sidebar.info(
    f"Total records: {len(filtered_df)}"
)


# ==========================================
# CALCULATE KPIs
# ==========================================

total_products = filtered_df["ProductID"].count()

total_revenue = filtered_df["GrossRevenue"].sum()

total_net = filtered_df["Net Revenue (₹)"].sum()

total_profit = filtered_df["Gross Profit (₹)"].sum()


# ==========================================
# KPI CARDS
# ==========================================

st.markdown('<div class="section-title">📌 Business Overview</div>',
            unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="kpi-card blue">
        <h4>📦 Total Products</h4>
        <h2>{total_products:,}</h2>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card green">
        <h4>💰 Gross Revenue</h4>
        <h2>₹{total_revenue:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="kpi-card orange">
        <h4>💵 Net Revenue</h4>
        <h2>₹{total_net:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="kpi-card purple">
        <h4>📈 Gross Profit</h4>
        <h2>₹{total_profit:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# REVENUE CHARTS
# ==========================================

st.markdown('<div class="section-title">📊 Revenue Analysis</div>',
            unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    category_sales = (
        filtered_df.groupby("Category", as_index=False)
        ["GrossRevenue"].sum()
    )

    fig1 = px.bar(
        category_sales,
        x="Category",
        y="GrossRevenue",
        color="Category",
        title="Category Wise Revenue",
        text_auto=".2s",
        template="plotly_white"
    )

    fig1.update_layout(
        height=380,
        showlegend=False,
        margin=dict(t=60,b=40,l=20,r=20),
        yaxis_title="Revenue (₹)",
        xaxis_title="Category"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True,
        config={"displayModeBar": False}
    )

with col2:

    fig2 = px.pie(
        category_sales,
        names="Category",
        values="GrossRevenue",
        hole=0.55,
        title="Category Revenue Distribution",
        template="plotly_white"
    )

    fig2.update_traces(
        textinfo="percent+label",
        textposition="inside"
    )

    fig2.update_layout(
        height=380,
        margin=dict(t=60,b=20,l=20,r=20)
    )

    st.plotly_chart(
        fig2,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# ==========================================
# TOP 10 PRODUCTS
# ==========================================

st.markdown('<div class="section-title">🏆 Top 10 Products Performance</div>',
            unsafe_allow_html=True)

top_products = filtered_df.nlargest(
    10,
    "GrossRevenue"
)

col3, col4 = st.columns(2)

with col3:

    fig3 = px.bar(
        top_products.sort_values("GrossRevenue"),
        x="GrossRevenue",
        y="ProductName",
        orientation="h",
        color="GrossRevenue",
        title="Top 10 Products by Revenue",
        text_auto=".2s",
        color_continuous_scale="Blues",
        template="plotly_white"
    )

    fig3.update_layout(
        height=450,
        yaxis_title="Product",
        xaxis_title="Revenue (₹)"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True,
        config={"displayModeBar": False}
    )

with col4:

    fig4 = px.pie(
        top_products,
        names="ProductName",
        values="GrossRevenue",
        hole=0.5,
        title="Top 10 Products Revenue Share",
        template="plotly_white"
    )

    fig4.update_layout(height=450)

    st.plotly_chart(
        fig4,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# ==========================================
# PROFIT ANALYSIS
# ==========================================

st.markdown('<div class="section-title">💹 Profit Analysis</div>',
            unsafe_allow_html=True)

profit_data = filtered_df[
    ["ProductName", "Gross Profit (₹)", "Net Revenue (₹)"]
].copy()

profit_data = profit_data.nlargest(
    10,
    "Gross Profit (₹)"
)

fig5 = px.bar(
    profit_data,
    x="ProductName",
    y=["Gross Profit (₹)", "Net Revenue (₹)"],
    barmode="group",
    title="Top Products: Profit vs Net Revenue",
    template="plotly_white"
)

fig5.update_layout(
    height=400,
    xaxis_title="Products",
    yaxis_title="Amount (₹)",
    legend_title="Financial Metrics"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)


# ==========================================
# SALES DATA TABLE
# ==========================================

st.markdown('<div class="section-title">📋 Detailed Sales Records</div>',
            unsafe_allow_html=True)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=350,
    hide_index=True
)


# ==========================================
# DOWNLOAD EXCEL
# ==========================================

st.markdown("---")

col5, col6 = st.columns([3,1])

with col5:
    st.subheader("📥 Export Sales Report")

with col6:

    excel_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="⬇ Download CSV",
        data=excel_data,
        file_name="Weekly_Sales_Report.csv",
        mime="text/csv",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr>

<div style="
text-align:center;
padding:15px;
color:#64748b;
font-size:13px;
">
    📊 Weekly Sales Analytics Dashboard |
    Built with Streamlit, Pandas & Plotly 🚀
    <br><br>
    © 2026 Sales Analytics Dashboard. All Rights Reserved.
</div>
""", unsafe_allow_html=True)
