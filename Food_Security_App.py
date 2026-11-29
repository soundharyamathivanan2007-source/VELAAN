import streamlit as st
import pandas as pd
import plotly.express as px
from gtts import gTTS
import io

st.set_page_config(page_title="VELAAN", page_icon="🥬", layout="wide")

# --- LANGUAGE CODES FOR AI VOICE ---
VOICE_LANG = {"Tamil": "ta", "English": "en", "Telugu": "te", "Malayalam": "ml", "Kannada": "kn", "Hindi": "hi"}

LANG = {
 "Tamil": {"title": "🥬 வேளாண் - உணவு பாதுகாப்பு", "subtitle": "தினமும் நியாயமான விலையில் ஆரோக்கியமான உணவு!", "city_label": "நகரத்தை தேர்வு செய்யவும்", "veg_label": "காய்கறி தேர்வு செய்யவும்", "price": "இன்று விலை", "graph": "7 நாள் விலை நிலை", "shop": "கடையில் வாங்கவும்", "per": "/ கிலோ", "climate": "🌦️ இன்று காலநிலை", "reason": "📈 விலை மாற காரணம்", "ai_btn": "🎙️ AI பேசட்டும் - 1 நிமிடம் கேளுங்கள்", "ai_listen": "🎧 AI பேசுகிறது... கேளுங்கள்!", "days": ["திங்கள்","செவ்வாய்","புதன்","வியாழன்","வெள்ளி","சனி","ஞாயிறு"]},
 "English": {"title": "🥬 VELAAN - Food Security", "subtitle": "Healthy Food at Daily Fair Price!", "city_label": "Select City", "veg_label": "Select Vegetable", "price": "Today's Price", "graph": "7 Days Price Trend", "shop": "Buy in Shop", "per": " / Kg", "climate": "🌦️ Today's Climate", "reason": "📈 Reason for Price Change", "ai_btn": "🎙️ Let AI Speak - Listen for 1 Minute", "ai_listen": "🎧 AI is Speaking... Listen!", "days": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]},
 "Telugu": {"title": "🥬 వేలాన్ - ఆహార భద్రత", "subtitle": "రోజూ సరైన ధరలో ఆరోగ్యకరమైన ఆహారం!", "city_label": "నగరం ఎంచుకోండి", "veg_label": "కూరగాయలు ఎంచుకోండి", "price": "ఈ రోజు ధర", "graph": "7 రోజుల ధర ట్రెండ్", "shop": "షాప్ లో కొనండి", "per": " / Kg", "climate": "🌦️ ఈ రోజు వాతావరణం", "reason": "📈 ధర మారిన కారణం", "ai_btn": "🎙️ AI మాట్లాడనివ్వండి - 1 నిమిషం వినండి", "ai_listen": "🎧 AI మాట్లాడుతోంది... వినండి!", "days": ["సోమ","మంగళ","బుధ","గురు","శుక్ర","శని","ఆది"]},
 "Malayalam": {"title": "🥬 വേളാൺ - ഭക്ഷ്യ സുരക്ഷ", "subtitle": "ദിനവും ന്യായമായ വിലയിൽ ആരോഗ്യ ഭക്ഷണം!", "city_label": "നഗരം തിരഞ്ഞെടുക്കുക", "veg_label": "പച്ചക്കറി തിരഞ്ഞെടുക്കുക", "price": "ഇന്നത്തെ വില", "graph": "7 ദിവസത്തെ വില", "shop": "കടയിൽ നിന്ന് വാങ്ങുക", "per": " / Kg", "climate": "🌦️ ഇന്നത്തെ കാലാവസ്ഥ", "reason": "📈 വില മാറാനുള്ള കാരണം", "ai_btn": "🎙️ AI സംസാരിക്കട്ടെ - 1 മിനിറ്റ് കേൾക്കുക", "ai_listen": "🎧 AI സംസാരിക്കുന്നു... കേൾക്കുക!", "days": ["തിങ്കൾ","ചൊവ്വ","ബുധൻ","വ്യാഴം","വെള്ളി","ശനി","ഞായർ"]},
 "Kannada": {"title": "🥬 ವೇಳಾಣ್ - ಆಹಾರ ಸುರಕ್ಷೆ", "subtitle": "ಪ್ರತಿದಿನ ನ್ಯಾಯವಾದ ಬೆಲೆಯಲ್ಲಿ ಆರೋಗ್ಯಕರ ಆಹಾರ!", "city_label": "ನಗರ ಆಯ್ಕೆ ಮಾಡಿ", "veg_label": "ತರಕಾರಿ ಆಯ್ಕೆ ಮಾಡಿ", "price": "ಇಂದಿನ ಬೆಲೆ", "graph": "7 ದಿನದ ಬೆಲೆ ಟ್ರೆಂಡ್", "shop": "ಅಂಗಡಿಯಲ್ಲಿ ಖರೀದಿಸಿ", "per": " / Kg", "climate": "🌦️ ಇಂದಿನ ಹವಾಮಾನ", "reason": "📈 ಬೆಲೆ ಬದಲಾಗಲು ಕಾರಣ", "ai_btn": "🎙️ AI ಮಾತನಾಡಲಿ - 1 ನಿಮಿಷ ಕೇಳಿ", "ai_listen": "🎧 AI ಮಾತನಾಡುತ್ತಿದೆ... ಕೇಳಿ!", "days": ["ಸೋಮ","ಮಂಗಳ","ಬುಧ","ಗುರು","ಶುಕ್ರ","ಶನಿ","ಭಾನು"]},
 "Hindi": {"title": "🥬 वेलान - खाद्य सुरक्षा", "subtitle": "रोज सही दाम पर स्वस्थ भोजन!", "city_label": "शहर चुनें", "veg_label": "सब्जी चुनें", "price": "आज का दाम", "graph": "7 दिन का दाम ट्रेंड", "shop": "दुकान से खरीदें", "per": " / Kg", "climate": "🌦️ आज का मौसम", "reason": "📈 दाम बदलने का कारण", "ai_btn": "🎙️ AI को बोलने दो - 1 मिनट सुनें", "ai_listen": "🎧 AI बोल रहा है... सुनिए!", "days": ["सोम","मंगल","बुध","गुरु","शुक्र","शनि","रवि"]},
}

