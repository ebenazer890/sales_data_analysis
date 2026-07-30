import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------- Load Data --------------------
df = pd.read_csv("Superstore.csv")

# -------------------- Title --------------------
st.title("📊 Superstore Dashboard")

# -------------------- Calculations --------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)

category_sales = df.groupby("Category")["Sales"].sum()
category_profit = df.groupby("Category")["Profit"].sum()

# -------------------- Metrics --------------------
m1, m2, m3 = st.columns(3)

with m1:
    st.metric("💰 Total Sales", f"{total_sales:,.2f}")

with m2:
    st.metric("📈 Total Profit", f"{total_profit:,.2f}")

with m3:
    st.metric("📦 Total Orders", total_orders)

st.divider()

# -------------------- Charts --------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("📊 Sales by Category")
    st.bar_chart(category_sales)

with c2:
    st.subheader("📈 Profit by Category")
    st.bar_chart(category_profit)

st.divider()

# -------------------- Pie Chart & Insights --------------------
c3, c4 = st.columns(2)

with c3:
    st.subheader("🥧 Sales Share by Category")

    fig, ax = plt.subplots(figsize=(5,5))

    ax.pie(
        category_sales,
        labels=category_sales.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.axis("equal")

    st.pyplot(fig)

with c4:
    st.subheader("📌 Business Insights")

    st.write(f"✅ Highest Sales Category: **{category_sales.idxmax()}**")
    st.write(f"✅ Highest Profit Category: **{category_profit.idxmax()}**")
    st.write(f"✅ Total Orders: **{total_orders}**")
    st.write(f"✅ Total Sales: **${total_sales:,.2f}**")
    st.write(f"✅ Total Profit: **${total_profit:,.2f}**")

st.divider()

# -------------------- Dataset Preview --------------------
st.subheader("📄 Dataset Preview")

st.dataframe(df.head(10))





