# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 16:02:52 2025

@author: ERICK
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# -----------------------------
# MENU ITEMS
# -----------------------------
products = {
    "Ughali": 30, "Sukuma wiki": 30, "Pojo": 30, "Chapati": 20,
    "Andazi": 5, "Pilau": 200, "Githeri": 70, "Meat": 50,
    "Tea Rangi": 15, "Tea Milk": 20, "Soda": 40, "Viazi": 5,
    "Sambusa": 5, "Beans": 30, "Matumbo": 50
}

# Load existing transactions or create empty dataframe
try:
    transactions = pd.read_csv("transactions.csv")
except:
    transactions = pd.DataFrame(columns=["Item","Qty","Price","Total","Timestamp"])

# -----------------------------
# PAGE SETUP
# -----------------------------
st.title("🌟 Kilifi Café POS System")
st.subheader("Select items and quantities below:")

# Mini cart
cart = []

# -----------------------------
# PRODUCT SELECTION
# -----------------------------
for item, price in products.items():
    qty = st.number_input(f"{item} - KES {price}", min_value=0, step=1, key=item)
    if qty > 0:
        cart.append({"Item": item, "Qty": qty, "Price": price, "Total": qty*price})

# -----------------------------
# CHECKOUT
# -----------------------------
if st.button("Checkout"):
    if not cart:
        st.warning("No items selected!")
    else:
        st.write("### 🧾 Receipt")
        total = 0
        for i in cart:
            st.write(f"{i['Item']} x {i['Qty']} = KES {i['Total']}")
            total += i['Total']
        vat = total * 0.16
        net_total = total + vat
        st.write(f"**Gross Total:** KES {total}")
        st.write(f"**VAT (16%):** KES {vat:.2f}")
        st.write(f"**Net Total:** KES {net_total:.2f}")
        st.write(f"**Date & Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        st.success("Thank you for shopping with us! 🥳")
        
        # Save transactions locally
        for i in cart:
            transactions = pd.concat([transactions, pd.DataFrame([{
                "Item": i["Item"],
                "Qty": i["Qty"],
                "Price": i["Price"],
                "Total": i["Total"],
                "Timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }])], ignore_index=True)
        transactions.to_csv("transactions.csv", index=False)