CITIES = {
 "Chennai": {"Tamil": "சென்னை", "English": "Chennai", "Telugu": "చెన్నై", "Malayalam": "ചെന്നൈ", "Kannada": "ಚೆನ್ನೈ", "Hindi": "चेन्नई"},
 "Madurai": {"Tamil": "மதுரை", "English": "Madurai", "Telugu": "మధురై", "Malayalam": "മധുരൈ", "Kannada": "ಮಧುರೈ", "Hindi": "मदुरै"},
 "Coimbatore": {"Tamil": "கோயம்புத்தூர்", "English": "Coimbatore", "Telugu": "కోయంబత్తూర్", "Malayalam": "കോയമ്പത്തൂർ", "Kannada": "ಕೊಯಮತ್ತೂರು", "Hindi": "कोयंबटूर"},
 "Trichy": {"Tamil": "திருச்சி", "English": "Trichy", "Telugu": "త్రిచ్చి", "Malayalam": "ത്രിച്ചി", "Kannada": "ತಿರುಚ್ಚಿ", "Hindi": "त्रिची"},
 "Salem": {"Tamil": "சேலம்", "English": "Salem", "Telugu": "సేలం", "Malayalam": "സേലം", "Kannada": "ಸೇಲಂ", "Hindi": "सेलम"},
 "Erode": {"Tamil": "ஈரோடு", "English": "Erode", "Telugu": "ఈరోడ్", "Malayalam": "ഈറോഡ്", "Kannada": "ಈರೋಡ್", "Hindi": "इरोड"},
 "Tirunelveli": {"Tamil": "திருநெல்வேலி", "English": "Tirunelveli", "Telugu": "తిరునెల్వేలి", "Malayalam": "തിരുനെൽവേലി", "Kannada": "ತಿರುನೆಲ್ವೇಲಿ", "Hindi": "तिरुनेलवेली"},
}

