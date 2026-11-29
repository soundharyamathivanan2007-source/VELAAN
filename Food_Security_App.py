import streamlit as st
import pandas as pd
import plotly.express as px
from gtts import gTTS
from pydub import AudioSegment
import io

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# AI VOICE LANG - Roman Text ku English Voice thaan Nalla Kekkum
VOICE_LANG = {"Tamil": "ta", "Tanglish": "en", "English": "en", "Telugu": "te", "Telugu English": "en", "Malayalam": "ml", "Manglish": "en", "Kannada": "kn", "Kannada English": "en", "Hindi": "hi", "Hinglish": "en"}

LANG = {
 "Tamil": {"title": "🥬 VELAAN - Unave Paadhukaappu", "subtitle": "Dhinamum Nyaayamana Vilaiyil Arokiyamana Unavu!", "city_label": "Nagarathai Thervu Seyyavum", "veg_label": "Kaaikari Thervu Seyyavum", "price": "Indru Vilai", "graph": "7 Naal Vilai Nilai", "shop": "Kadail Vangavum", "per": "/ Kg", "climate": "🌦️ Indru Climate", "reason": "📈 Vilai Maara Kaaranam", "ai_btn": "🎙️ AI Pesattum - 1 Nimisham Kelunga", "ai_listen": "🎧 AI Pesudhu... Kelunga!", "days": ["Thingal","Sevvai","Pudhan","Viyazhan","Velli","Sani","Nyayiru"]},
 "Tanglish": {"title": "🥬 VELAAN - Unave Paadhukaappu", "subtitle": "Dhinamum Nyaayamana Vilaiyil Arokiyamana Unavu!", "city_label": "Nagarathai Thervu Seyyavum", "veg_label": "Kaaikari Thervu Seyyavum", "price": "Indru Vilai", "graph": "7 Naal Vilai Nilai", "shop": "Kadail Vangavum", "per": "/ Kg", "climate": "🌦️ Indru Climate", "reason": "📈 Vilai Maara Kaaranam", "ai_btn": "🎙️ AI Pesattum - 1 Nimisham Kelunga", "ai_listen": "🎧 AI Pesudhu... Kelunga!", "days": ["Thingal","Sevvai","Pudhan","Viyazhan","Velli","Sani","Nyayiru"]},
 "English": {"title": "🥬 VELAAN - Food Security", "subtitle": "Healthy Food at Daily Fair Price!", "city_label": "Select City", "veg_label": "Select Vegetable", "price": "Today Price", "graph": "7 Days Price Trend", "shop": "Buy in Shop", "per": " / Kg", "climate": "🌦️ Today Climate", "reason": "📈 Reason for Price Change", "ai_btn": "🎙️ Let AI Speak - Listen for 1 Minute", "ai_listen": "🎧 AI is Speaking... Listen!", "days": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]},
 "Telugu": {"title": "🥬 VELAAN - Aahara Bhadhratha", "subtitle": "Roju Sariyaina Dhara lo Arogyakaramaina Aaharam!", "city_label": "Nagaram Enchukondi", "veg_label": "Kooraagayalu Enchukondi", "price": "Ee Roju Dhara", "graph": "7 Rojula Dhara Trend", "shop": "Shop lo Konandi", "per": " / Kg", "climate": "🌦️ Ee Roju Vathavaranam", "reason": "📈 Dhara Maarina Kaaranam", "ai_btn": "🎙️ AI Maatladanivvandi - 1 Nimisham Vinandi", "ai_listen": "🎧 AI Maatladuthondhi... Vinandi!", "days": ["Soma","Mangal","Budha","Guru","Shukra","Shani","Aadhi"]},
 "Telugu English": {"title": "🥬 VELAAN - Aahara Bhadhratha", "subtitle": "Roju Sariyaina Dhara lo Arogyakaramaina Aaharam!", "city_label": "Nagaram Enchukondi", "veg_label": "Kooraagayalu Enchukondi", "price": "Ee Roju Dhara", "graph": "7 Rojula Dhara Trend", "shop": "Shop lo Konandi", "per": " / Kg", "climate": "🌦️ Ee Roju Vathavaranam", "reason": "📈 Dhara Maarina Kaaranam", "ai_btn": "🎙️ AI Maatladanivvandi - 1 Nimisham Vinandi", "ai_listen": "🎧 AI Maatladuthondhi... Vinandi!", "days": ["Soma","Mangal","Budha","Guru","Shukra","Shani","Aadhi"]},
 "Malayalam": {"title": "🥬 VELAAN - Bhakshya Suraksha", "subtitle": "Dhinavum Nyayamayamaya Vilayil Arogya Bhakshanam!", "city_label": "Nagaram Therenjedukkuka", "veg_label": "Pachakkari Therenjedukkuka", "price": "Innu Vila", "graph": "7 Divasathe Vila", "shop": "Kadayil Ninnu Vanguka", "per": " / Kg", "climate": "🌦️ Innu Kalavastha", "reason": "📈 Vila Maarunna Kaaranam", "ai_btn": "🎙️ AI Samsarikkate - 1 Minute Kelkku", "ai_listen": "🎧 AI Samsarikkunnu... Kelkku!", "days": ["Thingal","Chovva","Budhan","Vyazham","Velli","Shani","Nyayar"]},
 "Manglish": {"title": "🥬 VELAAN - Bhakshya Suraksha", "subtitle": "Dhinavum Nyayamayamaya Vilayil Arogya Bhakshanam!", "city_label": "Nagaram Therenjedukkuka", "veg_label": "Pachakkari Therenjedukkuka", "price": "Innu Vila", "graph": "7 Divasathe Vila", "shop": "Kadayil Ninnu Vanguka", "per": " / Kg", "climate": "🌦️ Innu Kalavastha", "reason": "📈 Vila Maarunna Kaaranam", "ai_btn": "🎙️ AI Samsarikkate - 1 Minute Kelkku", "ai_listen": "🎧 AI Samsarikkunnu... Kelkku!", "days": ["Thingal","Chovva","Budhan","Vyazham","Velli","Shani","Nyayar"]},
 "Kannada": {"title": "🥬 VELAAN - Aahara Surakshe", "subtitle": "Prathidhina Nyayavada Bele yalli Arogyakara Aahara!", "city_label": "Nagara Aayke Maadi", "veg_label": "Tharakari Aayke Maadi", "price": "Indhina Bele", "graph": "7 Dhina Bele Trend", "shop": "Angadiyalli Kharidhisi", "per": " / Kg", "climate": "🌦️ Indhina Havamana", "reason": "📈 Bele Badalagalu Kaarana", "ai_btn": "🎙️ AI Maathanaadali - 1 Nimisha Keli", "ai_listen": "🎧 AI Maathanaaduthidhe... Keli!", "days": ["Soma","Mangala","Budha","Guru","Shukra","Shani","Bhanu"]},
 "Kannada English": {"title": "🥬 VELAAN - Aahara Surakshe", "subtitle": "Prathidhina Nyayavada Bele yalli Arogyakara Aahara!", "city_label": "Nagara Aayke Maadi", "veg_label": "Tharakari Aayke Maadi", "price": "Indhina Bele", "graph": "7 Dhina Bele Trend", "shop": "Angadiyalli Kharidhisi", "per": " / Kg", "climate": "🌦️ Indhina Havamana", "reason": "📈 Bele Badalagalu Kaarana", "ai_btn": "🎙️ AI Maathanaadali - 1 Nimisha Keli", "ai_listen": "🎧 AI Maathanaaduthidhe... Keli!", "days": ["Soma","Mangala","Budha","Guru","Shukra","Shani","Bhanu"]},
 "Hindi": {"title": "🥬 VELAAN - Khadya Suraksha", "subtitle": "Roz Sahi Daam Par Swasth Bhojan!", "city_label": "Sheher Chune", "veg_label": "Sabzi Chune", "price": "Aaj Ka Daam", "graph": "7 Din Ka Daam Trend", "shop": "Dukaan Se Kharide", "per": " / Kg", "climate": "🌦️ Aaj Ka Mausam", "reason": "📈 Daam Badalne Ka Kaaran", "ai_btn": "🎙️ AI Ko Bolne Do - 1 Minute Sune", "ai_listen": "🎧 AI Bol Raha Hai... Suniye!", "days": ["Som","Mangal","Budh","Guru","Shukr","Shani","Ravi"]},
 "Hinglish": {"title": "🥬 VELAAN - Khadya Suraksha", "subtitle": "Roz Sahi Daam Par Swasth Bhojan!", "city_label": "Sheher Chune", "veg_label": "Sabzi Chune", "price": "Aaj Ka Daam", "graph": "7 Din Ka Daam Trend", "shop": "Dukaan Se Kharide", "per": " / Kg", "climate": "🌦️ Aaj Ka Mausam", "reason": "📈 Daam Badalne Ka Kaaran", "ai_btn": "🎙️ AI Ko Bolne Do - 1 Minute Sune", "ai_listen": "🎧 AI Bol Raha Hai... Suniye!", "days": ["Som","Mangal","Budh","Guru","Shukr","Shani","Ravi"]},
}

