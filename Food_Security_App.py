import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE SETUP ---
st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- LANGUAGE DICTIONARY ---
LANG = {
    "Tamil": {
        "title": "🥬 VELAAN - Unave Paadhukaappu",
        "subtitle": "Dhinamum Unmaiyaana Vilaiyil Saththana Unavu!",
        "select_lang": "Mozhi Thervu Seyyavum",
        "select_city": "Nagaraththai Thervu Seyyavum",
        "select_veg": "Kaaikari Thervu Seyyavum",
        "price_today": "Indru Vilai",
        "per_kg": " / Kg",
        "graph_title": "7 Naal Vilai Nilai",
        "shop": "Kadail Vangavum",
        "footer": "Velaan - Vivasayigalukkaga"
    },
    "English": {
        "title": "🥬 VELAAN - Food Security",
        "subtitle": "Healthy Food at Daily Fair Price!",
        "select_lang": "Select Language",
        "select_city": "Select City",
        "select_veg": "Select Vegetable",
        "price_today": "Today's Price",
        "per_kg": " / Kg",
        "graph_title": "7 Days Price Trend",
        "shop": "Buy in Shop",
        "footer": "Velaan - For Farmers"
    }
}

# --- SIDEBAR - LANGUAGE & CITY ---
lang_choice = st.sidebar.selectbox("Language / Mozhi", ["Tamil", "English"])
T = LANG[lang_choice]

city = st.sidebar.selectbox(T["select_city"], ["Chennai", "Madurai", "Coimbatore", "Trichy", "Salem"])

# City ku etha maari Vilai konjam maarum
city_price = {"Chennai": 1.0, "Madurai": 0.9, "Coimbatore": 0.95, "Trichy": 0.88, "Salem": 0.85}

# --- DATA - EXCEL ILLA, INGEYE IRUKKU ---
veg_data = {
    "Onion (Vengayam)": 32,
    "Tomato (Thakkali)": 28,
    "Potato (Urulaikizhangu)": 40,
    "Carrot (Carrot)": 45,
    "Brinjal (Kathirikkai)": 35,
    "Ladies Finger (Vendakkai)": 30,
    "Cabbage (Muttai Kosu)": 22,
    "Beans (Beans)": 55,
}

# --- MAIN UI ---
st.title(T["title"])
st.write(T["subtitle"])
st.divider()

veg_name = st.selectbox(T["select_veg"], list(veg_data.keys()))

base_price = veg_data[veg_name]
final_price = int(base_price * city_price[city])

col1, col2 = st.columns(2)
with col1:
    st.metric(label=f"{veg_name} - {city}", value=f"₹{final_price} {T['per_kg']}")
    st.success(f"✅ {T['price_today']}: ₹{final_price}")
    st.button(f"🛒 {T['shop']}")

with col2:
    # 7 Naal Graph ku Sample Data
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph_title"])
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption(T["footer"])