VEGS = {
 "onion": {"Tamil": "வெங்காயம்", "English": "Onion", "Telugu": "ఉల్లిపాయ", "Malayalam": "സവാള", "Kannada": "ಈರುಳ್ಳಿ", "Hindi": "प्याज", "price": 32},
 "tomato": {"Tamil": "தக்காளி", "English": "Tomato", "Telugu": "టమాటా", "Malayalam": "തക്കാളി", "Kannada": "ಟೊಮೆಟೊ", "Hindi": "टमाटर", "price": 28},
 "potato": {"Tamil": "உருளைக்கிழங்கு", "English": "Potato", "Telugu": "బంగాళాదుంప", "Malayalam": "ഉരുളക്കിഴങ്ങ്", "Kannada": "ಆಲೂಗಡ್ಡೆ", "Hindi": "आलू", "price": 40},
 "carrot": {"Tamil": "கேரட்", "English": "Carrot", "Telugu": "క్యారెట్", "Malayalam": "കാരറ്റ്", "Kannada": "ಕ್ಯಾರೆಟ್", "Hindi": "गाजर", "price": 45},
 "brinjal": {"Tamil": "கத்திரிக்காய்", "English": "Brinjal", "Telugu": "వంకాయ", "Malayalam": "വഴുതന", "Kannada": "ಬದನೆಕಾಯಿ", "Hindi": "बैंगन", "price": 35},
 "ladiesfinger": {"Tamil": "வெண்டைக்காய்", "English": "Ladies Finger", "Telugu": "బెండకాయ", "Malayalam": "വെണ്ടക്ക", "Kannada": "ಬೆಂಡೆಕಾಯಿ", "Hindi": "भिंडी", "price": 30},
 "cabbage": {"Tamil": "முட்டைக்கோஸ்", "English": "Cabbage", "Telugu": "క్యాబేజీ", "Malayalam": "കാബേജ്", "Kannada": "ಎಲೆಕೋಸು", "Hindi": "पत्ता गोभी", "price": 22},
 "beans": {"Tamil": "பீன்ஸ்", "English": "Beans", "Telugu": "బీన్స్", "Malayalam": "ബീൻസ്", "Kannada": "ಬೀನ್ಸ್", "Hindi": "बीन्स", "price": 55},
}