CITIES = {
 "Chennai": {"Tamil": "Chennai", "Tanglish": "Chennai", "English": "Chennai", "Telugu": "Chennai", "Telugu English": "Chennai", "Malayalam": "Chennai", "Manglish": "Chennai", "Kannada": "Chennai", "Kannada English": "Chennai", "Hindi": "Chennai", "Hinglish": "Chennai"},
 "Madurai": {"Tamil": "Madurai", "Tanglish": "Madurai", "English": "Madurai", "Telugu": "Madhurai", "Telugu English": "Madhurai", "Malayalam": "Madhurai", "Manglish": "Madhurai", "Kannada": "Madhurai", "Kannada English": "Madhurai", "Hindi": "Madurai", "Hinglish": "Madurai"},
 "Coimbatore": {"Tamil": "Coimbatore", "Tanglish": "Coimbatore", "English": "Coimbatore", "Telugu": "Coimbatore", "Telugu English": "Coimbatore", "Malayalam": "Coimbatore", "Manglish": "Coimbatore", "Kannada": "Coimbatore", "Kannada English": "Coimbatore", "Hindi": "Coimbatore", "Hinglish": "Coimbatore"},
 "Trichy": {"Tamil": "Trichy", "Tanglish": "Trichy", "English": "Trichy", "Telugu": "Trichy", "Telugu English": "Trichy", "Malayalam": "Trichy", "Manglish": "Trichy", "Kannada": "Trichy", "Kannada English": "Trichy", "Hindi": "Trichy", "Hinglish": "Trichy"},
 "Salem": {"Tamil": "Salem", "Tanglish": "Salem", "English": "Salem", "Telugu": "Salem", "Telugu English": "Salem", "Malayalam": "Salem", "Manglish": "Salem", "Kannada": "Salem", "Kannada English": "Salem", "Hindi": "Salem", "Hinglish": "Salem"},
 "Erode": {"Tamil": "Erode", "Tanglish": "Erode", "English": "Erode", "Telugu": "Erode", "Telugu English": "Erode", "Malayalam": "Erode", "Manglish": "Erode", "Kannada": "Erode", "Kannada English": "Erode", "Hindi": "Erode", "Hinglish": "Erode"},
 "Tirunelveli": {"Tamil": "Tirunelveli", "Tanglish": "Tirunelveli", "English": "Tirunelveli", "Telugu": "Tirunelveli", "Telugu English": "Tirunelveli", "Malayalam": "Tirunelveli", "Manglish": "Tirunelveli", "Kannada": "Tirunelveli", "Kannada English": "Tirunelveli", "Hindi": "Tirunelveli", "Hinglish": "Tirunelveli"},
}

