"""Zero-dependency web server and SQLite CMS/Booking backend for EkPal.in & KinlyPal.com."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import gzip
import hashlib
import json
import mimetypes
import os
import secrets
import sqlite3
import time

import seo_pages

mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("application/javascript", ".js")

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = (BASE_DIR / "public").resolve()
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "platform.db"

DEFAULT_ADMIN_PIN = os.environ.get("ADMIN_PIN", "1234")
SESSION_TTL_SECONDS = 60 * 60 * 24 * 7

DEFAULT_SITE_CONFIG = {
    "navLabels": {
        "en": {
            "audience": "Who We Help",
            "categories": "Service Guide",
            "how": "How It Works",
            "plans": "Plans",
            "safety": "Safety",
            "book": "Book Call",
        },
        "hi": {
            "audience": "हम किसकी मदद करते हैं",
            "categories": "सेवा गाइड",
            "how": "कैसे काम करता है",
            "plans": "प्लान्स",
            "safety": "सुरक्षा",
            "book": "कॉल बुक करें",
        },
    },
    "brands": {
        "in": {
            "name": "EkPal",
            "domain": "ekpal.in",
            "whatsapp": "+91 92175 45701",
            "email": "hello@ekpal.in",
            "supportEmail": "help@ekpal.in",
            "heroBadgeEn": "For Delhi-NCR & India",
            "heroBadgeHi": "दिल्ली-एनसीआर और भारत के लिए",
            "heroTitleEn": "A trusted human companion who listens, cares, and walks beside you.",
            "heroTitleHi": "एक भरोसेमंद साथी, जो आपकी बात सुने, समझे और साथ चले।",
            "heroSubEn": (
                "Police-verified personal companions for emotional listening, hospital visits, "
                "temple trips, shopping, and elder care across Delhi-NCR and virtual India."
            ),
            "heroSubHi": (
                "भावनात्मक संवाद, अस्पताल विज़िट, मंदिर दर्शन, शॉपिंग और बुजुर्गों की देखभाल "
                "के लिए पुलिस-वेरिफाइड स्थायी साथी।"
            ),
        },
        "global": {
            "name": "KinlyPal",
            "domain": "kinlypal.com",
            "whatsapp": "+91 92175 45701",
            "email": "hello@kinlypal.com",
            "supportEmail": "help@kinlypal.com",
            "heroBadgeEn": "For the Global Audience",
            "heroBadgeHi": "विश्वव्यापी ग्राहकों के लिए",
            "heroTitleEn": "A warm, steady human companion—wherever you are in the world.",
            "heroTitleHi": "एक आत्मीय और विश्वसनीय मानव साथी—चाहे आप दुनिया में कहीं भी हों।",
            "heroSubEn": (
                "Confidential emotional listening, daily check-ins, and dedicated human "
                "companionship across every global time zone."
            ),
            "heroSubHi": (
                "विश्व स्तर पर गोपनीय संवाद, दैनिक चेक-इन और हर टाइम ज़ोन के अनुसार भरोसेमंद मानवीय संगति।"
            ),
        },
    },
    "categories": [
        {
            "id": "emotional-listening",
            "icon": "🎧",
            "prop": "phone",
            "tagEn": "EMOTIONAL · 0:30",
            "tagHi": "भावनात्मक · 0:30",
            "titleEn": "Loneliness & Heart-to-Heart Listening",
            "titleHi": "अकेलापन और दिल की बात सुनना",
            "descEn": "Someone feeling lonely or overwhelmed calls in, and a steady, empathetic companion listens patiently without judgment.",
            "descHi": "जब कोई अकेला या परेशान महसूस करे, तो कॉल करने पर एक धैर्यवान साथी बिना जजमेंट के पूरी बात सुनता है।",
            "scenes": [
                {"speaker": "priya", "listener": "amit", "badge": "Feeling Alone", "lineEn": "I moved to a new city and have nobody to talk to after work.", "lineHi": "मैं नए शहर में आया हूँ और काम के बाद बात करने के लिए कोई नहीं है।"},
                {"speaker": "amit", "listener": "priya", "badge": "Instant Human Call", "lineEn": "You do not have to go through heavy evenings alone. Let us connect you right now.", "lineHi": "आपको अकेले परेशान होने की ज़रूरत नहीं है। हम अभी आपको एक साथी से जोड़ते हैं।"},
                {"speaker": "meera", "listener": "priya", "badge": "Patient Listening", "lineEn": "Tell me everything on your mind—your stress, your story. I am here to listen calmly.", "lineHi": "अपने मन की हर बात, तनाव और अनुभव आराम से साझा करें—मैं ध्यान से सुन रही हूँ।"},
                {"speaker": "priya", "listener": "meera", "badge": "Lighter & Heard", "lineEn": "Having a real, non-clinical friend who remembers my story makes life feel lighter.", "lineHi": "एक सच्चा, भरोसेमंद दोस्त होने से मन बहुत हल्का महसूस होता है।"},
            ],
        },
        {
            "id": "hospital-escort",
            "icon": "🏥",
            "prop": "hospital",
            "tagEn": "ELDER CARE · 0:30",
            "tagHi": "अस्पताल साथ · 0:30",
            "titleEn": "Hospital & Doctor Appointment Escort",
            "titleHi": "अस्पताल और डॉक्टर विज़िट साथी",
            "descEn": "For NRI or working children abroad: our verified buddy picks up your parents, handles queues/OPD visits, and sends live updates.",
            "descHi": "विदेश या बाहर रहने वाले बच्चों के माता-पिता को अस्पताल ले जाना, ओपीडी में साथ रहना और परिवार को लाइव अपडेट भेजना।",
            "scenes": [
                {"speaker": "priya", "listener": "amit", "badge": "NRI Family Worry", "lineEn": "Dad has a cardiology checkup in Delhi tomorrow, and I am stuck abroad in London.", "lineHi": "पापा की कल दिल्ली में डॉक्टर अपॉइंटमेंट है और मैं लंदन में हूँ—उन्हें कौन ले जाएगा?"},
                {"speaker": "amit", "listener": "priya", "badge": "Verified Dispatch", "lineEn": "Do not worry. Our Aadhaar and police-verified companion will arrive at his doorstep on time.", "lineHi": "चिंता न करें। हमारा पुलिस-सत्यापित साथी समय पर घर पहुँचकर उन्हें साथ ले जाएगा।"},
                {"speaker": "meera", "listener": "sharma", "badge": "OPD & Paperwork", "lineEn": "Uncle, I have your file ready. Let us take the lift and finish your checkup comfortably.", "lineHi": "अंकल, आपकी फ़ाइल तैयार है। चलिए आराम से लिफ्ट से चलकर डॉक्टर से मिलते हैं।"},
                {"speaker": "sharma", "listener": "meera", "badge": "WhatsApp Update", "lineEn": "Checkup went smoothly—and my daughter already got the update on WhatsApp.", "lineHi": "जाँच बहुत आराम से हो गई—और बेटी को व्हाट्सएप पर पूरी रिपोर्ट भी मिल गई।"},
            ],
        },
        {
            "id": "temple-darshan",
            "icon": "🛕",
            "prop": "temple",
            "tagEn": "CULTURAL · 0:30",
            "tagHi": "दर्शन व सैर · 0:30",
            "titleEn": "Temple Darshan & Spiritual Outings",
            "titleHi": "मंदिर दर्शन और सांस्कृतिक भ्रमण",
            "descEn": "Respectful, patient companionship for elderly parents who wish to visit temples, parks, or community gatherings safely.",
            "descHi": "बुजुर्ग माता-पिता को सम्मान और धैर्य के साथ मंदिर दर्शन, पार्क या धार्मिक कार्यक्रमों में सुरक्षित ले जाना।",
            "scenes": [
                {"speaker": "sharma", "listener": "amit", "badge": "Temple Visit Wish", "lineEn": "I want to visit the temple this morning, but walking in crowds alone feels difficult.", "lineHi": "सुबह मंदिर दर्शन करने का मन है, लेकिन भीड़ में अकेले जाना मुश्किल लगता है।"},
                {"speaker": "amit", "listener": "sharma", "badge": "Dedicated Saathi", "lineEn": "Your fixed buddy will walk beside you at your pace and stay till you return home safely.", "lineHi": "आपका स्थायी साथी आपकी गति से साथ चलेगा और सुरक्षित घर तक छोड़कर आएगा।"},
                {"speaker": "meera", "listener": "sharma", "badge": "Peaceful Darshan", "lineEn": "Take your time, Uncle—I have your footwear and water right here with me.", "lineHi": "आराम से दर्शन कीजिए अंकल—पानी और आपका सामान मेरे पास सुरक्षित है।"},
                {"speaker": "sharma", "listener": "meera", "badge": "Joyful Return", "lineEn": "Such a peaceful morning! Having respectful young company makes all the difference.", "lineHi": "आज की सुबह बहुत सुखद रही! आत्मीय साथ मिलने से जीवन में नई ऊर्जा आ जाती है।"},
            ],
        },
        {
            "id": "wedding-shopping",
            "icon": "🛍️",
            "prop": "shopping",
            "tagEn": "LIFESTYLE · 0:30",
            "tagHi": "शॉपिंग मदद · 0:30",
            "titleEn": "Wedding & Occasion Shopping Buddy",
            "titleHi": "शादी और त्योहार शॉपिंग साथी",
            "descEn": "Need an honest second opinion, bag carrier, and energetic companion for wedding shopping, festive markets, or gifting?",
            "descHi": "शादी की खरीदारी, त्योहार या बाज़ार के कामों में सही सलाह, सामान सँभालने और भरोसेमंद साथ के लिए।",
            "scenes": [
                {"speaker": "priya", "listener": "amit", "badge": "Wedding Prep", "lineEn": "I have to shop across three busy markets for a family wedding and I am completely alone.", "lineHi": "परिवार की शादी के लिए तीन बड़े बाज़ारों में शॉपिंग करनी है और मैं अकेली हूँ।"},
                {"speaker": "amit", "listener": "priya", "badge": "Smart Buddy Match", "lineEn": "Book a local companion who knows the markets, helps carry bags, and keeps you company.", "lineHi": "ऐसा स्थानीय साथी बुक करें जो बाज़ार जानता हो, बैग सँभाले और अच्छा साथ दे।"},
                {"speaker": "meera", "listener": "priya", "badge": "Honest Advice", "lineEn": "This emerald shade suits you best! Let us compare the next boutique together.", "lineHi": "यह रंग आप पर बहुत जँच रहा है! चलिए पास वाली दुकान में भी विकल्प देख लेते हैं।"},
                {"speaker": "priya", "listener": "meera", "badge": "Stress-Free Day", "lineEn": "Everything finished in half the time—and it actually felt fun like shopping with a friend.", "lineHi": "सारी खरीदारी आधे समय में पूरी हो गई—बिल्कुल किसी दोस्त के साथ घूमने जैसा लगा।"},
            ],
        },
        {
            "id": "city-social-guide",
            "icon": "🌆",
            "prop": "city",
            "tagEn": "NEW IN CITY · 0:30",
            "tagHi": "शहर व सोशल · 0:30",
            "titleEn": "New-to-City Guide & Event Plus-One",
            "titleHi": "नए शहर के गाइड और इवेंट साथी",
            "descEn": "Relocated to a new city? Get a friendly platonic companion to explore neighborhoods, settle in, or attend social events together.",
            "descHi": "नए शहर में शिफ्ट हुए हैं? शहर समझने, ज़रूरी सेटअप करने या किसी सामाजिक कार्यक्रम व पार्टी में सुरक्षित साथ के लिए।",
            "scenes": [
                {"speaker": "priya", "listener": "amit", "badge": "New City Move", "lineEn": "I just relocated here—I need help exploring the city and a trusted plus-one for an event.", "lineHi": "मैं अभी इस शहर में आया हूँ—शहर घूमने और एक इवेंट में साथ जाने के लिए कोई भरोसेमंद चाहिए।"},
                {"speaker": "amit", "listener": "priya", "badge": "Platonic & Verified", "lineEn": "Our verified companions provide strictly platonic, respectful company for city tours and events.", "lineHi": "हमारे सत्यापित साथी पूरी तरह शालीन, सुरक्षित और भरोसेमंद कंपनी देते हैं।"},
                {"speaker": "meera", "listener": "priya", "badge": "Local Insider", "lineEn": "I will show you the best cafes, metro routes, and stay right with you at the gathering.", "lineHi": "मैं आपको शहर के सुरक्षित रास्ते, कैफ़े दिखाऊँगी और पूरे इवेंट में साथ रहूँगी।"},
                {"speaker": "priya", "listener": "meera", "badge": "Instant Belonging", "lineEn": "I no longer feel like an outsider in this city—this service is a lifesaver.", "lineHi": "अब इस नए शहर में अनजान जैसा नहीं लगता—यह सेवा सच में बहुत मददगार है।"},
            ],
        },
        {
            "id": "elder-routine",
            "icon": "☕",
            "prop": "park",
            "tagEn": "DAILY CARE · 0:30",
            "tagHi": "दैनिक देखभाल · 0:30",
            "titleEn": "Senior Daily Walks, Tea & Tech Help",
            "titleHi": "बुजुर्गों की सैर, चाय और फ़ोन मदद",
            "descEn": "Morning walks, newspaper reading, chess, smartphone/UPI safety guidance, and genuine intergenerational friendship.",
            "descHi": "सुबह-शाम की सैर, अख़बार पढ़ना, खेल, स्मार्टफ़ोन व UPI सीखने में मदद और आत्मीय संगति।",
            "scenes": [
                {"speaker": "sharma", "listener": "amit", "badge": "Quiet Afternoons", "lineEn": "My kids are busy all day and smartphones keep changing—I miss simple company.", "lineHi": "बच्चे दिन भर व्यस्त रहते हैं और नया फ़ोन समझ नहीं आता—बस थोड़ी बात करने का मन रहता है।"},
                {"speaker": "amit", "listener": "sharma", "badge": "Fixed Routine", "lineEn": "We send the exact same friendly buddy twice a week for walks, tea, and easy tech help.", "lineHi": "हम सप्ताह में दो बार वही एक साथी भेजते हैं जो सैर, चाय और फ़ोन सिखाने में मदद करे।"},
                {"speaker": "meera", "listener": "sharma", "badge": "UPI & Video Calls", "lineEn": "See how easy video calling your grandson is? Now let us enjoy our evening walk.", "lineHi": "देखा पोते को वीडियो कॉल करना कितना आसान है? अब चलिए शाम की सैर पर चलते हैं।"},
                {"speaker": "sharma", "listener": "meera", "badge": "Active & Smiling", "lineEn": "I look forward to Tuesday and Friday visits every single week now!", "lineHi": "अब मुझे हर हफ्ते अपने साथी के आने का इंतज़ार रहता है!"},
            ],
        },
    ],
    "plans": [
        {
            "id": "virtual-call",
            "badgeEn": "India + Global",
            "badgeHi": "भारत + ग्लोबल",
            "titleEn": "Virtual Listening & Check-In",
            "titleHi": "वर्चुअल लिसनिंग और चेक-इन",
            "subtitleEn": "Calm, judgment-free voice or video conversations from anywhere in the world.",
            "subtitleHi": "दुनिया के किसी भी कोने से सुकून भरी वॉइस या वीडियो बातचीत।",
            "priceInr": "₹399 / 45 min",
            "priceUsd": "$9 / 45 min",
            "featuresEn": ["Same dedicated companion every session", "Conversations in English or Hindi", "Flexible scheduling across global time zones"],
            "featuresHi": ["हर सेशन में वही एक तय साथी", "शुद्ध हिंदी या अंग्रेज़ी में बातचीत", "ग्लोबल टाइम ज़ोन के अनुसार सुविधाजनक समय"],
            "active": True,
        },
        {
            "id": "ncr-trial",
            "badgeEn": "In-Person Trial",
            "badgeHi": "परिचय विज़िट",
            "titleEn": "First Home / Escort Familiarization Visit",
            "titleHi": "पहली होम या आउटिंग परिचय विज़िट",
            "subtitleEn": "Meet your police-verified buddy in person for walks, errands, temple, or hospital visits.",
            "subtitleHi": "सैर, अस्पताल, मंदिर या शॉपिंग से पहले अपने पुलिस-वेरिफाइड साथी से व्यक्तिगत रूप से मिलें।",
            "priceInr": "₹699 / 90 min",
            "priceUsd": "$12 / 90 min",
            "featuresEn": ["Government ID & police-verified companion", "Walks, temple, shopping, or OPD accompaniment", "Instant WhatsApp check-in update sent to family"],
            "featuresHi": ["सरकारी पहचान पत्र और पुलिस-वेरिफाइड साथी", "सैर, मंदिर, शॉपिंग या अस्पताल में साथ", "परिवार को तुरंत व्हाट्सएप पर विज़िट अपडेट"],
            "active": True,
        },
        {
            "id": "nri-parents",
            "badgeEn": "Most Popular",
            "badgeHi": "सबसे लोकप्रिय",
            "titleEn": "Fixed Personal Companion (Monthly)",
            "titleHi": "फिक्स्ड पर्सनल साथी (मासिक प्लान)",
            "subtitleEn": "Consistent weekly visits or virtual sessions with full family updates.",
            "subtitleHi": "नियमित साप्ताहिक विज़िट या वर्चुअल सेशन और परिवार को पूरी रिपोर्ट।",
            "priceInr": "₹4,999 / month (8 sessions)",
            "priceUsd": "$69 / month (8 sessions)",
            "featuresEn": ["One fixed companion assigned—no rotating strangers", "Emotional listening + physical escort options", "Written summary and check-in confirmation every visit"],
            "featuresHi": ["सिर्फ़ एक स्थायी साथी—बार-बार अनजान चेहरा नहीं", "भावनात्मक और फिजिकल दोनों सहायता विकल्प", "हर विज़िट के बाद परिवार को विस्तृत अपडेट"],
            "active": True,
        },
    ],
    "buddies": [
        {
            "id": "buddy-1",
            "name": "Amit Pandey",
            "initials": "AP",
            "roleEn": "Founder & Personal Companion · Noida, Delhi-NCR & Virtual",
            "roleHi": "संस्थापक एवं पर्सनल साथी · नोएडा, दिल्ली-एनसीआर और वर्चुअल",
            "cityEn": "Noida, South Delhi & Global Virtual",
            "cityHi": "नोएडा, दक्षिण दिल्ली और ग्लोबल वर्चुअल",
            "languagesEn": "English, Hindi",
            "languagesHi": "अंग्रेज़ी, हिंदी",
            "specialtiesEn": "Emotional listening, hospital OPD, temple outings, shopping & city guide",
            "specialtiesHi": "सहानुभूतिपूर्ण संवाद, अस्पताल विज़िट, मंदिर दर्शन, शॉपिंग व शहर गाइड",
            "verificationEn": "Aadhaar KYC + Police Verified • Non-Clinical",
            "verificationHi": "आधार KYC + पुलिस वेरिफाइड • नॉन-क्लिनिकल",
            "bioEn": "Based in Noida, building genuine long-term trust with seniors, professionals, and global families.",
            "bioHi": "नोएडा से संचालित—बुजुर्गों, अकेले वयस्कों और परिवारों के लिए भरोसेमंद, परिवार जैसा साथ।",
            "active": True,
        },
        {
            "id": "buddy-2",
            "name": "Meera Kapoor",
            "initials": "MK",
            "roleEn": "Senior & Lifestyle Companion · Gurugram & Worldwide",
            "roleHi": "सीनियर एवं लाइफस्टाइल साथी · गुरुग्राम और विश्व स्तर पर",
            "cityEn": "Gurugram & Virtual Worldwide",
            "cityHi": "गुरुग्राम और विश्वव्यापी वर्चुअल",
            "languagesEn": "English, Hindi, Punjabi",
            "languagesHi": "अंग्रेज़ी, हिंदी, पंजाबी",
            "specialtiesEn": "Daily check-in calls, temple & shopping buddy, warm conversation",
            "specialtiesHi": "दैनिक चेक-इन कॉल, मंदिर व शॉपिंग साथी, आत्मीय संवाद",
            "verificationEn": "Aadhaar KYC + Police Verified • Non-Clinical",
            "verificationHi": "आधार KYC + पुलिस वेरिफाइड • नॉन-क्लिनिकल",
            "bioEn": "Warm, patient companion helping elders stay active and helping newcomers feel right at home.",
            "bioHi": "धैर्यवान और आत्मीय साथी जो बुजुर्गों को सक्रिय रखने और नए लोगों को घर जैसा महसूस कराने में मदद करती हैं।",
            "active": True,
        },
    ],
    "faqs": [
        {
            "id": "faq-1",
            "qEn": "Is this medical therapy or psychiatric counseling?",
            "qHi": "क्या यह मेडिकल थेरेपी या मानसिक रोगों का इलाज है?",
            "aEn": "No. EkPal and KinlyPal provide strictly non-clinical human companionship, active listening, and daily assistance. We do not diagnose or treat medical conditions.",
            "aHi": "नहीं। EkPal और KinlyPal पूरी तरह से नॉन-क्लिनिकल मानव संगति और दैनिक सहायता सेवा है। हम कोई चिकित्सा या मनोवैज्ञानिक उपचार नहीं करते हैं।",
        },
        {
            "id": "faq-2",
            "qEn": "Will we meet a different person every time?",
            "qHi": "क्या हर बार कोई नया व्यक्ति आएगा?",
            "aEn": "Never. Our Fixed Personal Companion model assigns one consistent, vetted buddy so real comfort and family-like trust develop over time.",
            "aHi": "बिल्कुल नहीं। हमारा 'फिक्स्ड पर्सनल साथी' मॉडल हमेशा एक ही सत्यापित साथी उपलब्ध कराता है ताकि परिवार जैसा विश्वास बन सके।",
        },
        {
            "id": "faq-3",
            "qEn": "How do you ensure safety during in-person visits and outings?",
            "qHi": "होम विज़िट, मंदिर, शॉपिंग या इवेंट साथ के दौरान सुरक्षा कैसे सुनिश्चित होती है?",
            "aEn": "Every in-person companion completes Government ID KYC and police verification, and visits are strictly platonic with live check-in/check-out logs.",
            "aHi": "हर साथी का सरकारी पहचान पत्र (KYC) और पुलिस वेरिफिकेशन अनिवार्य है, और हर विज़िट का समय व अपडेट लॉग किया जाता है।",
        },
    ],
    "payments": {
        "upiId": "8448706929-2@ibl",
        "razorpayLinkIn": "",
        "stripeLinkGlobal": "",
        "noteEn": "Start with a free 10-min intro call or pay directly via UPI / Razorpay (India ₹) or Stripe / Card (Global $).",
        "noteHi": "पहले मुफ़्त 10-मिनट इंट्रो कॉल चुनें या सीधे UPI / Razorpay (भारत ₹) अथवा Card / Stripe (ग्लोबल $) से भुगतान करें।",
    },
    "templates": {
        "inquiry": {
            "emailSubject": "[{{brand}}] Thank you for reaching out, {{name}}!",
            "emailBody": (
                "Dear {{name}},\n\nThank you for contacting {{brand}} regarding {{category}} ({{plan}}).\n\n"
                "What happens next:\n1. Our coordinator will contact you on {{phone}} to schedule your free 10-min intro call.\n"
                "2. Every companion is Aadhaar KYC + Police Verified for strictly non-clinical human companionship.\n\n"
                "Direct WhatsApp: {{whatsapp}}\nWarm regards,\n{{brand}} Support ({{supportEmail}})"
            ),
            "smsWhatsappBody": (
                "Hi {{name}}, thank you for contacting {{brand}} for {{category}}! Our coordinator will reach out shortly. WhatsApp: {{whatsapp}}."
            ),
        },
        "trial": {
            "emailSubject": "[{{brand}}] Your Familiarization Trial Request is Confirmed, {{name}}",
            "emailBody": (
                "Dear {{name}},\n\nWe received your familiarization visit / trial request on {{brand}} ({{plan}}).\n"
                "We will share your verified companion profile before your session.\n\nWarm regards,\n{{brand}} Care Team ({{supportEmail}})"
            ),
            "smsWhatsappBody": (
                "Hello {{name}}, your {{brand}} trial ({{plan}}) is logged! We will share companion details shortly on WhatsApp {{whatsapp}}."
            ),
        },
        "newsletter": {
            "emailSubject": "Welcome to {{brand}} — Elder Care & Companionship Guide",
            "emailBody": (
                "Namaste {{name}},\n\nWelcome to the {{brand}} community! Thank you for subscribing to our Elder Care & Companionship Guide.\n"
                "Reply anytime or message us on WhatsApp {{whatsapp}}.\n\nWarm regards,\n{{brand}} Team"
            ),
            "smsWhatsappBody": (
                "Welcome to {{brand}}, {{name}}! Thank you for subscribing to our updates. Reach us anytime at {{whatsapp}}."
            ),
        },
    },
    "disclaimerEn": (
        "Important Notice: EkPal and KinlyPal provide strictly non-clinical human companionship, "
        "active listening, and everyday buddy support. We do NOT provide medical, psychological, "
        "or psychiatric diagnosis or treatment. In an emergency or mental health crisis, please "
        "contact a licensed doctor or your local emergency helpline immediately."
    ),
    "disclaimerHi": (
        "महत्वपूर्ण सूचना: EkPal और KinlyPal पूरी तरह नॉन-क्लिनिकल मानव संगति, सक्रिय श्रवण (Active Listening) "
        "और दैनिक सहायता सेवाएँ प्रदान करते हैं। हम किसी भी प्रकार का चिकित्सीय, मनोवैज्ञानिक या मनोरोग संबंधी निदान "
        "या उपचार नहीं करते हैं। किसी भी आपातकालीन स्थिति में तुरंत चिकित्सक या आधिकारिक हेल्पलाइन से संपर्क करें।"
    ),
}


def get_conn() -> sqlite3.Connection:
    """Open a SQLite connection with row access by column name."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def hash_pin(pin: str, salt: str) -> str:
    """Derive a salted PBKDF2 hash for the admin PIN."""
    digest = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt.encode("utf-8"), 120_000)
    return digest.hex()