CLIMATE = {
 "Chennai": {"Tamil": "32 டிகிரி, வெயில் அதிகம், லேசான மழை வாய்ப்பு", "English": "32 Degree, Very Hot, Light Rain Chance", "Telugu": "32 డిగ్రీ, వేడి ఎక్కువ, తేలికపాటి వాన", "Malayalam": "32 ഡിഗ്രി, ചൂട് കൂടുതൽ, ചെറിയ മഴ സാധ്യത", "Kannada": "32 ಡಿಗ್ರಿ, ಬಿಸಿ ಜಾಸ್ತಿ, ಸಣ್ಣ ಮಳೆ ಸಾಧ್ಯತೆ", "Hindi": "32 डिग्री, बहुत गर्मी, हल्की बारिश की संभावना"},
 "Madurai": {"Tamil": "33 டிகிரி, வெயில், வறண்டது", "English": "33 Degree, Hot, Dry", "Telugu": "33 డిగ్రీ, వేడి, పొడి", "Malayalam": "33 ഡിഗ്രി, ചൂട്, വരണ്ടത്", "Kannada": "33 ಡಿಗ್ರಿ, ಬಿಸಿ, ಒಣ", "Hindi": "33 डिग्री, गर्मी, सूखा"},
 "Coimbatore": {"Tamil": "29 டிகிரி, நல்ல காலநிலை, மேகமூட்டம்", "English": "29 Degree, Pleasant, Cloudy", "Telugu": "29 డిగ్రీ, మంచి వాతావరణం, మేఘం", "Malayalam": "29 ഡിഗ്രി, നല്ല കാലാവസ്ഥ, മേഘം", "Kannada": "29 ಡಿಗ್ರಿ, ಒಳ್ಳೆ ಹವಾಮಾನ, ಮೋಡ", "Hindi": "29 डिग्री, अच्छा मौसम, बादल"},
 "Trichy": {"Tamil": "32 டிகிரி, வெயில் மற்றும் ஈரப்பதம்", "English": "32 Degree, Hot and Humid", "Telugu": "32 డిగ్రీ, వేడి మరియు తేమ", "Malayalam": "32 ഡിഗ്രി, ചൂട്, ഈർപ്പം", "Kannada": "32 ಡಿಗ್ರಿ, ಬಿಸಿ ಮತ್ತು ತೇವ", "Hindi": "32 डिग्री, गर्मी और नमी"},
 "Salem": {"Tamil": "30 டிகிரி, நல்ல காற்று", "English": "30 Degree, Pleasant, Light Breeze", "Telugu": "30 డిగ్రీ, మంచి గాలి", "Malayalam": "30 ഡിഗ്രി, നല്ല കാറ്റ്", "Kannada": "30 ಡಿಗ್ರಿ, ಒಳ್ಳೆ ಗಾಳಿ", "Hindi": "30 डिग्री, अच्छी हवा"},
 "Erode": {"Tamil": "31 டிகிரி, வெயில், வறண்டது", "English": "31 Degree, Hot, Dry", "Telugu": "31 డిగ్రీ, వేడి, పొడి", "Malayalam": "31 ഡിഗ്രി, ചൂട്, വരണ്ടത്", "Kannada": "31 ಡಿಗ್ರಿ, ಬಿಸಿ, ಒಣ", "Hindi": "31 डिग्री, गर्मी, सूखा"},
 "Tirunelveli": {"Tamil": "31 டிகிரி, காற்று, லேசான மழை", "English": "31 Degree, Windy, Light Rain", "Telugu": "31 డిగ్రీ, గాలి, తేలికపాటి వాన", "Malayalam": "31 ഡിഗ്രി, കാറ്റ്, ചെറിയ മഴ", "Kannada": "31 ಡಿಗ್ರಿ, ಗಾಳಿ, ಸಣ್ಣ ಮಳೆ", "Hindi": "31 डिग्री, हवा, हल्की बारिश"},
}