VEGS = {
 "onion": {"Tamil": "Vengayam", "Tanglish": "Vengayam", "English": "Onion", "Telugu": "Ullipayalu", "Telugu English": "Ullipayalu", "Malayalam": "Savala", "Manglish": "Savala", "Kannada": "Eerulli", "Kannada English": "Eerulli", "Hindi": "Pyaaz", "Hinglish": "Pyaaz", "price": 32},
 "tomato": {"Tamil": "Thakkali", "Tanglish": "Thakkali", "English": "Tomato", "Telugu": "Tamata", "Telugu English": "Tamata", "Malayalam": "Thakkali", "Manglish": "Thakkali", "Kannada": "Tomato", "Kannada English": "Tomato", "Hindi": "Tamatar", "Hinglish": "Tamatar", "price": 28},
 "potato": {"Tamil": "Urulaikizhangu", "Tanglish": "Urulaikizhangu", "English": "Potato", "Telugu": "Bangaladumpa", "Telugu English": "Bangaladumpa", "Malayalam": "Urulakizhangu", "Manglish": "Urulakizhangu", "Kannada": "Aalugadde", "Kannada English": "Aalugadde", "Hindi": "Aloo", "Hinglish": "Aloo", "price": 40},
 "carrot": {"Tamil": "Carrot", "Tanglish": "Carrot", "English": "Carrot", "Telugu": "Carrot", "Telugu English": "Carrot", "Malayalam": "Carrot", "Manglish": "Carrot", "Kannada": "Carrot", "Kannada English": "Carrot", "Hindi": "Gajar", "Hinglish": "Gajar", "price": 45},
 "brinjal": {"Tamil": "Kathirikkai", "Tanglish": "Kathirikkai", "English": "Brinjal", "Telugu": "Vankaya", "Telugu English": "Vankaya", "Malayalam": "Vazhuthana", "Manglish": "Vazhuthana", "Kannada": "Badanekayi", "Kannada English": "Badanekayi", "Hindi": "Baingan", "Hinglish": "Baingan", "price": 35},
 "ladiesfinger": {"Tamil": "Vendakkai", "Tanglish": "Vendakkai", "English": "Ladies Finger", "Telugu": "Bendakaya", "Telugu English": "Bendakaya", "Malayalam": "Vendakka", "Manglish": "Vendakka", "Kannada": "Bendekayi", "Kannada English": "Bendekayi", "Hindi": "Bhindi", "Hinglish": "Bhindi", "price": 30},
 "cabbage": {"Tamil": "Muttai Kosu", "Tanglish": "Muttai Kosu", "English": "Cabbage", "Telugu": "Cabbage", "Telugu English": "Cabbage", "Malayalam": "Cabbage", "Manglish": "Cabbage", "Kannada": "Ele Kosu", "Kannada English": "Ele Kosu", "Hindi": "Patta Gobhi", "Hinglish": "Patta Gobhi", "price": 22},
 "beans": {"Tamil": "Beans", "Tanglish": "Beans", "English": "Beans", "Telugu": "Beans", "Telugu English": "Beans", "Malayalam": "Beans", "Manglish": "Beans", "Kannada": "Beans", "Kannada English": "Beans", "Hindi": "Beans", "Hinglish": "Beans", "price": 55},
}

