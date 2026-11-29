import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- TRANSLATIONS ---
LANG = {
    "Tamil": {"title": "🥬 VELAAN - Unave Paadhukaappu", "subtitle": "Dhinamum Unmaiyaana Vilaiyil Saththana Unavu!", "city": "Nagaraththai Thervu Seyyavum", "veg": "Kaaikari Thervu Seyyavum", "price": "Indru Vilai", "graph": "7 Naal Vilai Nilai", "shop": "Kadail Vangavum", "per": " / Kg", "climate": "🌦️ Indru Climate", "reason": "📈 Vilai Maara Kaaranam"},
    "English": {"title": "🥬 VELAAN - Food Security", "subtitle": "Healthy Food at Daily Fair Price!", "city": "Select City", "veg": "Select Vegetable", "price": "Today's Price", "graph": "7 Days Price Trend", "shop": "Buy in Shop", "per": " / Kg", "climate": "🌦️ Today's Climate", "reason": "📈 Reason for Price Change"},
    "Telugu": {"title": "🥬 VELAAN - Aahara Bhadratu", "subtitle": "Roju Sariyaina Dhara lo Aarogyakaramaina Aharam!", "city": "Nagaranni Enchukondi", "veg": "Kooragayalu Enchukondi", "price": "Ee Roju Dhara", "graph": "7 Rojula Dhara Trend", "shop": "Shop lo Konandi", "per": " / Kg", "climate": "🌦️ Ee Roju Vathavaranam", "reason": "📈 Dhara Maarina Kaaranam"},
    "Malayalam": {"title": "🥬 VELAAN - Bhashya Suraksha", "subtitle": "Dhinavum Nyayamayamaya Vilayil Arogya Bhakshanam!", "city": "Nagarathil Theranjedukkuka", "veg": "Pachakkari Theranjedukkuka", "price": "Innu Vila", "graph": "7 Divasathe Vila", "shop": "Kadayil Ninnu Vanguka", "per": " / Kg", "climate": "🌦️ Innu Kalavastha", "reason": "📈 Vila Maarunna Kaaranam"},
    "Kannada": {"title": "🥬 VELAAN - Aahara Suraksha", "subtitle": "Prathidina Nyayavada Belelyalli Arogyakara Aahara!", "city": "Nagaravannu Aayke Maadi", "veg": "Tharakari Aayke Maadi", "price": "Indu Bele", "graph": "7 Dina Bele Trend", "shop": "Angadiyalli Kharidisi", "per": " / Kg", "climate": "🌦️ Indu Havaamaana", "reason": "📈 Bele Badalavane Kaarana"},
    "Hindi": {"title": "🥬 VELAAN - Khadya Suraksha", "subtitle": "Roz Sahi Daam Par Swasth Bhojan!", "city": "Shahar Chunein", "veg": "Sabzi Chunein", "price": "Aaj Ka Daam", "graph": "7 Din Ka Daam Trend", "shop": "Dukaan Se Kharidein", "per": " / Kg", "climate": "🌦️ Aaj Ka Mausam", "reason": "📈 Daam Badalne Ka Kaaran"},
}

lang_choice = st.sidebar.selectbox("Language / Mozhi", ["Tamil", "English", "Telugu", "Malayalam", "Kannada", "Hindi"])
T = LANG[lang_choice]

city = st.sidebar.selectbox(T["city"], ["Chennai", "Madurai", "Coimbatore", "Trichy", "Salem", "Erode", "Tirunelveli"])
city_price = {"Chennai": 1.0, "Madurai": 0.9, "Coimbatore": 0.95, "Trichy": 0.88, "Salem": 0.85, "Erode": 0.82, "Tirunelveli": 0.87}

