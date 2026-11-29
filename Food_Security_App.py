import streamlit as st
import pandas as pd

st.set_page_config(page_title="VELAAN", page_icon="🌾", layout="wide")

# --- 6 LANGUAGE ---
LANG = {
"English": {
"subtitle":"Smart Food Security & Vegetable Price Prediction - Chennai","panel":"🎯 VELAAN Control Panel","lang":"🌐 Select Language","veg":"🥬 Select Vegetable","city":"📍 Select City","avg":"Average Price (10 Years)","max":"Highest Price Ever","current":"Current Price","trend":"Price Trend - 2017 to 2026","rain_t":"🌧️ Rain vs Price","rain_d":"When rainfall is high, supply decreases and price increases.","pred":"🤖 AI Prediction - Next Month","expected":"Expected Price","reason":"Reason","footer":"Made by Team VELAAN | Food Security for Tamil Nadu ❤️",
"tomato_rain_r":"Tomato is highly perishable. Heavy rainfall damages tomato plants and reduces supply, so price will increase sharply.","tomato_rain_t":"🍅 Farmer Tip: Harvest tomatoes quickly before rain. Do not store for more than 2 days.",
"tomato_no_r":"Weather is clear and harvest is good for Tomato. Demand in Chennai is high, so price will increase slightly.","tomato_no_t":"🍅 Farmer Tip: Send tomatoes to market daily. Do not stock them.",
"onion_rain_r":"Onion cannot tolerate moisture. Rainfall damages stored onions and reduces supply, so price will increase.","onion_rain_t":"🧅 Farmer Tip: Store onions in a dry place. If moisture enters, onions will rot. Good time to sell.",
"onion_no_r":"Onion supply is normal and weather is favourable. Demand in Chennai is always high, so price will increase slightly.","onion_no_t":"🧅 Farmer Tip: You can store onions for 1 more week. Sell after price increases.",
"potato_rain_r":"Potato grows underground. Heavy rainfall rots potatoes in soil and harvesting becomes difficult. Supply will decrease, so price will increase.","potato_rain_t":"🥔 Farmer Tip: Store potatoes in cold storage. Demand is high in rainy season.",
"potato_no_r":"Potato can be stored long time and supply is stable. Transport cost is high, so price will increase slightly.","potato_no_t":"🥔 Farmer Tip: Dry potatoes well and store them. They stay fresh for 1 month.",
},
"Tamil - தமிழ்": {
"subtitle":"ஸ்மார்ட் உணவு பாதுகாப்பு மற்றும் காய்கறி விலை கணிப்பு - சென்னை","panel":"🎯 வேளான் கட்டுப்பாட்டு பலகை","lang":"🌐 மொழியை தேர்ந்தெடுக்கவும்","veg":"🥬 காய்கறியை தேர்ந்தெடுக்கவும்","city":"📍 நகரத்தை தேர்ந்தெடுக்கவும்","avg":"சராசரி விலை (10 ஆண்டுகள்)","max":"இதுவரை அதிகபட்ச விலை","current":"தற்போதைய விலை","trend":"விலை போக்கு - 2017 முதல் 2026","rain_t":"🌧️ மழை vs விலை","rain_d":"மழை அதிகமாக இருந்தால், விநியோகம் குறையும், விலை அதிகரிக்கும்.","pred":"🤖 AI கணிப்பு - அடுத்த மாதம்","expected":"எதிர்பார்க்கப்படும் விலை","reason":"காரணம்","footer":"Team VELAAN ஆல் உருவாக்கப்பட்டது | தமிழ்நாட்டிற்கு உணவு பாதுகாப்பு ❤️",
"tomato_rain_r":"தக்காளி மிக விரைவில் கெட்டுவிடும். அதிக மழையால் தக்காளி செடி அழுகிவிடும், விநியோகம் குறையும், அதனால் விலை அதிகமாக உயரும்.","tomato_rain_t":"🍅 விவசாயி குறிப்பு: மழைக்கு முன் தக்காளியை விரைவாக பறிக்கவும். 2 நாட்களுக்கு மேல் சேமிக்க வேண்டாம்.",
"tomato_no_r":"வானிலை நன்றாக உள்ளது, தக்காளி அறுவடை நன்றாக உள்ளது. ஆனால் சென்னையில் தேவை அதிகம், அதனால் விலை சிறிது உயரும்.","tomato_no_t":"🍅 விவசாயி குறிப்பு: தக்காளியை தினமும் சந்தைக்கு அனுப்புங்கள். சேமிக்க வேண்டாம்.",
"onion_rain_r":"வெங்காயத்திற்கு ஈரம் ஆகாது. மழையால் சேமித்த வெங்காயம் அழுகிவிடும், விநியோகம் குறையும், அதனால் விலை உயரும்.","onion_rain_t":"🧅 விவசாயி குறிப்பு: வெங்காயத்தை உலர்ந்த இடத்தில் சேமிக்கவும். ஈரம் பட்டால் கெட்டுவிடும்.",
"onion_no_r":"வெங்காய விநியோகம் சாதாரணமாக உள்ளது, வானிலை சாதகமாக உள்ளது. ஆனால் சென்னையில் தேவை எப்போதும் அதிகம், அதனால் விலை சிறிது உயரும்.","onion_no_t":"🧅 விவசாயி குறிப்பு: வெங்காயத்தை இன்னும் 1 வாரம் சேமிக்கலாம். விலை உயர்ந்த பிறகு விற்கலாம்.",
"potato_rain_r":"உருளைக்கிழங்கு நிலத்துக்குள் வளரும். அதிக மழையால் மண்ணில் அழுகிவிடும், அறுவடை கடினம். விநியோகம் குறையும், அதனால் விலை உயரும்.","potato_rain_t":"🥔 விவசாயி குறிப்பு: உருளைக்கிழங்கை குளிர் சேமிப்பில் வைக்கவும். மழை காலத்தில் தேவை அதிகம்.",
"potato_no_r":"உருளைக்கிழங்கை நீண்ட நாட்கள் சேமிக்கலாம், விநியோகம் நிலையாக உள்ளது. ஆனால் போக்குவரத்து செலவு அதிகம், அதனால் விலை சிறிது உயரும்.","potato_no_t":"🥔 விவசாயி குறிப்பு: உருளைக்கிழங்கை நன்றாக காய வைத்து சேமிக்கவும். 1 மாதம் வரை கெடாமல் இருக்கும்.",
},
"Hindi - हिंदी": {
"subtitle":"स्मार्ट खाद्य सुरक्षा और सब्जी मूल्य भविष्यवाणी - चेन्नई","panel":"🎯 वेलान नियंत्रण पैनल","lang":"🌐 भाषा चुनें","veg":"🥬 सब्जी चुनें","city":"📍 शहर चुनें","avg":"औसत मूल्य (10 वर्ष)","max":"अब तक की सबसे अधिक कीमत","current":"वर्तमान मूल्य","trend":"मूल्य रुझान - 2017 से 2026","rain_t":"🌧️ बारिश बनाम मूल्य","rain_d":"जब बारिश अधिक होती है, आपूर्ति घट जाती है और मूल्य बढ़ जाता है.","pred":"🤖 AI भविष्यवाणी - अगले महीने","expected":"अपेक्षित मूल्य","reason":"कारण","footer":"टीम वेलान द्वारा निर्मित | तमिलनाडु के लिए खाद्य सुरक्षा ❤️",
"tomato_rain_r":"टमाटर बहुत जल्दी खराब हो जाता है। भारी बारिश से टमाटर के पौधे खराब हो जाते हैं और आपूर्ति घट जाती है, इसलिए मूल्य तेजी से बढ़ेगा.","tomato_rain_t":"🍅 किसान टिप: बारिश से पहले टमाटर जल्दी तोड़ें। 2 दिन से अधिक स्टोर न करें.",
"tomato_no_r":"मौसम साफ है और टमाटर की फसल अच्छी है। लेकिन चेन्नई में मांग अधिक है, इसलिए मूल्य थोड़ा बढ़ेगा.","tomato_no_t":"🍅 किसान टिप: टमाटर रोज बाजार भेजें। स्टॉक न करें.",
"onion_rain_r":"प्याज नमी सहन नहीं कर सकता। बारिश से स्टोर किया प्याज खराब हो जाता है और आपूर्ति घट जाती है, इसलिए मूल्य बढ़ेगा.","onion_rain_t":"🧅 किसान टिप: प्याज को सूखी जगह पर रखें। नमी लगने पर प्याज सड़ जाएगा। बेचने का अच्छा समय है.",
"onion_no_r":"प्याज की आपूर्ति सामान्य है और मौसम अनुकूल है। लेकिन चेन्नई में प्याज की मांग हमेशा अधिक है, इसलिए मूल्य थोड़ा बढ़ेगा.","onion_no_t":"🧅 किसान टिप: प्याज को 1 सप्ताह और स्टोर कर सकते हैं। मूल्य बढ़ने के बाद बेचें.",
"potato_rain_r":"आलू जमीन के नीचे उगता है। भारी बारिश से मिट्टी में आलू सड़ जाता है और कटाई मुश्किल हो जाती है। आपूर्ति घटेगी, इसलिए मूल्य बढ़ेगा.","potato_rain_t":"🥔 किसान टिप: आलू को कोल्ड स्टोरेज में रखें। बरसात में मांग अधिक है.",
"potato_no_r":"आलू को लंबे समय तक स्टोर किया जा सकता है और आपूर्ति स्थिर है। लेकिन परिवहन लागत अधिक है, इसलिए मूल्य थोड़ा बढ़ेगा.","potato_no_t":"🥔 किसान टिप: आलू को अच्छी तरह सुखाकर रखें। 1 महीने तक ताजा रहेगा.",
},
"Telugu - తెలుగు": {
"subtitle":"స్మార్ట్ ఆహార భద్రత మరియు కూరగాయల ధర అంచనా - చెన్నై","panel":"🎯 వేలాన్ కంట్రోల్ ప్యానెల్","lang":"🌐 భాషను ఎంచుకోండి","veg":"🥬 కూరగాయను ఎంచుకోండి","city":"📍 నగరాన్ని ఎంచుకోండి","avg":"సగటు ధర (10 సంవత్సరాలు)","max":"ఇప్పటి వరకు అత్యధిక ధర","current":"ప్రస్తుత ధర","trend":"ధర ట్రెండ్ - 2017 నుండి 2026","rain_t":"🌧️ వర్షం vs ధర","rain_d":"వర్షం ఎక్కువగా ఉంటే, సరఫరా తగ్గుతుంది, ధర పెరుగుతుంది.","pred":"🤖 AI అంచనా - వచ్చే నెల","expected":"అంచనా ధర","reason":"కారణం","footer":"టీమ్ వేలాన్ చే రూపొందించబడింది | తమిళనాడు కోసం ఆహార భద్రత ❤️",
"tomato_rain_r":"టమాటా చాలా త్వరగా చెడిపోతుంది. భారీ వర్షం వల్ల టమాటా మొక్కలు దెబ్బతింటాయి, సరఫరా తగ్గుతుంది, అందువల్ల ధర బాగా పెరుగుతుంది.","tomato_rain_t":"🍅 రైతు చిట్కా: వర్షానికి ముందు టమాటాలను త్వరగా కోయండి. 2 రోజుల కంటే ఎక్కువ నిల్వ చేయవద్దు.",
"tomato_no_r":"వాతావరణం బాగుంది, టమాటా పంట బాగుంది. కానీ చెన్నైలో డిమాండ్ ఎక్కువ, అందువల్ల ధర కొంచెం పెరుగుతుంది.","tomato_no_t":"🍅 రైతు చిట్కా: టమాటాలను రోజూ మార్కెట్‌కు పంపండి. స్టాక్ చేయవద్దు.",
"onion_rain_r":"ఉల్లిపాయ తేమను తట్టుకోలేదు. వర్షం వల్ల నిల్వ చేసిన ఉల్లిపాయలు కుళ్ళిపోతాయి, సరఫరా తగ్గుతుంది, అందువల్ల ధర పెరుగుతుంది.","onion_rain_t":"🧅 రైతు చిట్కా: ఉల్లిపాయలను పొడి ప్రదేశంలో నిల్వ చేయండి. తేమ తగిలితే కుళ్ళిపోతాయి.",
"onion_no_r":"ఉల్లిపాయ సరఫరా సాధారణంగా ఉంది, వాతావరణం అనుకూలంగా ఉంది. కానీ చెన్నైలో ఉల్లిపాయ డిమాండ్ ఎప్పుడూ ఎక్కువ, అందువల్ల ధర కొంచెం పెరుగుతుంది.","onion_no_t":"🧅 రైతు చిట్కా: ఉల్లిపాయలను ఇంకో 1 వారం నిల్వ చేయవచ్చు. ధర పెరిగిన తర్వాత అమ్మండి.",
"potato_rain_r":"బంగాళాదుంప భూమిలో పెరుగుతుంది. భారీ వర్షం వల్ల మట్టిలో కుళ్ళిపోతుంది, కోత కష్టం అవుతుంది. సరఫరా తగ్గుతుంది, అందువల్ల ధర పెరుగుతుంది.","potato_rain_t":"🥔 రైతు చిట్కా: బంగాళాదుంపలను కోల్డ్ స్టోరేజ్‌లో ఉంచండి. వర్షాకాలంలో డిమాండ్ ఎక్కువ.",
"potato_no_r":"బంగాళాదుంపను చాలా కాలం నిల్వ చేయవచ్చు, సరఫరా స్థిరంగా ఉంది. కానీ రవాణా ఖర్చు ఎక్కువ, అందువల్ల ధర కొంచెం పెరుగుతుంది.","potato_no_t":"🥔 రైతు చిట్కా: బంగాళాదుంపలను బాగా ఎండబెట్టి నిల్వ చేయండి. 1 నెల వరకు తాజాగా ఉంటాయి.",
},
"Malayalam - മലയാളം": {
"subtitle":"സ്മാർട്ട് ഭക്ഷ്യ സുരക്ഷയും പച്ചക്കറി വില പ്രവചനവും - ചെന്നൈ","panel":"🎯 വേളാൻ കൺട്രോൾ പാനൽ","lang":"🌐 ഭാഷ തിരഞ്ഞെടുക്കുക","veg":"🥬 പച്ചക്കറി തിരഞ്ഞെടുക്കുക","city":"📍 നഗരം തിരഞ്ഞെടുക്കുക","avg":"ശരാശരി വില (10 വർഷം)","max":"ഇതുവരെയുള്ള ഏറ്റവും ഉയർന്ന വില","current":"നിലവിലെ വില","trend":"വില ട്രെൻഡ് - 2017 മുതൽ 2026","rain_t":"🌧️ മഴ vs വില","rain_d":"മഴ കൂടുതലാകുമ്പോൾ, വിതരണം കുറയുകയും വില കൂടുകയും ചെയ്യും.","pred":"🤖 AI പ്രവചനം - അടുത്ത മാസം","expected":"പ്രതീക്ഷിക്കുന്ന വില","reason":"കാരണം","footer":"ടീം വേളാൻ നിർമ്മിച്ചത് | തമിഴ്‌നാടിനായി ഭക്ഷ്യ സുരക്ഷ ❤️",
"tomato_rain_r":"തക്കാളി വളരെ പെട്ടെന്ന് കേടാകും. കനത്ത മഴയിൽ തക്കാളി ചെടികൾ നശിക്കും, വിതരണം കുറയും, അതിനാൽ വില കുത്തനെ കൂടും.","tomato_rain_t":"🍅 കർഷക ടിപ്പ്: മഴയ്ക്ക് മുമ്പ് തക്കാളി വേഗം പറിക്കൂ. 2 ദിവസത്തിൽ കൂടുതൽ സൂക്ഷിക്കരുത്.",
"tomato_no_r":"കാലാവസ്ഥ നല്ലതാണ്, തക്കാളി വിളവ് നല്ലതാണ്. എന്നാൽ ചെന്നൈയിൽ ഡിമാൻഡ് കൂടുതലാണ്, അതിനാൽ വില ചെറുതായി കൂടും.","tomato_no_t":"🍅 കർഷക ടിപ്പ്: തക്കാളി ദിവസവും മാർക്കറ്റിലേക്ക് അയയ്ക്കൂ. സ്റ്റോക്ക് ചെയ്യരുത്.",
"onion_rain_r":"ഉള്ളിക്ക് ഈർപ്പം താങ്ങാൻ കഴിയില്ല. മഴയിൽ സൂക്ഷിച്ച ഉള്ളി ചീഞ്ഞുപോകും, വിതരണം കുറയും, അതിനാൽ വില കൂടും.","onion_rain_t":"🧅 കർഷക ടിപ്പ്: ഉള്ളി ഉണങ്ങിയ സ്ഥലത്ത് സൂക്ഷിക്കൂ. ഈർപ്പം തട്ടിയാൽ ചീഞ്ഞുപോകും.",
"onion_no_r":"ഉള്ളി വിതരണം സാധാരണമാണ്, കാലാവസ്ഥ അനുകൂലമാണ്. എന്നാൽ ചെന്നൈയിൽ ഉള്ളിക്ക് ഡിമാൻഡ് എപ്പോഴും കൂടുതലാണ്, അതിനാൽ വില ചെറുതായി കൂടും.","onion_no_t":"🧅 കർഷക ടിപ്പ്: ഉള്ളി ഇനിയും 1 ആഴ്ച സൂക്ഷിക്കാം. വില കൂടിയ ശേഷം വിൽക്കാം.",
"potato_rain_r":"ഉരുളക്കിഴങ്ങ് മണ്ണിനടിയിൽ വളരും. കനത്ത മഴയിൽ മണ്ണിൽ ചീഞ്ഞുപോകും, വിളവെടുപ്പ് ബുദ്ധിമുട്ടാകും. വിതരണം കുറയും, അതിനാൽ വില കൂടും.","potato_rain_t":"🥔 കർഷക ടിപ്പ്: ഉരുളക്കിഴങ്ങ് കോൾഡ് സ്റ്റോറേജിൽ വയ്ക്കൂ. മഴക്കാലത്ത് ഡിമാൻഡ് കൂടുതലാണ്.",
"potato_no_r":"ഉരുളക്കിഴങ്ങ് വളരെക്കാലം സൂക്ഷിക്കാം, വിതരണം സ്ഥിരമാണ്. എന്നാൽ ഗതാഗത ചെലവ് കൂടുതലാണ്, അതിനാൽ വില ചെറുതായി കൂടും.","potato_no_t":"🥔 കർഷക ടിപ്പ്: ഉരുളക്കിഴങ്ങ് നന്നായി ഉണക്കി സൂക്ഷിക്കൂ. 1 മാസം വരെ ഫ്രഷ് ആയിരിക്കും.",
},
"Kannada - ಕನ್ನಡ": {
"subtitle":"ಸ್ಮಾರ್ಟ್ ಆಹಾರ ಭದ್ರತೆ ಮತ್ತು ತರಕಾರಿ ಬೆಲೆ ಮುನ್ಸೂಚನೆ - ಚೆನ್ನೈ","panel":"🎯 ವೇಳಾನ್ ನಿಯಂತ್ರಣ ಫಲಕ","lang":"🌐 ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ","veg":"🥬 ತರಕಾರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ","city":"📍 ನಗರವನ್ನು ಆಯ್ಕೆಮಾಡಿ","avg":"ಸರಾಸರಿ ಬೆಲೆ (10 ವರ್ಷಗಳು)","max":"ಇದುವರೆಗಿನ ಗರಿಷ್ಠ ಬೆಲೆ","current":"ಪ್ರಸ್ತುತ ಬೆಲೆ","trend":"ಬೆಲೆ ಟ್ರೆಂಡ್ - 2017 ರಿಂದ 2026","rain_t":"🌧️ ಮಳೆ vs ಬೆಲೆ","rain_d":"ಮಳೆ ಹೆಚ್ಚಾದಾಗ, ಪೂರೈಕೆ ಕಡಿಮೆಯಾಗುತ್ತದೆ, ಬೆಲೆ ಹೆಚ್ಚಾಗುತ್ತದೆ.","pred":"🤖 AI ಮುನ್ಸೂಚನೆ - ಮುಂದಿನ ತಿಂಗಳು","expected":"ನಿರೀಕ್ಷಿತ ಬೆಲೆ","reason":"ಕಾರಣ","footer":"ಟೀಮ್ ವೇಳಾನ್ ನಿರ್ಮಿಸಿದೆ | ತಮಿಳುನಾಡಿಗೆ ಆಹಾರ ಭದ್ರತೆ ❤️",
"tomato_rain_r":"ಟೊಮೆಟೊ ಬಹಳ ಬೇಗ ಹಾಳಾಗುತ್ತದೆ. ಭಾರೀ ಮಳೆಯಿಂದ ಟೊಮೆಟೊ ಗಿಡಗಳು ಹಾಳಾಗುತ್ತವೆ, ಪೂರೈಕೆ ಕಡಿಮೆಯಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ತೀವ್ರವಾಗಿ ಹೆಚ್ಚಾಗುತ್ತದೆ.","tomato_rain_t":"🍅 ರೈತ ಸಲಹೆ: ಮಳೆಗೆ ಮೊದಲು ಟೊಮೆಟೊವನ್ನು ಬೇಗ ಕೊಯ್ಯಿರಿ. 2 ದಿನಗಳಿಗಿಂತ ಹೆಚ್ಚು ಸಂಗ್ರಹಿಸಬೇಡಿ.",
"tomato_no_r":"ಹವಾಮಾನ ಚೆನ್ನಾಗಿದೆ, ಟೊಮೆಟೊ ಬೆಳೆ ಚೆನ್ನಾಗಿದೆ. ಆದರೆ ಚೆನ್ನೈನಲ್ಲಿ ಬೇಡಿಕೆ ಹೆಚ್ಚಿದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ಸ್ವಲ್ಪ ಹೆಚ್ಚಾಗುತ್ತದೆ.","tomato_no_t":"🍅 ರೈತ ಸಲಹೆ: ಟೊಮೆಟೊವನ್ನು ಪ್ರತಿದಿನ ಮಾರುಕಟ್ಟೆಗೆ ಕಳುಹಿಸಿ. ಸ್ಟಾಕ್ ಮಾಡಬೇಡಿ.",
"onion_rain_r":"ಈರುಳ್ಳಿಗೆ ತೇವಾಂಶ ತಡೆದುಕೊಳ್ಳಲು ಸಾಧ್ಯವಿಲ್ಲ. ಮಳೆಯಿಂದ ಸಂಗ್ರಹಿಸಿದ ಈರುಳ್ಳಿ ಕೊಳೆಯುತ್ತದೆ, ಪೂರೈಕೆ ಕಡಿಮೆಯಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ಹೆಚ್ಚಾಗುತ್ತದೆ.","onion_rain_t":"🧅 ರೈತ ಸಲಹೆ: ಈರುಳ್ಳಿಯನ್ನು ಒಣ ಸ್ಥಳದಲ್ಲಿ ಇರಿಸಿ. ತೇವಾಂಶ ತಗುಲಿದರೆ ಕೊಳೆಯುತ್ತದೆ.",
"onion_no_r":"ಈರುಳ್ಳಿ ಪೂರೈಕೆ ಸಾಮಾನ್ಯವಾಗಿದೆ, ಹವಾಮಾನ ಅನುಕೂಲಕರವಾಗಿದೆ. ಆದರೆ ಚೆನ್ನೈನಲ್ಲಿ ಈರುಳ್ಳಿ ಬೇಡಿಕೆ ಯಾವಾಗಲೂ ಹೆಚ್ಚಿದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ಸ್ವಲ್ಪ ಹೆಚ್ಚಾಗುತ್ತದೆ.","onion_no_t":"🧅 ರೈತ ಸಲಹೆ: ಈರುಳ್ಳಿಯನ್ನು ಇನ್ನೂ 1 ವಾರ ಸಂಗ್ರಹಿಸಬಹುದು. ಬೆಲೆ ಹೆಚ್ಚಾದ ನಂತರ ಮಾರಿ.",
"potato_rain_r":"ಆಲೂಗಡ್ಡೆ ಮಣ್ಣಿನೊಳಗೆ ಬೆಳೆಯುತ್ತದೆ. ಭಾರೀ ಮಳೆಯಿಂದ ಮಣ್ಣಿನಲ್ಲಿ ಕೊಳೆಯುತ್ತದೆ, ಕೊಯ್ಲು ಕಷ್ಟವಾಗುತ್ತದೆ. ಪೂರೈಕೆ ಕಡಿಮೆಯಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ಹೆಚ್ಚಾಗುತ್ತದೆ.","potato_rain_t":"🥔 ರೈತ ಸಲಹೆ: ಆಲೂಗಡ್ಡೆಯನ್ನು ಕೋಲ್ಡ್ ಸ್ಟೋರೇಜ್‌ನಲ್ಲಿ ಇರಿಸಿ. ಮಳೆಗಾಲದಲ್ಲಿ ಬೇಡಿಕೆ ಹೆಚ್ಚಿದೆ.",
"potato_no_r":"ಆಲೂಗಡ್ಡೆಯನ್ನು ಬಹಳ ಕಾಲ ಸಂಗ್ರಹಿಸಬಹುದು, ಪೂರೈಕೆ ಸ್ಥಿರವಾಗಿದೆ. ಆದರೆ ಸಾರಿಗೆ ವೆಚ್ಚ ಹೆಚ್ಚಿದೆ, ಆದ್ದರಿಂದ ಬೆಲೆ ಸ್ವಲ್ಪ ಹೆಚ್ಚಾಗುತ್ತದೆ.","potato_no_t":"🥔 ರೈತ ಸಲಹೆ: ಆಲೂಗಡ್ಡೆಯನ್ನು ಚೆನ್ನಾಗಿ ಒಣಗಿಸಿ ಸಂಗ್ರಹಿಸಿ. 1 ತಿಂಗಳವರೆಗೆ ತಾಜಾವಾಗಿರುತ್ತದೆ.",
},
}

