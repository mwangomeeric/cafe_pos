# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 12:26:38 2025

@author: ERICK
"""

import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# ---------------- DATABASE FUNCTIONS ----------------
def create_table():
    conn = sqlite3.connect("cafe_pos.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT,
            qty INTEGER,
            price REAL,
            total REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_sale(item, qty, price, total):
    conn = sqlite3.connect("cafe_pos.db")
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO sales (item, qty, price, total, timestamp) VALUES (?, ?, ?, ?, ?)",
                   (item, qty, price, total, timestamp))
    conn.commit()
    conn.close()

def get_sales_data():
    conn = sqlite3.connect("cafe_pos.db")
    df = pd.read_sql("SELECT * FROM sales", conn)
    conn.close()
    return df

create_table()

# ---------------- MENU ----------------
menu = {
    "Ughali": 30,
    "Sukuma wiki": 30,
    "Pojo": 30,
    "Chapati": 20,
    "Andazi": 5,
    "Pilau": 200,
    "Githeri": 70,
    "Meat": 50,
    "Tea Rangi": 15,
    "Tea Milk": 20,
    "Soda": 40,
    "Viazi": 5,
    "Sambusa": 5,
    "Beans": 30,
    "Matumbo": 50
}

# ---------------- PAGE SELECTION ----------------
page = st.sidebar.selectbox("Select Page", ["POS", "Dashboard"])

# ---------------- POS PAGE ----------------
if page == "POS":
    st.title("☕ Cafe POS System")
    st.write("Record and manage real sales transactions.")

    if "order" not in st.session_state:
        st.session_state.order = []

    qty = st.number_input("Enter Quantity", min_value=1, value=1)

    cols = st.columns(4)
    i = 0
    for item, price in menu.items():
        if cols[i % 4].button(f"{item} - KES {price}"):
            st.session_state.order.append((item, qty, price))
        i += 1

    if st.button("Checkout"):
        if not st.session_state.order:
            st.warning("No items selected.")
        else:
            st.subheader("🧾 Receipt")
            total_amount = 0
            for item, qty, price in st.session_state.order:
                total = qty * price
                total_amount += total
                st.write(f"{item} x {qty} = KES {total}")
                insert_sale(item, qty, price, total)

            vat = total_amount * 0.16
            net_total = total_amount - vat

            st.write(f"**Gross Total:** KES {total_amount}")
            st.write(f"**VAT (16%):** KES {vat:.2f}")
            st.write(f"**Net Total:** KES {net_total:.2f}")
            st.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            st.success("Thank you! Sale saved to database.")

            # Clear order
            st.session_state.order = []

# ---------------- DASHBOARD PAGE ----------------
elif page == "Dashboard":
    st.title("📊 Sales Dashboard")

    # Auto-refresh every 5 seconds
    st_autorefresh(interval=5000, key="dashboard_refresh")

    df = get_sales_data()

    if df.empty:
        st.info("No sales data yet.")
    else:
        # 1️⃣ Sales Summary Table
        st.subheader("1️⃣ Sales Summary Table")
        summary = df.groupby("item").agg(
            Quantity=("qty", "sum"),
            Revenue=("total", "sum")
        ).reset_index()
        st.dataframe(summary)

        # 2️⃣ Top Selling Products by Quantity
        st.subheader("2️⃣ Top Selling Products (by Quantity)")
        top_selling = summary.sort_values(by="Quantity", ascending=False)
        st.bar_chart(top_selling.set_index("item")["Quantity"])

        # 3️⃣ Top Products by Revenue
        st.subheader("3️⃣ Top Products by Revenue (KES)")
        top_revenue = summary.sort_values(by="Revenue", ascending=False)
        st.bar_chart(top_revenue.set_index("item")["Revenue"])

        # 4️⃣ Daily Sales Trends
        st.subheader("4️⃣ Daily Sales Revenue Trend")
        df["date"] = pd.to_datetime(df["timestamp"]).dt.date
        daily_sales = df.groupby("date")["total"].sum().reset_index()
        st.line_chart(daily_sales.set_index("date")["total"])