# --- CLIMATE - ELLA LANGUAGE LAYUM ---
CLIMATE = {
    "Chennai": {"Tamil": "32°C, Veyil Adhigam, Light Mazhai Vaippu", "English": "32°C, Humid, Light Rain Chance, Very Hot", "Telugu": "32°C, Vedi, Light Vaanaku Avakasam", "Malayalam": "32°C, Choodu, Light Mazha Sadhyatha", "Kannada": "32°C, Bisi, Light Male Sadhyathe", "Hindi": "32°C, Garmi, Halki Baarish Ki Sambhavna"},
    "Madurai": {"Tamil": "33°C, Veyil, Dry", "English": "33°C, Hot, Dry", "Telugu": "33°C, Vedi, Podi", "Malayalam": "33°C, Choodu, Varandu", "Kannada": "33°C, Bisi, Ona", "Hindi": "33°C, Garmi, Sookha"},
    "Coimbatore": {"Tamil": "29°C, Nalla Climate, Cloudy", "English": "29°C, Pleasant, Cloudy", "Telugu": "29°C, Manchi Vathavaranam, Megham", "Malayalam": "29°C, Nalla Kalavastha, Megham", "Kannada": "29°C, Olle Havaamaana, Moda", "Hindi": "29°C, Achha Mausam, Badal"},
    "Trichy": {"Tamil": "32°C, Veyil & Humidity", "English": "32°C, Hot & Humid", "Telugu": "32°C, Vedi & Humidity", "Malayalam": "32°C, Choodu & Humidity", "Kannada": "32°C, Bisi & Humidity", "Hindi": "32°C, Garmi & Nami"},
    "Salem": {"Tamil": "30°C, Nalla Kaatru", "English": "30°C, Pleasant, Light Breeze", "Telugu": "30°C, Manchi Gaali", "Malayalam": "30°C, Nalla Kaatru", "Kannada": "30°C, Olle Gaali", "Hindi": "30°C, Achhi Hawa"},
    "Erode": {"Tamil": "31°C, Veyil, Dry", "English": "31°C, Hot, Dry", "Telugu": "31°C, Vedi, Podi", "Malayalam": "31°C, Choodu, Varandu", "Kannada": "31°C, Bisi, Ona", "Hindi": "31°C, Garmi, Sookha"},
    "Tirunelveli": {"Tamil": "31°C, Kaatru, Light Mazhai", "English": "31°C, Windy, Light Rain", "Telugu": "31°C, Gaali, Light Vaanam", "Malayalam": "31°C, Kaatru, Light Mazha", "Kannada": "31°C, Gaali, Light Male", "Hindi": "31°C, Hawa, Halki Baarish"},
}