CLIMATE = {
 "Chennai": {"Tamil": "32 Degree, Veyil Adhigam, Lesa Mazhai Vaippu", "Tanglish": "32 Degree, Veyil Adhigam, Lesa Mazhai Vaippu", "English": "32 Degree, Very Hot, Light Rain Chance", "Telugu": "32 Degree, Vedi Ekkuva, Thelikapati Vaana", "Telugu English": "32 Degree, Vedi Ekkuva, Thelikapati Vaana", "Malayalam": "32 Degree, Choodu Kooduthal, Cheriya Mazha Sadhyatha", "Manglish": "32 Degree, Choodu Kooduthal, Cheriya Mazha Sadhyatha", "Kannada": "32 Degree, Bisi Jasthi, Sanna Male Sadhyathe", "Kannada English": "32 Degree, Bisi Jasthi, Sanna Male Sadhyathe", "Hindi": "32 Degree, Bahut Garmi, Halki Baarish", "Hinglish": "32 Degree, Bahut Garmi, Halki Baarish"},
 "Madurai": {"Tamil": "33 Degree, Veyil, Varandu", "Tanglish": "33 Degree, Veyil, Varandu", "English": "33 Degree, Hot, Dry", "Telugu": "33 Degree, Vedi, Podi", "Telugu English": "33 Degree, Vedi, Podi", "Malayalam": "33 Degree, Choodu, Varandathu", "Manglish": "33 Degree, Choodu, Varandathu", "Kannada": "33 Degree, Bisi, Ona", "Kannada English": "33 Degree, Bisi, Ona", "Hindi": "33 Degree, Garmi, Sookha", "Hinglish": "33 Degree, Garmi, Sookha"},
 "Coimbatore": {"Tamil": "29 Degree, Nalla Climate, Megamootam", "Tanglish": "29 Degree, Nalla Climate, Megamootam", "English": "29 Degree, Pleasant, Cloudy", "Telugu": "29 Degree, Manchi Vathavaranam, Megham", "Telugu English": "29 Degree, Manchi Vathavaranam, Megham", "Malayalam": "29 Degree, Nalla Kalavastha, Megham", "Manglish": "29 Degree, Nalla Kalavastha, Megham", "Kannada": "29 Degree, Olle Havamana, Moda", "Kannada English": "29 Degree, Olle Havamana, Moda", "Hindi": "29 Degree, Achha Mausam, Baadal", "Hinglish": "29 Degree, Achha Mausam, Baadal"},
 "Trichy": {"Tamil": "32 Degree, Veyil Mattum Eerappadham", "Tanglish": "32 Degree, Veyil Mattum Eerappadham", "English": "32 Degree, Hot and Humid", "Telugu": "32 Degree, Vedi Mariyu Themo", "Telugu English": "32 Degree, Vedi Mariyu Themo", "Malayalam": "32 Degree, Choodu, Eerppam", "Manglish": "32 Degree, Choodu, Eerppam", "Kannada": "32 Degree, Bisi Mattu Theva", "Kannada English": "32 Degree, Bisi Mattu Theva", "Hindi": "32 Degree, Garmi Aur Nami", "Hinglish": "32 Degree, Garmi Aur Nami"},
 "Salem": {"Tamil": "30 Degree, Nalla Kaatru", "Tanglish": "30 Degree, Nalla Kaatru", "English": "30 Degree, Pleasant, Light Breeze", "Telugu": "30 Degree, Manchi Gali", "Telugu English": "30 Degree, Manchi Gali", "Malayalam": "30 Degree, Nalla Kaatt", "Manglish": "30 Degree, Nalla Kaatt", "Kannada": "30 Degree, Olle Gali", "Kannada English": "30 Degree, Olle Gali", "Hindi": "30 Degree, Achhi Hawa", "Hinglish": "30 Degree, Achhi Hawa"},
 "Erode": {"Tamil": "31 Degree, Veyil, Varandu", "Tanglish": "31 Degree, Veyil, Varandu", "English": "31 Degree, Hot, Dry", "Telugu": "31 Degree, Vedi, Podi", "Telugu English": "31 Degree, Vedi, Podi", "Malayalam": "31 Degree, Choodu, Varandathu", "Manglish": "31 Degree, Choodu, Varandathu", "Kannada": "31 Degree, Bisi, Ona", "Kannada English": "31 Degree, Bisi, Ona", "Hindi": "31 Degree, Garmi, Sookha", "Hinglish": "31 Degree, Garmi, Sookha"},
 "Tirunelveli": {"Tamil": "31 Degree, Kaatru, Lesa Mazhai", "Tanglish": "31 Degree, Kaatru, Lesa Mazhai", "English": "31 Degree, Windy, Light Rain", "Telugu": "31 Degree, Gali, Thelikapati Vaana", "Telugu English": "31 Degree, Gali, Thelikapati Vaana", "Malayalam": "31 Degree, Kaatt, Cheriya Mazha", "Manglish": "31 Degree, Kaatt, Cheriya Mazha", "Kannada": "31 Degree, Gali, Sanna Male", "Kannada English": "31 Degree, Gali, Sanna Male", "Hindi": "31 Degree, Hawa, Halki Baarish", "Hinglish": "31 Degree, Hawa, Halki Baarish"},
}

