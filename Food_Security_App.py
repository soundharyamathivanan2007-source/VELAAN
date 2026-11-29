import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- 6 LANGUAGES ---
LANG = {
    "Tamil": {"title": "🥬 VELAAN - Unave Paadhukaappu", "subtitle": "Dhinamum Unmaiyaana Vilaiyil Saththana Unavu!", "city": "Nagaraththai Thervu Seyyavum", "veg": "Kaaikari Thervu Seyyavum", "price": "Indru Vilai", "graph": "7 Naal Vilai Nilai", "shop": "Kadail Vangavum", "per": " / Kg", "climate": "🌦️ Indru Climate", "reason": "📈 Vilai Maara Kaaranam", "tip": "💡 Tip"},
    "English": {"title": "🥬 VELAAN - Food Security", "subtitle": "Healthy Food at Daily Fair Price!", "city": "Select City", "veg": "Select Vegetable", "price": "Today's Price", "graph": "7 Days Price Trend", "shop": "Buy in Shop", "per": " / Kg", "climate": "🌦️ Today's Climate", "reason": "📈 Reason for Price Change", "tip": "💡 Tip"},
    "Telugu": {"title": "🥬 VELAAN - Aahara Bhadratu", "subtitle": "Roju Sariyaina Dhara lo Aarogyakaramaina Aharam!", "city": "Nagaranni Enchukondi", "veg": "Kooragayalu Enchukondi", "price": "Ee Roju Dhara", "graph": "7 Rojula Dhara Trend", "shop": "Shop lo Konandi", "per": " / Kg", "climate": "🌦️ Ee Roju Vathavaranam", "reason": "📈 Dhara Maarina Kaaranam", "tip": "💡 Tip"},
    "Malayalam": {"title": "🥬 VELAAN - Bhashya Suraksha", "subtitle": "Dhinavum Nyayamayamaya Vilayil Arogya Bhakshanam!", "city": "Nagarathil Theranjedukkuka", "veg": "Pachakkari Theranjedukkuka", "price": "Innu Vila", "graph": "7 Divasathe Vila", "shop": "Kadayil Ninnu Vanguka", "per": " / Kg", "climate": "🌦️ Innu Kalavastha", "reason": "📈 Vila Maarunna Kaaranam", "tip": "💡 Tip"},
    "Kannada": {"title": "🥬 VELAAN - Aahara Suraksha", "subtitle": "Prathidina Nyayavada Belelyalli Arogyakara Aahara!", "city": "Nagaravannu Aayke Maadi", "veg": "Tharakari Aayke Maadi", "price": "Indu Bele", "graph": "7 Dina Bele Trend", "shop": "Angadiyalli Kharidisi", "per": " / Kg", "climate": "🌦️ Indu Havaamaana", "reason": "📈 Bele Badalavane Kaarana", "tip": "💡 Tip"},
    "Hindi": {"title": "🥬 VELAAN - Khadya Suraksha", "subtitle": "Roz Sahi Daam Par Swasth Bhojan!", "city": "Shahar Chunein", "veg": "Sabzi Chunein", "price": "Aaj Ka Daam", "graph": "7 Din Ka Daam Trend", "shop": "Dukaan Se Kharidein", "per": " / Kg", "climate": "🌦️ Aaj Ka Mausam", "reason": "📈 Daam Badalne Ka Kaaran", "tip": "💡 Tip"},
}

lang_choice = st.sidebar.selectbox("Language / Mozhi", ["Tamil", "English", "Telugu", "Malayalam", "Kannada", "Hindi"])
T = LANG[lang_choice]

city = st.sidebar.selectbox(T["city"], ["Chennai", "Madurai", "Coimbatore", "Trichy", "Salem", "Erode", "Tirunelveli"])
city_price = {"Chennai": 1.0, "Madurai": 0.9, "Coimbatore": 0.95, "Trichy": 0.88, "Salem": 0.85, "Erode": 0.82, "Tirunelveli": 0.87}

# --- CLIMATE DATA ---
climate_data = {
    "Chennai": "32°C, Humid, Light Rain Chance - Veyil adhigam",
    "Madurai": "33°C, Veyil, Dry - Veyil adhigam",
    "Coimbatore": "29°C, Pleasant, Cloudy - Nalla Climate",
    "Trichy": "32°C, Hot & Humid",
    "Salem": "30°C, Pleasant, Light Breeze",
    "Erode": "31°C, Hot, Dry",
    "Tirunelveli": "31°C, Windy, Light Rain"
}

# --- VEG DATA + REASON ---
veg_data = {
    "Onion (Vengayam)": (32, "Mazhai kaaranamaaga Supply kurainthathaal vilai uyarnthullathu."),
    "Tomato (Thakkali)": (28, "Pudhu Varaththu vanthathaal vilai kurainthullathu."),
    "Potato (Urulaikizhangu)": (40, "Veliyoorilirundhu varuvathaal Transport selavu adhigam."),
    "Carrot (Carrot)": (45, "Ooty la Mazhai kaaranamaaga vilai konjam uyarnthullathu."),
    "Brinjal (Kathirikkai)": (35, "Local la nalla vilaischal - Vilai stable."),
    "Ladies Finger (Vendakkai)": (30, "Demand adhigam aana Supply normal."),
    "Cabbage (Muttai Kosu)": (22, "Season time - Nalla Supply, Vilai kuravu."),
    "Beans (Beans)": (55, "Hill Station la Mazhai - Supply kuravu."),
    "Beetroot": (38, "Stable Supply."),
    "Cauliflower": (30, "Season - Vilai kurainthullathu."),
}

st.title(T["title"])
st.write(T["subtitle"])
st.divider()

veg_name = st.selectbox(T["veg"], list(veg_data.keys()))
base_price, reason_text = veg_data[veg_name]
final_price = int(base_price * city_price[city])

col1, col2 = st.columns(2)
with col1:
    st.metric(label=f"{veg_name} - {city}", value=f"₹{final_price} {T['per']}")
    st.success(f"✅ {T['price']}: ₹{final_price}")
    st.info(f"{T['climate']}: {climate_data[city]}")
    st.warning(f"{T['reason']}: {reason_text}")
    st.button(f"🛒 {T['shop']}")

with col2:
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph"])
    st.plotly_chart(fig, use_container_width=True)