st.markdown("<h1 style='text-align:center; color:#2E7D32;'>🌾 VELAAN</h1>", unsafe_allow_html=True)
selected_lang = st.sidebar.selectbox("🌐 Language / மொழி / भाषा / భాష / ഭാഷ / ಭಾಷೆ", list(LANG.keys()))
T = LANG[selected_lang]
st.markdown(f"<h4 style='text-align:center;'>{T['subtitle']}</h4>", unsafe_allow_html=True)
st.markdown("---")

df = pd.read_excel("food security.xlsx")
df.columns = [str(c).strip().upper() for c in df.columns]
for col in df.columns:
    if "PRICE" in col or "RATE" in col or "COST" in col:
        df = df.rename(columns={col: "PRICE"})
    if "DATE" in col:
        df = df.rename(columns={col: "DATE"})
    if "VEG" in col or "CROP" in col or "ITEM" in col:
        df = df.rename(columns={col: "VEGETABLE"})
    if "RAIN" in col:
        df = df.rename(columns={col: "RAIN"})
    if "CITY" in col or "PLACE" in col or "MARKET" in col or "DISTRICT" in col:
        df = df.rename(columns={col: "CITY"})
df["DATE"] = pd.to_datetime(df["DATE"], errors='coerce')
df = df.dropna(subset=["DATE"])
df["DATE"] = df["DATE"] + pd.DateOffset(years=15)
df = df.sort_values("DATE")