REASON = {
 "onion": {"Tamil": "மழை காரணமாக சப்ளை குறைந்ததால் விலை உயர்ந்துள்ளது.", "English": "Price increased due to low supply because of rain.", "Telugu": "వానవల్ల సప్లై తగ్గడం వల్ల ధర పెరిగింది.", "Malayalam": "മഴ കാരണം സപ്ലൈ കുറഞ്ഞതിനാൽ വില കൂടി.", "Kannada": "ಮಳೆ ಕಾರಣ ಸಪ್ಲೈ ಕಡಿಮೆಯಾಗಿ ಬೆಲೆ ಏರಿದೆ.", "Hindi": "बारिश के कारण सप्लाई कम होने से दाम बढ़ा है।"},
 "tomato": {"Tamil": "புது வரத்து வந்ததால் விலை குறைந்துள்ளது.", "English": "Price decreased due to new arrival.", "Telugu": "కొత్త వరత్తు రావడం వల్ల ధర తగ్గింది.", "Malayalam": "പുതിയ വരവ് വന്നതിനാൽ വില കുറഞ്ഞു.", "Kannada": "ಹೊಸ ವರವು ಬಂದಿದ್ದರಿಂದ ಬೆಲೆ ಕಡಿಮೆಯಾಗಿದೆ.", "Hindi": "नई आवक से दाम कम हुआ है।"},
 "potato": {"Tamil": "வெளியூரில் இருந்து வருவதால் போக்குவரத்து செலவு அதிகம்.", "English": "Transport cost is high as it comes from other states.", "Telugu": "వేరే రాష్ట్రం నుండి వస్తుంది కాబట్టి ట్రాన్స్‌పోర్ట్ ఎక్కువ.", "Malayalam": "മറ്റ് സംസ്ഥാനത്ത് നിന്ന് വരുന്നതിനാൽ ട്രാൻസ്പോർട്ട് കൂടുതൽ.", "Kannada": "ಬೇರೆ ರಾಜ್ಯದಿಂದ ಬರುವುದರಿಂದ ಟ್ರಾನ್ಸ್ಪೋರ್ಟ್ ಜಾಸ್ತಿ.", "Hindi": "दूसरे राज्य से आने से ट्रांसपोर्ट खर्च ज़्यादा है।"},
 "carrot": {"Tamil": "ஊட்டியில் மழை காரணமாக விலை உயர்ந்துள்ளது.", "English": "Price increased due to rain in Ooty.", "Telugu": "ఊటీలో వానవల్ల ధర పెరిగింది.", "Malayalam": "ഊട്ടിയിൽ മഴ കാരണം വില കൂടി.", "Kannada": "ಊಟಿಯಲ್ಲಿ ಮಳೆ ಕಾರಣ ಬೆಲೆ ಏರಿದೆ.", "Hindi": "ऊटी में बारिश के कारण दाम बढ़ा है।"},
 "brinjal": {"Tamil": "உள்ளூரில் நல்ல விளைச்சல் - விலை நிலையானது.", "English": "Good local harvest - Price stable.", "Telugu": "లోకల్ లో మంచి పంటలు - ధర స్థిరం.", "Malayalam": "ലോക്കലിൽ നല്ല വിളവ് - വില സ്ഥിരം.", "Kannada": "ಲೋಕಲ್ ಅಲ್ಲಿ ಒಳ್ಳೆ ಬೆಳೆ - ಬೆಲೆ ಸ್ಥಿರ.", "Hindi": "लोकल में अच्छी फसल - दाम स्थिर है।"},
 "ladiesfinger": {"Tamil": "தேவை அதிகம் ஆனால் சப்ளை சாதாரணம்.", "English": "Demand is high but Supply is normal.", "Telugu": "డిమాండ్ ఎక్కువ కానీ సప్లై నార్మల్.", "Malayalam": "ഡിമാൻഡ് കൂടുതൽ പക്ഷേ സപ്ലൈ നോർമൽ.", "Kannada": "ಡಿಮಾಂಡ್ ಜಾಸ್ತಿ ಆದ್ರೆ ಸಪ್ಲೈ ನಾರ್ಮಲ್.", "Hindi": "डिमांड ज़्यादा है पर सप्लाई नॉर्मल है।"},
 "cabbage": {"Tamil": "சீசன் நேரம் - நல்ல சப்ளை, விலை குறைவு.", "English": "Season time - Good supply, Low price.", "Telugu": "సీజన్ టైం - మంచి సప్లై, తక్కువ ధర.", "Malayalam": "സീസൺ ടൈം - നല്ല സപ്ലൈ, കുറഞ്ഞ വില.", "Kannada": "ಸೀಸನ್ ಟೈಂ - ಒಳ್ಳೆ ಸಪ್ಲೈ, ಕಡಿಮೆ ಬೆಲೆ.", "Hindi": "सीजन टाइम - अच्छा सप्लाई, कम दाम।"},
 "beans": {"Tamil": "மலை பகுதியில் மழை - சப்ளை குறைவு.", "English": "Rain in Hill Station - Low supply.", "Telugu": "హిల్ స్టేషన్ లో వానం - తక్కువ సప్లై.", "Malayalam": "ഹിൽ സ്റ്റേഷനിൽ മഴ - കുറഞ്ഞ സപ്ലൈ.", "Kannada": "ಹಿಲ್ ಸ್ಟೇಷನ್ ಅಲ್ಲಿ ಮಳೆ - ಕಡಿಮೆ ಸಪ್ಲೈ.", "Hindi": "हिल स्टेशन में बारिश - कम सप्लाई।"},
}