def init_db() -> None:
    """Create tables and seed default site configuration and admin credentials."""
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS site_config (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                data TEXT NOT NULL,
                updated_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS admin_auth (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                salt TEXT NOT NULL,
                pin_hash TEXT NOT NULL,
                updated_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS admin_sessions (
                token TEXT PRIMARY KEY,
                expires_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                full_name TEXT NOT NULL,
                contact TEXT NOT NULL,
                city_country TEXT NOT NULL,
                age_group TEXT NOT NULL,
                service_mode TEXT NOT NULL,
                plan_id TEXT NOT NULL,
                preferred_language TEXT NOT NULL,
                notes TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'new',
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS newsletter_subscribers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                preferred_language TEXT NOT NULL,
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS notification_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                channel TEXT NOT NULL,
                recipient TEXT NOT NULL,
                subject TEXT NOT NULL,
                body TEXT NOT NULL,
                delivery_status TEXT NOT NULL,
                created_at INTEGER NOT NULL
            );
            """
        )

        now = int(time.time())
        existing_site = conn.execute("SELECT id FROM site_config WHERE id = 1").fetchone()
        if not existing_site:
            conn.execute(
                "INSERT INTO site_config (id, data, updated_at) VALUES (1, ?, ?)",
                (json.dumps(DEFAULT_SITE_CONFIG, ensure_ascii=False), now),
            )

        existing_auth = conn.execute("SELECT id FROM admin_auth WHERE id = 1").fetchone()
        if not existing_auth:
            salt = secrets.token_hex(16)
            conn.execute(
                "INSERT INTO admin_auth (id, salt, pin_hash, updated_at) VALUES (1, ?, ?, ?)",
                (salt, hash_pin(DEFAULT_ADMIN_PIN, salt), now),
            )


def fill_template(text: str, values: dict) -> str:
    """Substitute {{key}} placeholders safely in notification templates."""
    out = str(text or "")
    for key, val in values.items():
        out = out.replace("{{" + str(key) + "}}", str(val or ""))
    return out


def log_event_notifications(conn, event_type: str, values: dict, email: str, phone: str) -> None:
    """Render event message templates for email, WhatsApp, and SMS and record queue logs."""
    row = conn.execute("SELECT data FROM site_config WHERE id = 1").fetchone()
    cfg = json.loads(row["data"]) if row else DEFAULT_SITE_CONFIG
    tpl = (cfg.get("templates") or DEFAULT_SITE_CONFIG["templates"]).get(
        event_type, DEFAULT_SITE_CONFIG["templates"]["inquiry"]
    )
    now = int(time.time())
    email_subj = fill_template(tpl.get("emailSubject", ""), values)
    email_body = fill_template(tpl.get("emailBody", ""), values)
    short_body = fill_template(tpl.get("smsWhatsappBody", ""), values)

    if email:
        conn.execute(
            """
            INSERT INTO notification_logs (event_type, channel, recipient, subject, body, delivery_status, created_at)
            VALUES (?, 'email', ?, ?, ?, 'queued_api_key_needed', ?)
            """,
            (event_type, email[:120], email_subj[:200], email_body[:2000], now),
        )
    if phone:
        for ch in ("whatsapp", "sms"):
            conn.execute(
                """
                INSERT INTO notification_logs (event_type, channel, recipient, subject, body, delivery_status, created_at)
                VALUES (?, ?, ?, ?, ?, 'queued_api_key_needed', ?)
                """,
                (event_type, ch, phone[:80], event_type, short_body[:800], now),
            )


def load_site_config() -> dict:
    """Return the persisted site configuration JSON."""
    with get_conn() as conn:
        row = conn.execute("SELECT data FROM site_config WHERE id = 1").fetchone()
        return json.loads(row["data"]) if row else DEFAULT_SITE_CONFIG


def save_site_config(payload: dict) -> dict:
    """Validate and persist updated site configuration."""
    required_keys = {"brands", "plans", "buddies", "faqs"}
    if not required_keys.issubset(payload.keys()) or not (
        "disclaimerEn" in payload or "disclaimer" in payload
    ):
        raise ValueError("Missing required configuration sections")
    now = int(time.time())
    with get_conn() as conn:
        conn.execute(
            "UPDATE site_config SET data = ?, updated_at = ? WHERE id = 1",
            (json.dumps(payload, ensure_ascii=False), now),
        )
    return payload


def verify_admin_token(token: str) -> bool:
    """Verify an active admin session token and purge expired ones."""
    if not token:
        return False
    now = int(time.time())
    with get_conn() as conn:
        conn.execute("DELETE FROM admin_sessions WHERE expires_at < ?", (now,))
        row = conn.execute(
            "SELECT token FROM admin_sessions WHERE token = ? AND expires_at >= ?",
            (token, now),
        ).fetchone()
        return row is not None


class PlatformHandler(BaseHTTPRequestHandler):
    """HTTP handler serving static frontend assets and JSON CMS/booking APIs."""

    head_only = False

    def log_message(self, format: str, *args) -> None:
        return

    def _maybe_gzip(self, data: bytes, content_type: str) -> tuple[bytes, str | None]:
        accept = self.headers.get("Accept-Encoding", "")
        compressible = any(
            token in content_type
            for token in ("text/", "json", "javascript", "xml", "svg")
        )
        if compressible and "gzip" in accept and len(data) > 512:
            return gzip.compress(data, compresslevel=6), "gzip"
        return data, None

    def send_bytes(
        self,
        status: int,
        data: bytes,
        content_type: str,
        cache_control: str = "no-store",
        extra_headers: dict | None = None,
    ) -> None:
        payload, encoding = self._maybe_gzip(data, content_type)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", cache_control)
        if encoding:
            self.send_header("Content-Encoding", encoding)
            self.send_header("Vary", "Accept-Encoding")
        if extra_headers:
            for key, value in extra_headers.items():
                self.send_header(key, value)
        self.end_headers()
        if not self.head_only:
            self.wfile.write(payload)

    def send_json(self, status: int, body: dict) -> None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_bytes(status, data, "application/json; charset=utf-8", "no-store")

    def read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > 1_000_000:
            raise ValueError("Invalid request body size")
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def require_admin(self) -> bool:
        token = self.headers.get("X-Admin-Token", "").strip()
        if not verify_admin_token(token):
            self.send_json(HTTPStatus.UNAUTHORIZED, {"error": "Admin login required"})
            return False
        return True

    def send_text(self, status: int, body: str, content_type: str, cache_control: str = "no-store") -> None:
        self.send_bytes(status, body.encode("utf-8"), content_type, cache_control)

    def send_redirect(self, location: str, status: int = HTTPStatus.MOVED_PERMANENTLY) -> None:
        self.send_response(status)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_HEAD(self) -> None:
        self.head_only = True
        try:
            self.do_GET()
        finally:
            self.head_only = False

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        host = seo_pages.host_from_headers(self.headers)
        lang = seo_pages.lang_from_query(parsed.query)
        clean_path = seo_pages.normalize_path(path)

        www_target = seo_pages.www_redirect_location(host, self.path)
        if www_target:
            self.send_redirect(www_target)
            return

        if clean_path == "/vacation-buddy":
            self.send_redirect("/tour-and-vacation-buddy")
            return

        blog_target = seo_pages.blog_redirect(clean_path, host)
        if blog_target:
            self.send_redirect(blog_target)
            return

        if clean_path == "/stories":
            self.serve_static("/stories.html")
            return

        if clean_path == "/robots.txt":
            self.send_text(HTTPStatus.OK, seo_pages.render_robots(host), "text/plain; charset=utf-8")
            return
        if clean_path == "/sitemap.xml":
            self.send_text(HTTPStatus.OK, seo_pages.render_sitemap(host), "application/xml; charset=utf-8")
            return
        if clean_path == "/llms.txt":
            self.send_text(HTTPStatus.OK, seo_pages.render_llms(host), "text/plain; charset=utf-8")
            return
        if clean_path == f"/{seo_pages.INDEXNOW_KEY}.txt":
            self.send_text(HTTPStatus.OK, seo_pages.render_indexnow_key(), "text/plain; charset=utf-8")
            return

        seo_html = seo_pages.render_seo_page(clean_path, host, lang)
        if seo_html:
            self.send_text(HTTPStatus.OK, seo_html, "text/html; charset=utf-8")
            return

        blog_html = seo_pages.render_blog(clean_path, host, lang)
        if blog_html:
            self.send_text(HTTPStatus.OK, blog_html, "text/html; charset=utf-8")
            return
        if clean_path == "/blog" or clean_path.startswith("/blog/"):
            self.send_error(HTTPStatus.NOT_FOUND, "Not Found")
            return

        if path == "/api/health":
            self.send_json(HTTPStatus.OK, {"ok": True})
            return

        if path == "/api/site":
            self.send_json(HTTPStatus.OK, {"config": load_site_config()})
            return

        if path == "/api/admin/bookings":
            if not self.require_admin():
                return
            with get_conn() as conn:
                rows = conn.execute(
                    "SELECT * FROM bookings ORDER BY created_at DESC, id DESC"
                ).fetchall()
            self.send_json(HTTPStatus.OK, {"bookings": [dict(r) for r in rows]})
            return

        if path == "/api/admin/subscribers":
            if not self.require_admin():
                return
            with get_conn() as conn:
                subs = conn.execute(
                    "SELECT * FROM newsletter_subscribers ORDER BY created_at DESC, id DESC"
                ).fetchall()
                logs = conn.execute(
                    "SELECT * FROM notification_logs ORDER BY created_at DESC, id DESC LIMIT 100"
                ).fetchall()
            self.send_json(
                HTTPStatus.OK,
                {"subscribers": [dict(r) for r in subs], "logs": [dict(r) for r in logs]},
            )
            return

        self.serve_static(path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json_body()
        except Exception as exc:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": f"Invalid JSON: {exc}"})
            return

        if path == "/api/bookings":
            self.handle_create_booking(body)
            return

        if path == "/api/newsletter":
            self.handle_newsletter_signup(body)
            return

        if path == "/api/admin/login":
            self.handle_admin_login(body)
            return

        if path == "/api/admin/logout":
            token = self.headers.get("X-Admin-Token", "").strip()
            if token:
                with get_conn() as conn:
                    conn.execute("DELETE FROM admin_sessions WHERE token = ?", (token,))
            self.send_json(HTTPStatus.OK, {"ok": True})
            return

        if path == "/api/admin/pin":
            if not self.require_admin():
                return
            self.handle_change_pin(body)
            return

        self.send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})

    def do_PUT(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json_body()
        except Exception as exc:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": f"Invalid JSON: {exc}"})
            return

        if path == "/api/admin/site":
            if not self.require_admin():
                return
            try:
                updated = save_site_config(body.get("config", body))
                self.send_json(HTTPStatus.OK, {"config": updated})
            except ValueError as exc:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            return

        if path.startswith("/api/admin/bookings/"):
            if not self.require_admin():
                return
            self.handle_update_booking(path, body)
            return

        self.send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})

    def handle_create_booking(self, body: dict) -> None:
        full_name = str(body.get("fullName", "")).strip()
        phone = str(body.get("phone", "")).strip()
        email = str(body.get("email", "")).strip()
        contact = str(body.get("contact", "")).strip() or " | ".join(x for x in (phone, email) if x)
        if not phone and "@" not in contact:
            phone = contact
        if not email and "@" in contact:
            email = contact
        if len(full_name) < 2 or len(contact) < 4:
            self.send_json(
                HTTPStatus.BAD_REQUEST,
                {"error": "Please enter your name and WhatsApp/email contact."},
            )
            return

        brand_domain = str(body.get("brand", "ekpal.in"))[:40]
        plan_id = str(body.get("planId", "intro-call"))[:60]
        age_group = str(body.get("ageGroup", "adult"))[:40]
        now = int(time.time())
        with get_conn() as conn:
            cur = conn.execute(
                """
                INSERT INTO bookings (
                    brand, full_name, contact, city_country, age_group,
                    service_mode, plan_id, preferred_language, notes, status, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', ?)
                """,
                (
                    brand_domain,
                    full_name[:120],
                    contact[:120],
                    str(body.get("cityCountry", ""))[:120],
                    age_group,
                    str(body.get("serviceMode", "virtual"))[:60],
                    plan_id,
                    str(body.get("preferredLanguage", "Hindi / English"))[:60],
                    str(body.get("notes", ""))[:800],
                    now,
                ),
            )
            booking_id = cur.lastrowid
            event_type = "trial" if "trial" in plan_id else "inquiry"
            is_in = "ekpal" in brand_domain.lower()
            brand_info = DEFAULT_SITE_CONFIG["brands"]["in" if is_in else "global"]
            log_event_notifications(
                conn,
                event_type,
                {
                    "name": full_name,
                    "brand": brand_info["name"],
                    "category": age_group,
                    "plan": plan_id,
                    "phone": phone or contact,
                    "whatsapp": brand_info["whatsapp"],
                    "supportEmail": brand_info.get("supportEmail", brand_info["email"]),
                },
                email,
                phone,
            )

        self.send_json(HTTPStatus.CREATED, {"ok": True, "bookingId": booking_id})

    def handle_newsletter_signup(self, body: dict) -> None:
        name = str(body.get("name", "")).strip() or "Friend"
        email = str(body.get("email", "")).strip().lower()
        phone = str(body.get("phone", "")).strip()
        if "@" not in email or len(email) < 5:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Please enter a valid email address."})
            return

        brand_domain = str(body.get("brand", "kinlypal.com"))[:40]
        lang = str(body.get("preferredLanguage", "English"))[:40]
        now = int(time.time())
        with get_conn() as conn:
            conn.execute(
                """
                INSERT INTO newsletter_subscribers (brand, name, email, phone, preferred_language, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(email) DO UPDATE SET name=excluded.name, phone=excluded.phone, preferred_language=excluded.preferred_language
                """,
                (brand_domain, name[:120], email[:140], phone[:80], lang, now),
            )
            sub_row = conn.execute("SELECT id FROM newsletter_subscribers WHERE email = ?", (email,)).fetchone()
            is_in = "ekpal" in brand_domain.lower()
            brand_info = DEFAULT_SITE_CONFIG["brands"]["in" if is_in else "global"]
            log_event_notifications(
                conn,
                "newsletter",
                {
                    "name": name,
                    "brand": brand_info["name"],
                    "category": "Newsletter Guide",
                    "plan": "Newsletter",
                    "phone": phone,
                    "whatsapp": brand_info["whatsapp"],
                    "supportEmail": brand_info.get("supportEmail", brand_info["email"]),
                },
                email,
                phone,
            )

        self.send_json(HTTPStatus.CREATED, {"ok": True, "subscriberId": sub_row["id"] if sub_row else 1})

    def handle_admin_login(self, body: dict) -> None:
        pin = str(body.get("pin", "")).strip()
        with get_conn() as conn:
            row = conn.execute("SELECT salt, pin_hash FROM admin_auth WHERE id = 1").fetchone()
            if not row or not secrets.compare_digest(hash_pin(pin, row["salt"]), row["pin_hash"]):
                self.send_json(HTTPStatus.UNAUTHORIZED, {"error": "Incorrect Admin PIN"})
                return
            token = secrets.token_urlsafe(32)
            expires_at = int(time.time()) + SESSION_TTL_SECONDS
            conn.execute(
                "INSERT INTO admin_sessions (token, expires_at) VALUES (?, ?)",
                (token, expires_at),
            )
        self.send_json(HTTPStatus.OK, {"token": token, "expiresAt": expires_at})

    def handle_change_pin(self, body: dict) -> None:
        new_pin = str(body.get("newPin", "")).strip()
        if len(new_pin) < 4:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "PIN must be at least 4 characters"})
            return
        salt = secrets.token_hex(16)
        now = int(time.time())
        with get_conn() as conn:
            conn.execute(
                "UPDATE admin_auth SET salt = ?, pin_hash = ?, updated_at = ? WHERE id = 1",
                (salt, hash_pin(new_pin, salt), now),
            )
        self.send_json(HTTPStatus.OK, {"ok": True})

    def handle_update_booking(self, path: str, body: dict) -> None:
        booking_id_str = path.rsplit("/", 1)[-1]
        if not booking_id_str.isdigit():
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid booking ID"})
            return
        status = str(body.get("status", "")).strip()
        if status not in {"new", "contacted", "scheduled", "completed", "archived"}:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid booking status"})
            return
        with get_conn() as conn:
            conn.execute(
                "UPDATE bookings SET status = ? WHERE id = ?",
                (status, int(booking_id_str)),
            )
        self.send_json(HTTPStatus.OK, {"ok": True})

    def serve_static(self, raw_path: str) -> None:
        clean = raw_path.lstrip("/")
        if clean in ("", "/"):
            clean = "index.html"
        elif clean == "admin":
            clean = "admin.html"

        target = (PUBLIC_DIR / clean).resolve()
        if PUBLIC_DIR not in target.parents and target != PUBLIC_DIR:
            self.send_error(HTTPStatus.FORBIDDEN, "Forbidden")
            return
        accept = self.headers.get("Accept", "")
        if target.suffix.lower() in {".jpg", ".jpeg", ".png"} and "image/webp" in accept:
            webp_target = target.with_suffix(".webp")
            if webp_target.is_file():
                target = webp_target
        if not target.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "Not Found")
            return

        content_type, _ = mimetypes.guess_type(str(target))
        data = target.read_bytes()
        host = seo_pages.host_from_headers(self.headers)
        lang = seo_pages.lang_from_query(urlparse(self.path).query)
        if clean in ("index.html",) or raw_path in ("/", ""):
            html = seo_pages.inject_homepage_seo(data.decode("utf-8"), host, lang)
            data = html.encode("utf-8")
            content_type = "text/html"
        elif clean == "stories.html":
            html = seo_pages.inject_stories_seo(data.decode("utf-8"), host, lang)
            data = html.encode("utf-8")
            content_type = "text/html"
        elif clean == "cards.html":
            html = seo_pages.inject_simple_page_seo(
                data.decode("utf-8"),
                host,
                "/cards.html",
                "Executive Visiting Cards — EkPal.in & KinlyPal.com",
                "Printable visiting cards for EkPal.in and KinlyPal.com strictly non-intimate human companionship.",
            )
            data = html.encode("utf-8")
            content_type = "text/html"
        elif clean == "admin.html":
            html = seo_pages.inject_simple_page_seo(
                data.decode("utf-8"),
                host,
                "/admin",
                "Admin Dashboard — EkPal.in & KinlyPal.com",
                "Admin dashboard for EkPal.in and KinlyPal.com bookings and site content.",
            )
            data = html.encode("utf-8")
            content_type = "text/html"
        cache_control = "no-store"
        if clean.startswith("images/") or clean.endswith((".js", ".css", ".png", ".jpg", ".webp", ".svg", ".ico")):
            cache_control = "public, max-age=604800"
        guessed = content_type or "application/octet-stream"
        if guessed.startswith("text/") or guessed in {"application/javascript", "application/json", "image/svg+xml"}:
            guessed = f"{guessed}; charset=utf-8"
        self.send_bytes(HTTPStatus.OK, data, guessed, cache_control)


def run() -> None:
    """Initialize SQLite storage and start the HTTP server."""
    init_db()
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    # Production on the VPS binds locally; nginx terminates TLS and proxies here.
    server = ThreadingHTTPServer((host, port), PlatformHandler)
    print(f"EkPal & KinlyPal server running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
