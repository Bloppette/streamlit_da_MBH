import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set the title of the app
st.title("Olist-vizualisation")

key_numbers = pd.read_csv("data/key_numbers.csv", index_col=0)["value"]
top_categories = pd.read_csv("data/top_categories.csv")
basket_stats = pd.read_csv("data/basket_stats.csv", index_col=0)["value"]
baskets = pd.read_csv("data/baskets.csv")["basket"]


with st.container():
    st.header("Key Number")

    line1 = st.columns(4)
    line1[0].metric("Revenue", f"{key_numbers['total_revenue']:,.0f} R$")
    line1[1].metric("Orders", f"{key_numbers['nb_orders']:,.0f}")
    line1[2].metric("Customers", f"{key_numbers['nb_customers']:,.0f}")
    line1[3].metric("Average basket", f"{key_numbers['average_basket']:.2f} R$")
    
    line2 = st.columns(4)
    line2[0].metric("Recurring customers", f"{key_numbers['recurring_customers_%']:.1f} %")
    line2[1].metric("Delivery time", f"{key_numbers['average_delivery_days']:.1f} days")
    line2[2].metric("Late deliveries", f"{key_numbers['late_delivery_%']:.1f} %")
    line2[3].metric("Review score", f"{key_numbers['average_review_score']:.2f} / 5")

with st.container():
    st.header("Top 10")
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.barh(top_categories["category"].str.replace("_", " ")[::-1],
            top_categories["revenue"][::-1] / 1_000_000, color="steelblue")
    ax.set_xlabel("Revenue (millions R$)")
    st.pyplot(fig)
    plt.close(fig)
    
    st.dataframe(top_categories)

with st.container():
    st.header("Panier")
    shown = baskets[baskets <= baskets.quantile(0.99)]
 
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(shown, bins=40, color="steelblue", edgecolor="white")
    ax.axvline(basket_stats["mean"], color="red", linestyle="--", label=f"Mean: {basket_stats['mean']:.0f} R$")
    ax.axvline(basket_stats["50%"], color="green", label=f"Median: {basket_stats['50%']:.0f} R$")
    ax.set_xlabel("Basket (R$)")
    ax.set_ylabel("Number of orders")
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)
    
    st.write("Basket statistics (R$)")
    st.dataframe(basket_stats)