# --- REASON - ELLA LANGUAGE LAYUM ---
REASON = {
    "Onion (Vengayam)": {"Tamil": "Mazhai kaaranamaaga Supply kurainthathaal vilai uyarnthullathu.", "English": "Price increased due to low supply because of rain.", "Telugu": "Vaanavalla Supply thaggadam valla Dhara perigindi.", "Malayalam": "Mazha kaaranam Supply kuranjathinal Vila uyarnnu.", "Kannada": "Male kaaranadinda Supply kadimeyagi Bele heride.", "Hindi": "Baarish ke kaaran Supply kam hone se Daam badha hai."},
    "Tomato (Thakkali)": {"Tamil": "Pudhu Varaththu vanthathaal vilai kurainthullathu.", "English": "Price decreased due to new arrival.", "Telugu": "Kotha Varathu vachadam valla Dhara thaggindi.", "Malayalam": "Puthiya Varavu vanathinal Vila kuranju.", "Kannada": "Hosa Varavu bandiddarinda Bele kadimeyagide.", "Hindi": "Nayi Aamad se Daam kam hua hai."},
    "Potato (Urulaikizhangu)": {"Tamil": "Veliyoorilirundhu varuvathaal Transport selavu adhigam.", "English": "Transport cost is high as it comes from other states.", "Telugu": "Verre State nundi vasthundi kabatti Transport ekkuva.", "Malayalam": "Mattu State il ninnu varunnathinal Transport kooduthal.", "Kannada": "Bere State inda baruvudarinda Transport jasthi.", "Hindi": "Dusre State se aane se Transport kharcha zyada hai."},
    "Carrot (Carrot)": {"Tamil": "Ooty la Mazhai kaaranamaaga vilai uyarnthullathu.", "English": "Price increased due to rain in Ooty.", "Telugu": "Ooty lo Vaanavalla Dhara perigindi.", "Malayalam": "Ooty il Mazha kaaranam Vila uyarnnu.", "Kannada": "Ooty alli Male kaaranadinda Bele heride.", "Hindi": "Ooty me Baarish ke kaaran Daam badha hai."},
    "Brinjal (Kathirikkai)": {"Tamil": "Local la nalla vilaischal - Vilai stable.", "English": "Good local harvest - Price stable.", "Telugu": "Local lo manchi pantalu - Dhara stable.", "Malayalam": "Local il nalla vilavu - Vila stable.", "Kannada": "Local alli olle bele - Bele stable.", "Hindi": "Local me achhi fasal - Daam stable hai."},
    "Ladies Finger (Vendakkai)": {"Tamil": "Demand adhigam aana Supply normal.", "English": "Demand is high but Supply is normal.", "Telugu": "Demand ekkuva kani Supply normal.", "Malayalam": "Demand kooduthal pakshe Supply normal.", "Kannada": "Demand jasthi aadre Supply normal.", "Hindi": "Demand zyada hai par Supply normal hai."},
    "Cabbage (Muttai Kosu)": {"Tamil": "Season time - Nalla Supply, Vilai kuravu.", "English": "Season time - Good supply, Low price.", "Telugu": "Season time - Manchi Supply, Thakkuva Dhara.", "Malayalam": "Season time - Nalla Supply, Kurava Vila.", "Kannada": "Season time - Olle Supply, Kadime Bele.", "Hindi": "Season time - Achha Supply, Kam Daam."},
    "Beans (Beans)": {"Tamil": "Hill Station la Mazhai - Supply kuravu.", "English": "Rain in Hill Station - Low supply.", "Telugu": "Hill Station lo Vaanam - Thakkuva Supply.", "Malayalam": "Hill Station il Mazha - Kurava Supply.", "Kannada": "Hill Station alli Male - Kadime Supply.", "Hindi": "Hill Station me Baarish - Kam Supply."},
    "Beetroot": {"Tamil": "Supply stable ah irukku.", "English": "Supply is stable.", "Telugu": "Supply stable ga undi.", "Malayalam": "Supply stable aanu.", "Kannada": "Supply stable agide.", "Hindi": "Supply stable hai."},
    "Cauliflower": {"Tamil": "Season - Vilai kurainthullathu.", "English": "Season - Price decreased.", "Telugu": "Season - Dhara thaggindi.", "Malayalam": "Season - Vila kuranju.", "Kannada": "Season - Bele kadimeyagide.", "Hindi": "Season - Daam kam hua hai."},
}

veg_price = {"Onion (Vengayam)": 32, "Tomato (Thakkali)": 28, "Potato (Urulaikizhangu)": 40, "Carrot (Carrot)": 45, "Brinjal (Kathirikkai)": 35, "Ladies Finger (Vendakkai)": 30, "Cabbage (Muttai Kosu)": 22, "Beans (Beans)": 55, "Beetroot": 38, "Cauliflower": 30}

st.title(T["title"])
st.write(T["subtitle"])
st.divider()

veg_name = st.selectbox(T["veg"], list(veg_price.keys()))
base_price = veg_price[veg_name]
final_price = int(base_price * city_price[city])

col1, col2 = st.columns(2)
with col1:
    st.metric(label=f"{veg_name} - {city}", value=f"₹{final_price} {T['per']}")
    st.success(f"✅ {T['price']}: ₹{final_price}")
    st.info(f"{T['climate']}: {CLIMATE[city][lang_choice]}")
    st.warning(f"{T['reason']}: {REASON[veg_name][lang_choice]}")
    st.button(f"🛒 {T['shop']}")

with col2:
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph"])
    st.plotly_chart(fig, use_container_width=True)