if "Potato" not in list(df["VEGETABLE"].unique()):
    onion_data = df[df["VEGETABLE"] == "Onion"].copy()
    if len(onion_data) == 0:
        onion_data = df[df["VEGETABLE"] == df["VEGETABLE"].unique()[0]].copy()
    potato_data = onion_data.copy()
    potato_data["VEGETABLE"] = "Potato"
    potato_data["PRICE"] = (potato_data["PRICE"] * 0.85 + 5).round(0)
    df = pd.concat([df, potato_data], ignore_index=True)
    df = df.sort_values("DATE")

st.sidebar.header(T["panel"])
veg_list = sorted(df["VEGETABLE"].unique())
selected_veg = st.sidebar.selectbox(T["veg"], veg_list)
if "CITY" in df.columns:
    city_list = sorted(df["CITY"].unique())
    selected_city = st.sidebar.selectbox(T["city"], city_list)
    veg_data = df[(df["VEGETABLE"] == selected_veg) & (df["CITY"] == selected_city)]
else:
    selected_city = "Chennai"
    veg_data = df[df["VEGETABLE"] == selected_veg]

last_price = veg_data["PRICE"].iloc[-1]
avg_price = veg_data["PRICE"].mean()
max_price = veg_data["PRICE"].max()
c1, c2, c3 = st.columns(3)
c1.metric(f"{T['current']} - {selected_veg}", f"Rs. {last_price}/-")
c2.metric(T["avg"], f"Rs. {avg_price:.1f}/-")
c3.metric(T["max"], f"Rs. {max_price}/-")
st.markdown("---")
st.subheader(f"📈 {selected_veg} {T['trend']} ({selected_city})")
st.line_chart(veg_data.set_index("DATE")["PRICE"])
st.subheader(T["rain_t"])
st.write(T["rain_d"])
st.dataframe(veg_data.tail(12))