REASON = {
 "onion": {"Tamil": "Mazhai Kaaranama Supply Kurainjadhaala Vilai Uyarnthulladhu.", "Tanglish": "Mazhai Kaaranama Supply Kurainjadhaala Vilai Uyarnthulladhu.", "English": "Price increased due to low supply because of rain.", "Telugu": "Vaanavalla Supply Thaggadam Valla Dhara Perigindhi.", "Telugu English": "Vaanavalla Supply Thaggadam Valla Dhara Perigindhi.", "Malayalam": "Mazha Kaaranam Supply Kuranjathinal Vila Koodi.", "Manglish": "Mazha Kaaranam Supply Kuranjathinal Vila Koodi.", "Kannada": "Male Kaarana Supply Kammiyagi Bele Eridhe.", "Kannada English": "Male Kaarana Supply Kammiyagi Bele Eridhe.", "Hindi": "Baarish Ke Kaaran Supply Kam Hone Se Daam Badha Hai.", "Hinglish": "Baarish Ke Kaaran Supply Kam Hone Se Daam Badha Hai."},
 "tomato": {"Tamil": "Pudhu Varathu Vandhadhaala Vilai Kurainthulladhu.", "Tanglish": "Pudhu Varathu Vandhadhaala Vilai Kurainthulladhu.", "English": "Price decreased due to new arrival.", "Telugu": "Kotha Varathu Ravdam Valla Dhara Thaggindhi.", "Telugu English": "Kotha Varathu Ravdam Valla Dhara Thaggindhi.", "Malayalam": "Puthiya Varavu Vandhathinal Vila Kuranju.", "Manglish": "Puthiya Varavu Vandhathinal Vila Kuranju.", "Kannada": "Hosa Varavu Bandhidharindha Bele Kammiyagidhe.", "Kannada English": "Hosa Varavu Bandhidharindha Bele Kammiyagidhe.", "Hindi": "Nayi Aavak Se Daam Kam Hua Hai.", "Hinglish": "Nayi Aavak Se Daam Kam Hua Hai."},
 "potato": {"Tamil": "Veliyooril Irundhu Varuvadhaala Transport Selavu Adhigam.", "Tanglish": "Veliyooril Irundhu Varuvadhaala Transport Selavu Adhigam.", "English": "Transport cost is high as it comes from other states.", "Telugu": "Vere State Nunchi Vasthundhi Kabatti Transport Ekkuva.", "Telugu English": "Vere State Nunchi Vasthundhi Kabatti Transport Ekkuva.", "Malayalam": "Mattu State Il Ninnu Varunnathinal Transport Kooduthal.", "Manglish": "Mattu State Il Ninnu Varunnathinal Transport Kooduthal.", "Kannada": "Bere Rajyadindha Baruvudharindha Transport Jasthi.", "Kannada English": "Bere Rajyadindha Baruvudharindha Transport Jasthi.", "Hindi": "Doosre State Se Aane Se Transport Kharch Zyada Hai.", "Hinglish": "Doosre State Se Aane Se Transport Kharch Zyada Hai."},
 "carrot": {"Tamil": "Ootyil Mazhai Kaaranama Vilai Uyarnthulladhu.", "Tanglish": "Ootyil Mazhai Kaaranama Vilai Uyarnthulladhu.", "English": "Price increased due to rain in Ooty.", "Telugu": "Ooty lo Vaanavalla Dhara Perigindhi.", "Telugu English": "Ooty lo Vaanavalla Dhara Perigindhi.", "Malayalam": "Ootyil Mazha Kaaranam Vila Koodi.", "Manglish": "Ootyil Mazha Kaaranam Vila Koodi.", "Kannada": "Ootyalli Male Kaarana Bele Eridhe.", "Kannada English": "Ootyalli Male Kaarana Bele Eridhe.", "Hindi": "Ooty Me Baarish Ke Kaaran Daam Badha Hai.", "Hinglish": "Ooty Me Baarish Ke Kaaran Daam Badha Hai."},
 "brinjal": {"Tamil": "Ullooril Nalla Vilaischal - Vilai Nilaiyaanadhu.", "Tanglish": "Ullooril Nalla Vilaischal - Vilai Nilaiyaanadhu.", "English": "Good local harvest - Price stable.", "Telugu": "Local lo Manchi Pantalu - Dhara Stable.", "Telugu English": "Local lo Manchi Pantalu - Dhara Stable.", "Malayalam": "Localil Nalla Vilavu - Vila Sthiram.", "Manglish": "Localil Nalla Vilavu - Vila Sthiram.", "Kannada": "Localalli Olle Bele - Bele Sthira.", "Kannada English": "Localalli Olle Bele - Bele Sthira.", "Hindi": "Local Me Achhi Fasal - Daam Stable Hai.", "Hinglish": "Local Me Achhi Fasal - Daam Stable Hai."},
 "ladiesfinger": {"Tamil": "Thevai Adhigam Aanaal Supply Saadhaaranam.", "Tanglish": "Thevai Adhigam Aanaal Supply Saadhaaranam.", "English": "Demand is high but Supply is normal.", "Telugu": "Demand Ekkuva Kaani Supply Normal.", "Telugu English": "Demand Ekkuva Kaani Supply Normal.", "Malayalam": "Demand Kooduthal Pakshe Supply Normal.", "Manglish": "Demand Kooduthal Pakshe Supply Normal.", "Kannada": "Demand Jasthi Adhre Supply Normal.", "Kannada English": "Demand Jasthi Adhre Supply Normal.", "Hindi": "Demand Zyada Hai Par Supply Normal Hai.", "Hinglish": "Demand Zyada Hai Par Supply Normal Hai."},
 "cabbage": {"Tamil": "Season Neram - Nalla Supply, Vilai Kuraivu.", "Tanglish": "Season Neram - Nalla Supply, Vilai Kuraivu.", "English": "Season time - Good supply, Low price.", "Telugu": "Season Time - Manchi Supply, Thakkuva Dhara.", "Telugu English": "Season Time - Manchi Supply, Thakkuva Dhara.", "Malayalam": "Season Time - Nalla Supply, Kuranja Vila.", "Manglish": "Season Time - Nalla Supply, Kuranja Vila.", "Kannada": "Season Time - Olle Supply, Kammiya Bele.", "Kannada English": "Season Time - Olle Supply, Kammiya Bele.", "Hindi": "Season Time - Achha Supply, Kam Daam.", "Hinglish": "Season Time - Achha Supply, Kam Daam."},
 "beans": {"Tamil": "Malai Pagudhiyil Mazhai - Supply Kuraivu.", "Tanglish": "Malai Pagudhiyil Mazhai - Supply Kuraivu.", "English": "Rain in Hill Station - Low supply.", "Telugu": "Hill Station lo Vaanam - Thakkuva Supply.", "Telugu English": "Hill Station lo Vaanam - Thakkuva Supply.", "Malayalam": "Hill Stationil Mazha - Kuranja Supply.", "Manglish": "Hill Stationil Mazha - Kuranja Supply.", "Kannada": "Hill Stationalli Male - Kammiya Supply.", "Kannada English": "Hill Stationalli Male - Kammiya Supply.", "Hindi": "Hill Station Me Baarish - Kam Supply.", "Hinglish": "Hill Station Me Baarish - Kam Supply."},
}

