import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- 6 LANGUAGES ---
LANG = {
    "Tamil": {"title": "🥬 VELAAN - Unave Paadhukaappu", "subtitle": "Dhinamum Unmaiyaana Vilaiyil Saththana Unavu!", "city": "Nagaraththai Thervu Seyyavum", "veg": "Kaaikari Thervu Seyyavum", "price": "Indru Vilai", "graph": "7 Naal Vilai Nilai", "shop": "Kadail Vangavum", "per": " / Kg"},
    "English": {"title": "🥬 VELAAN - Food Security", "subtitle": "Healthy Food at Daily Fair Price!", "city": "Select City", "veg": "Select Vegetable", "price": "Today's Price", "graph": "7 Days Price Trend", "shop": "Buy in Shop", "per": " / Kg"},
    "Telugu": {"title": "🥬 VELAAN - Aahara Bhadratu", "subtitle": "Roju Sariyaina Dhara lo Aarogyakaramaina Aharam!", "city": "Nagaranni Enchukondi", "veg": "Kooragayalu Enchukondi", "price": "Ee Roju Dhara", "graph": "7 Rojula Dhara Trend", "shop": "Shop lo Konandi", "per": " / Kg"},
    "Malayalam": {"title": "🥬 VELAAN - Bhashya Suraksha", "subtitle": "Dhinavum Nyayamayamaya Vilayil Arogya Bhakshanam!", "city": "Nagarathil Theranjedukkuka", "veg": "Pachakkari Theranjedukkuka", "price": "Innu Vila", "graph": "7 Divasathe Vila", "shop": "Kadayil Ninnu Vanguka", "per": " / Kg"},
    "Kannada": {"title": "🥬 VELAAN - Aahara Suraksha", "subtitle": "Prathidina Nyayavada Belelyalli Arogyakara Aahara!", "city": "Nagaravannu Aayke Maadi", "veg": "Tharakari Aayke Maadi", "price": "Indu Bele", "graph": "7 Dina Bele Trend", "shop": "Angadiyalli Kharidisi", "per": " / Kg"},
    "Hindi": {"title": "🥬 VELAAN - Khadya Suraksha", "subtitle": "Roz Sahi Daam Par Swasth Bhojan!", "city": "Shahar Chunein", "veg": "Sabzi Chunein", "price": "Aaj Ka Daam", "graph": "7 Din Ka Daam Trend", "shop": "Dukaan Se Kharidein", "per": " / Kg"},
}

lang_choice = st.sidebar.selectbox("Language / Mozhi / Bhasha", ["Tamil", "English", "Telugu", "Malayalam", "Kannada", "Hindi"])
T = LANG[lang_choice]

city = st.sidebar.selectbox(T["city"], ["Chennai", "Madurai", "Coimbatore", "Trichy", "Salem", "Erode", "Tirunelveli"])
city_price = {"Chennai": 1.0, "Madurai": 0.9, "Coimbatore": 0.95, "Trichy": 0.88, "Salem": 0.85, "Erode": 0.82, "Tirunelveli": 0.87}

veg_data = {
    "Onion (Vengayam)": 32, "Tomato (Thakkali)": 28, "Potato (Urulaikizhangu)": 40,
    "Carrot (Carrot)": 45, "Brinjal (Kathirikkai)": 35, "Ladies Finger (Vendakkai)": 30,
    "Cabbage (Muttai Kosu)": 22, "Beans (Beans)": 55, "Beetroot": 38, "Cauliflower": 30,
}

st.title(T["title"])
st.write(T["subtitle"])
st.divider()

veg_name = st.selectbox(T["veg"], list(veg_data.keys()))
base_price = veg_data[veg_name]
final_price = int(base_price * city_price[city])

col1, col2 = st.columns(2)
with col1:
    st.metric(label=f"{veg_name} - {city}", value=f"₹{final_price} {T['per']}")
    st.success(f"✅ {T['price']}: ₹{final_price}")
    st.button(f"🛒 {T['shop']}")

with col2:
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph"])
    st.plotly_chart(fig, use_container_width=True)