# --- AI SPEAK EXTRA TEXT - 1 MIN KU ---
AI_EXTRA = {
 "Tamil": "வணக்கம்! வேளாண் செயலிக்கு வருக! இன்று காய்கறி வாங்குவதற்கு முன் விலையை சரிபார்த்து வாங்குங்கள். ஆரோக்கியமாக சாப்பிடுங்கள், மகிழ்ச்சியாக இருங்கள்!",
 "English": "Hello! Welcome to Velaan App! Before buying vegetables today, please check the price and buy wisely. Eat healthy, stay happy!",
 "Telugu": "నమస్కారం! వేలాన్ యాప్ కు స్వాగతం! ఈ రోజు కూరగాయలు కొనే ముందు ధర చూసి కొనండి. ఆరోగ్యంగా తినండి, సంతోషంగా ఉండండి!",
 "Malayalam": "നമസ്കാരം! വേളാൺ ആപ്പിലേക്ക് സ്വാഗതം! ഇന്ന് പച്ചക്കറി വാങ്ങുന്നതിന് മുമ്പ് വില പരിശോധിച്ച് വാങ്ങുക. ആരോഗ്യത്തോടെ കഴിക്കുക, സന്തോഷത്തോടെ ഇരിക്കുക!",
 "Kannada": "ನಮಸ್ಕಾರ! ವೇಳಾಣ್ ಆಪ್ ಗೆ ಸ್ವಾಗತ! ಇಂದು ತರಕಾರಿ ಖರೀದಿಸುವ ಮೊದಲು ಬೆಲೆ ಪರಿಶೀಲಿಸಿ ಖರೀದಿಸಿ. ಆರೋಗ್ಯವಾಗಿ ತಿನ್ನಿ, ಸಂತೋಷವಾಗಿರಿ!",
 "Hindi": "नमस्ते! वेलान ऐप में आपका स्वागत है! आज सब्जी खरीदने से पहले दाम देखकर खरीदें। स्वस्थ खाएं, खुश रहें!",
}

lang_choice = st.sidebar.selectbox("Language", ["Tamil", "English", "Telugu", "Malayalam", "Kannada", "Hindi"])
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
    st.metric(label=f"{veg_sel_display} - {city_sel_display}", value=f"₹{final_price} {T['per']}")
    st.success(f"✅ {T['price']}: ₹{final_price}")
    st.info(f"{T['climate']}: {CLIMATE[city_key][lang_choice]}")
    st.warning(f"{T['reason']}: {REASON[veg_key][lang_choice]}")
    st.button(f"🛒 {T['shop']}")

    # --- AI VOICE BUTTON ---
    if st.button(T["ai_btn"]):
        speak_text = f"{AI_EXTRA[lang_choice]} {city_sel_display} {T['price']} {veg_sel_display} {final_price} {T['per']}. {T['climate']} {CLIMATE[city_key][lang_choice]}. {T['reason']} {REASON[veg_key][lang_choice]}. {AI_EXTRA[lang_choice]}"
        tts = gTTS(text=speak_text, lang=VOICE_LANG[lang_choice], slow=False)
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        st.success(T["ai_listen"])
        st.audio(audio_bytes, format="audio/mp3")

with col2:
    days = T["days"]
    prices = [final_price-6, final_price-4, final_price-2, final_price+2, final_price-1, final_price+3, final_price]
    df = pd.DataFrame({"Day": days, "Price": prices})
    fig = px.line(df, x="Day", y="Price", markers=True, title=T["graph"])
    st.plotly_chart(fig, use_container_width=True)