AI_EXTRA = {
 "Tamil": "Vanakkam! VELAAN App ku Varuga! Indru Kaaikari Vanguradhukku Munna Vilaiyai Sari Paarthu Vangunga. Arokiyama Saapidunga, Magizhchiya Irunga!",
 "Tanglish": "Vanakkam! VELAAN App ku Varuga! Indru Kaaikari Vanguradhukku Munna Vilaiyai Sari Paarthu Vangunga. Arokiyama Saapidunga, Magizhchiya Irunga!",
 "English": "Hello! Welcome to VELAAN App! Before buying vegetables today, please check the price and buy wisely. Eat healthy, stay happy!",
 "Telugu": "Namaskaram! VELAAN App ku Swagatham! Ee Roju Kooraagayalu Kone Mundu Dhara Choosi Konandi. Arogyamga Thindi, Santhoshanga Undandi!",
 "Telugu English": "Namaskaram! VELAAN App ku Swagatham! Ee Roju Kooraagayalu Kone Mundu Dhara Choosi Konandi. Arogyamga Thindi, Santhoshanga Undandi!",
 "Malayalam": "Namaskaram! VELAAN Appilekku Swagatham! Innu Pachakkari Vangunnathinu Munbu Vila Parishodhichu Vanguka. Arogyathode Kazhikkuka, Santhoshathode Irikkuka!",
 "Manglish": "Namaskaram! VELAAN Appilekku Swagatham! Innu Pachakkari Vangunnathinu Munbu Vila Parishodhichu Vanguka. Arogyathode Kazhikkuka, Santhoshathode Irikkuka!",
 "Kannada": "Namaskara! VELAAN App ge Swagatha! Indhu Tharakari Khareedhisuvudhakku Munche Bele Pariseelisi Khareedhisi. Arogyavagi Thinni, Santhoshavaagiri!",
 "Kannada English": "Namaskara! VELAAN App ge Swagatha! Indhu Tharakari Khareedhisuvudhakku Munche Bele Pariseelisi Khareedhisi. Arogyavagi Thinni, Santhoshavaagiri!",
 "Hindi": "Namaste! VELAAN App Me Aapka Swagat Hai! Aaj Sabzi Kharidne Se Pehle Daam Dekhkar Kharide. Swasth Khaye, Khush Rahe!",
 "Hinglish": "Namaste! VELAAN App Me Aapka Swagat Hai! Aaj Sabzi Kharidne Se Pehle Daam Dekhkar Kharide. Swasth Khaye, Khush Rahe!",
}

