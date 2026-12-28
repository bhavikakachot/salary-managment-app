
import streamlit as st
import pandas as pd
import statistics
import plotly.express as px
from io import BytesIO

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Angel One Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stMetric"] {
    background-color: #17243A;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #263B59;
}

[data-testid="stMetricLabel"] {
    color: #AABBD2;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

</style>
""", unsafe_allow_html=True)


# ================= DATASET =================

data = {
    "name": [
        "bhavika", "dhruv", "kalpit",
        "smith", "bahvesh", "sukesh"
    ],

    "qty": [25, 35, 5, 15, 9, 12],

    "price": [
        2500, 35500, 15500,
        8500, 12800, 14850
    ],

    "added_date": [
        "12-12-2026", "09-12-2026",
        "03-12-2026", "01-12-2026",
        "05-12-2026", "19-12-2026"
    ]
}

df = pd.DataFrame(data)

df["added_date"] = pd.to_datetime(
    df["added_date"],
    format="%d-%m-%Y"
)


# ================= SIDEBAR =================

st.sidebar.title("📊 ANGEL ONE")
st.sidebar.caption("Business Intelligence System")

st.sidebar.divider()

st.sidebar.subheader("MAIN MENU")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "👥 Customers",
        "📊 Analysis",
        "📑 Reports",
        "⚙️ Settings"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.subheader("🔍 FILTERS")

selected_users = st.sidebar.multiselect(
    "Select Customers",
    options=df["name"].unique(),
    default=df["name"].unique()
)

min_date = df["added_date"].min().date()
max_date = df["added_date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) == 2:

    start_date, end_date = selected_dates

else:

    start_date = selected_dates[0]
    end_date = selected_dates[0]


filtered_df = df[
    (df["name"].isin(selected_users)) &
    (df["added_date"].dt.date >= start_date) &
    (df["added_date"].dt.date <= end_date)
]

st.sidebar.divider()

st.sidebar.success("🟢 System Status: Online")

if st.sidebar.button("🔄 Reset Filters", use_container_width=True):

    st.rerun()


# ================= COMMON CALCULATIONS =================

total_revenue = filtered_df["price"].sum()

total_users = filtered_df["name"].nunique()

avg_price = (
    filtered_df["price"].mean()
    if not filtered_df.empty else 0
)

max_price = (
    filtered_df["price"].max()
    if not filtered_df.empty else 0
)

total_qty = filtered_df["qty"].sum()


# ================= DASHBOARD PAGE =================

if menu == "🏠 Dashboard":

    st.title("📊 ANGEL ONE ANALYTICS")

    st.caption("Professional Sales & Revenue Dashboard")

    st.divider()

    st.subheader("📌 Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "💰 Total Revenue",
        f"₹{total_revenue:,.0f}"
    )

    c2.metric(
        "📈 Maximum Sale",
        f"₹{max_price:,.0f}"
    )

    c3.metric(
        "📊 Average Sale",
        f"₹{avg_price:,.2f}"
    )

    c4.metric(
        "👥 Total Customers",
        total_users
    )

    c1, c2 = st.columns(2)

    c1.metric("📦 Total Quantity", total_qty)

    c2.metric(
        "🧾 Total Transactions",
        len(filtered_df)
    )

    st.divider()

    st.subheader("📊 Revenue Visualization")

    if not filtered_df.empty:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.bar(
                filtered_df,
                x="name",
                y="price",
                color="name",
                title="💰 Customer-wise Revenue",
                template="plotly_dark"
            )

            fig.update_layout(
                plot_bgcolor="#17243A",
                paper_bgcolor="#17243A"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fig = px.pie(
                filtered_df,
                names="name",
                values="price",
                hole=0.5,
                title="🍩 Revenue Distribution",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("📈 Revenue Trend")

        trend = filtered_df.sort_values("added_date")

        fig = px.line(
            trend,
            x="added_date",
            y="price",
            markers=True,
            title="Daily Revenue Trend",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("📑 Recent Transactions")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("No data available!")


# ================= CUSTOMERS PAGE =================

elif menu == "👥 Customers":

    st.title("👥 Customer Management")

    st.caption("Manage and explore customer records")

    st.divider()

    search = st.text_input(
        "🔍 Search Customer",
        placeholder="Enter customer name..."
    )

    customer_df = filtered_df[
        filtered_df["name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", len(customer_df))

    c2.metric(
        "Total Revenue",
        f"₹{customer_df['price'].sum():,.0f}"
    )

    c3.metric(
        "Total Quantity",
        customer_df["qty"].sum()
    )

    st.divider()

    st.subheader("Customer Records")

    st.dataframe(
        customer_df,
        use_container_width=True,
        hide_index=True
    )


# ================= ANALYSIS PAGE =================

elif menu == "📊 Analysis":

    st.title("📊 Business Analysis")

    st.caption("Detailed statistical analysis")

    st.divider()

    if not filtered_df.empty:

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Mean",
            f"₹{filtered_df['price'].mean():,.2f}"
        )

        c2.metric(
            "Median",
            f"₹{statistics.median(filtered_df['price']):,.2f}"
        )

        c3.metric(
            "Mode",
            f"₹{statistics.mode(filtered_df['price']):,.0f}"
        )

        st.divider()

        c1, c2 = st.columns(2)

        c1.metric(
            "Minimum Price",
            f"₹{filtered_df['price'].min():,.0f}"
        )

        c2.metric(
            "Standard Deviation",
            f"₹{statistics.stdev(filtered_df['price']):,.2f}"
            if len(filtered_df) > 1 else "N/A"
        )

        st.divider()

        st.subheader("📦 Quantity Analysis")

        fig = px.bar(
            filtered_df,
            x="name",
            y="qty",
            color="name",
            title="Customer-wise Quantity",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("📋 Statistical Summary")

        st.dataframe(
            filtered_df[["qty", "price"]].describe(),
            use_container_width=True
        )

    else:

        st.warning("No data available!")


# ================= REPORTS PAGE =================

elif menu == "📑 Reports":

    st.title("📑 Sales Reports")

    st.caption("Generate and download business reports")

    st.divider()

    if not filtered_df.empty:

        st.subheader("Business Summary")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Revenue",
            f"₹{total_revenue:,.0f}"
        )

        c2.metric(
            "Total Customers",
            total_users
        )

        c3.metric(
            "Total Quantity",
            total_qty
        )

        st.divider()

        st.subheader("📥 Download Reports")

        csv_data = filtered_df.to_csv(
            index=False
        ).encode("utf-8")

        excel_buffer = BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:

            filtered_df.to_excel(
                writer,
                index=False,
                sheet_name="Sales Report"
            )

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "📥 Download CSV",
                data=csv_data,
                file_name="angel_one_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            st.download_button(
                "📥 Download Excel",
                data=excel_buffer.getvalue(),
                file_name="angel_one_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

        st.divider()

        st.subheader("Report Preview")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("No data available!")


# ================= SETTINGS PAGE =================

elif menu == "⚙️ Settings":

    st.title("⚙️ Dashboard Settings")

    st.caption("Customize your application")

    st.divider()

    st.subheader("General Settings")

    app_name = st.text_input(
        "Application Name",
        value="Angel One Analytics"
    )

    currency = st.selectbox(
        "Select Currency",
        ["INR (₹)", "USD ($)", "EUR (€)"]
    )

    chart_theme = st.selectbox(
        "Chart Theme",
        ["Dark", "Light"]
    )

    show_data = st.checkbox(
        "Enable Data Preview",
        value=True
    )

    if st.button("💾 Save Settings"):

        st.session_state.app_name = app_name
        st.session_state.currency = currency
        st.session_state.chart_theme = chart_theme
        st.session_state.show_data = show_data

        st.success("Settings saved successfully!")

    st.divider()

    st.subheader("Application Information")

    st.info("""
    Application: Angel One Analytics

    Version: 1.0

    Framework: Streamlit

    Database: Sample Pandas Dataset

    Status: Active
    """)


# ================= FOOTER =================

st.divider()

st.markdown(
    """
    <center>
        <p>© 2026 ANGEL ONE | Professional Analytics Dashboard</p>
    </center>
    """,
    unsafe_allow_html=True
)
    