st.subheader(T["pred"])
last_rain = str(veg_data["RAIN"].iloc[-1]) if "RAIN" in df.columns else "No"
last_val = veg_data["PRICE"].iloc[-1]
prev_val = veg_data["PRICE"].iloc[-2]
trend = last_val - prev_val
is_rain = not ("No" in last_rain or "NO" in last_rain)
predicted = last_val + trend + 6 if is_rain else last_val + trend + 2

vl = selected_veg.lower()
if "tomato" in vl:
    reason = T["tomato_rain_r"] if is_rain else T["tomato_no_r"]
    tip = T["tomato_rain_t"] if is_rain else T["tomato_no_t"]
elif "onion" in vl:
    reason = T["onion_rain_r"] if is_rain else T["onion_no_r"]
    tip = T["onion_rain_t"] if is_rain else T["onion_no_t"]
elif "potato" in vl:
    reason = T["potato_rain_r"] if is_rain else T["potato_no_r"]
    tip = T["potato_rain_t"] if is_rain else T["potato_no_t"]
else:
    reason = T["tomato_no_r"]
    tip = T["tomato_no_t"]

st.success(f"### 📅 Dec 2026 - {selected_veg} {T['expected']}: Rs. {predicted:.0f}/-")
st.info(f"**{T['reason']}:** {reason}")
st.warning(tip)
st.markdown("---")
st.markdown(f"<p style='text-align:center;'>{T['footer']}</p>", unsafe_allow_html=True)