lang_choice = st.sidebar.selectbox("Language", ["Tamil", "Tanglish", "English", "Telugu", "Telugu English", "Malayalam", "Manglish", "Kannada", "Kannada English", "Hindi", "Hinglish"])
T = LANG[lang_choice]

city_keys = list(CITIES.keys())
city_display = [CITIES[k][lang_choice] for k in city_keys]
city_sel_display = st.sidebar.selectbox(T["city_label"], city_display)
city_key = city_keys[city_display.index(city_sel_display)]
city_price = {"Chennai": 1.0, "Madurai": 0.9, "Coimbatore": 0.95, "Trichy": 0.88, "Salem": 0.85, "Erode": 0.82, "Tirunelveli": 0.87}

veg_keys = list(VEGS.keys())
veg_display = [VEGS[k][lang_choice] for k in veg_keys]
veg_sel_display = st.selectbox(T["veg_label"], veg_display)
veg_key = veg_keys[veg_display.index(veg_sel_display)]

base_price = VEGS[veg_key]["price"]
final_price = int(base_price * city_price[city_key])

st.title(T["title"])
st.write(T["subtitle"])
st.divider()

col1, col2 = st.columns(2)
with col1:
    st.metric(label=f"{veg_sel_display} - {city_sel_display}", value=f"Rs.{final_price} {T['per']}")
    st.success(f"✅ {T['price']}: Rs.{final_price}")
    st.info(f"{T['climate']}: {CLIMATE[city_key][lang_choice]}")
    st.warning(f"{T['reason']}: {REASON[veg_key][lang_choice]}")
    st.button(f"🛒 {T['shop']}")

    # --- AI VOICE - SUPER VEGAM 1.8x ---
    if st.button(T["ai_btn"]):
        speak_text = f"{AI_EXTRA[lang_choice]} {city_sel_display} {T['price']} {veg_sel_display} {final_price} {T['per']}. {T['climate']} {CLIMATE[city_key][lang_choice]}. {T['reason']} {REASON[veg_key][lang_choice]}. {AI_EXTRA[lang_choice]}"
        tts = gTTS(text=speak_text, lang=VOICE_LANG[lang_choice], slow=False)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        sound = AudioSegment.from_file(audio_bytes, format="mp3")
        fast_sound = sound.speedup(playback_speed=1.8)
        out = io.BytesIO()
        fast_sound.export(out, format="mp3")
        out.seek(0)
        st.success(T["ai_listen"])
        st.audio(out, format="audio/mp3")

with col2:
    days = T["days"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph"])
    st.plotly_chart(fig, use_container_width=True)
