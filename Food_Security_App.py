import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- DATA - Excel illa, Ingaye irukku ---
# Chennai Market Price Data
DATA = {
    "Onion": {"price": 40, "unit": "kg", "trend": [32, 35, 34, 38, 40, 42, 40], "market": "Koyambedu"},
    "Tomato": {"price": 28, "unit": "kg", "trend": [20, 22, 25, 30, 28, 26, 28], "market": "Koyambedu"},
    "Potato": {"price": 35, "unit": "kg", "trend": [30, 32, 33, 34, 35, 35, 35], "market": "Koyambedu"},
    "Brinjal": {"price": 30, "unit": "kg", "trend": [25, 28, 30, 32, 30, 29, 30], "market": "Koyambedu"},
    "Carrot": {"price": 45, "unit": "kg", "trend": [40, 42, 44, 45, 46, 45, 45], "market": "Koyambedu"},
    "Beans": {"price": 55, "unit": "kg", "trend": [50, 52, 55, 58, 55, 54, 55], "market": "Koyambedu"},
    "Cabbage": {"price": 22, "unit": "kg", "trend": [18, 20, 22, 24, 22, 21, 22], "market": "Koyambedu"},
    "Cauliflower": {"price": 38, "unit": "kg", "trend": [32, 34, 36, 38, 37, 38, 38], "market": "Koyambedu"},
    "Ladies Finger": {"price": 32, "unit": "kg", "trend": [28, 30, 32, 34, 32, 31, 32], "market": "Koyambedu"},
    "Green Chilli": {"price": 60, "unit": "kg", "trend": [55, 58, 60, 62, 60, 59, 60], "market": "Koyambedu"},
}

st.title("🥬 VELAAN")
st.subheader("Smart Food Security & Vegetable Price Prediction - Chennai")
st.markdown("---")

# Sidebar
st.sidebar.header("🔍 Select Vegetable")
veg = st.sidebar.selectbox("Vegetable ah Choose pannu", list(DATA.keys()))
days = st.sidebar.slider("Evlo Naal Prediction venum?", 1, 7, 3)

info = DATA[veg]

# Top Cards
c1, c2, c3 = st.columns(3)
c1.metric(f"{veg} - Innaiku Price", f"Rs. {info['price']}/- per {info['unit']}")
c2.metric("Market", info['market'])
# Simple Prediction - last price + small change
pred_price = info['price'] + random.randint(-2, 4)
c3.metric(f"Naalaiku Prediction", f"Rs. {pred_price}/-")

st.markdown("---")

# Graph - Last 7 days
dates = [(datetime.now() - timedelta(days=i)).strftime("%d %b") for i in range(6, -1, -1)]
df = pd.DataFrame({"Date": dates, "Price": info['trend']})
fig = px.line(df, x="Date", y="Price", markers=True, title=f"{veg} - Last 7 Days Price Trend")
st.plotly_chart(fig, use_container_width=True)

# Future Prediction Table
st.subheader(f"📈 Next {days} Days Prediction")
future = []
p = info['price']
for i in range(1, days+1):
    p = p + random.randint(-2, 3)
    future.append({"Date": (datetime.now() + timedelta(days=i)).strftime("%d %b %Y"), "Predicted Price": f"Rs. {p}/-"})
st.table(pd.DataFrame(future))

# All Vegetables Table
st.subheader("🥦 Chennai - All Vegetables Today Price")
all_data = [{"Vegetable": k, "Price": f"Rs. {v['price']}/- per {v['unit']}", "Market": v['market']} for k, v in DATA.items()]
st.dataframe(pd.DataFrame(all_data), use_container_width=True)

st.markdown("---")
st.caption("VELAAN | Made by Soundharya | No Excel Needed - Data Inside App")
