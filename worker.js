/**
 * Cloudflare Worker + D1 (SQLite) backend for EkPal.in & KinlyPal.com.
 * Serves static assets via env.ASSETS and persistent CMS/booking APIs via env.DB.
 */

import { handlePublicSeo } from "./seo-pages.js";

const SESSION_TTL_SECONDS = 60 * 60 * 24 * 7;

const DEFAULT_CONFIG = {
  navLabels: {
    en: {
      audience: "Who We Help",
      categories: "Service Guide",
      how: "How It Works",
      plans: "Plans",
      safety: "Safety",
      book: "Book Call",
    },
    hi: {
      audience: "हम किसकी मदद करते हैं",
      categories: "सेवा गाइड",
      how: "कैसे काम करता है",
      plans: "प्लान्स",
      safety: "सुरक्षा",
      book: "कॉल बुक करें",
    },
  },
  brands: {
    in: {
      name: "EkPal",
      domain: "ekpal.in",
      whatsapp: "+91 92175 45701",
      email: "hello@ekpal.in",
      supportEmail: "help@ekpal.in",
      heroBadgeEn: "For Delhi-NCR & India",
      heroBadgeHi: "दिल्ली-एनसीआर और पूरे भारत के लिए",
      heroTitleEn: "A trusted human companion who listens, cares, and walks beside you.",
      heroTitleHi: "एक भरोसेमंद साथी, जो आपकी बात सुने, समझे और साथ चले।",
      heroSubEn: "Police-verified, fixed personal companions for elder care, loneliness support, and everyday errands across Delhi-NCR and virtual calls across India.",
      heroSubHi: "बुजुर्गों की देखभाल, अकेलेपन से राहत और दैनिक कार्यों में सहायता के लिए पुलिस-वेरिफाइड स्थायी साथी—दिल्ली-एनसीआर में घर पर और पूरे भारत में कॉल पर।",
    },
    global: {
      name: "KinlyPal",
      domain: "kinlypal.com",
      whatsapp: "+91 92175 45701",
      email: "hello@kinlypal.com",
      supportEmail: "help@kinlypal.com",
      heroBadgeEn: "For the Global Audience",
      heroBadgeHi: "विश्वव्यापी ग्राहकों के लिए",
      heroTitleEn: "A warm, steady human companion—wherever you are in the world.",
      heroTitleHi: "एक आत्मीय और विश्वसनीय मानव साथी—चाहे आप दुनिया में कहीं भी हों।",
      heroSubEn: "Non-clinical emotional listening, daily check-ins worldwide, and dedicated human companionship tailored across every time zone.",
      heroSubHi: "विश्व स्तर पर सहानुभूतिपूर्ण बातचीत, दैनिक चेक-इन और हर टाइम ज़ोन के अनुसार भरोसेमंद मानवीय संगति।",
    },
  },
  categories: [
    {
      id: "emotional-listening",
      icon: "🎧",
      prop: "phone",
      tagEn: "EMOTIONAL · 0:30",
      tagHi: "भावनात्मक · 0:30",
      titleEn: "Loneliness & Heart-to-Heart Listening",
      titleHi: "अकेलापन और दिल की बात सुनना",
      descEn: "Someone feeling lonely or overwhelmed calls in, and a steady, empathetic companion listens patiently without judgment.",
      descHi: "जब कोई अकेला या परेशान महसूस करे, तो कॉल करने पर एक धैर्यवान साथी बिना जजमेंट के पूरी बात सुनता है।",
      scenes: [
        { speaker: "priya", listener: "amit", badge: "Feeling Alone", lineEn: "I moved to a new city and have nobody to talk to after work.", lineHi: "मैं नए शहर में आया हूँ और काम के बाद बात करने के लिए कोई नहीं है।" },
        { speaker: "amit", listener: "priya", badge: "Instant Human Call", lineEn: "You do not have to go through heavy evenings alone. Let us connect you right now.", lineHi: "आपको अकेले परेशान होने की ज़रूरत नहीं है। हम अभी आपको एक साथी से जोड़ते हैं।" },
        { speaker: "meera", listener: "priya", badge: "Patient Listening", lineEn: "Tell me everything on your mind—your stress, your story. I am here to listen calmly.", lineHi: "अपने मन की हर बात, तनाव और अनुभव आराम से साझा करें—मैं ध्यान से सुन रही हूँ।" },
        { speaker: "priya", listener: "meera", badge: "Lighter & Heard", lineEn: "Having a real, non-clinical friend who remembers my story makes life feel lighter.", lineHi: "एक सच्चा, भरोसेमंद दोस्त होने से मन बहुत हल्का महसूस होता है।" },
      ],
    },
    {
      id: "hospital-escort",
      icon: "🏥",
      prop: "hospital",
      tagEn: "ELDER CARE · 0:30",
      tagHi: "अस्पताल साथ · 0:30",
      titleEn: "Hospital & Doctor Appointment Escort",
      titleHi: "अस्पताल और डॉक्टर विज़िट साथी",
      descEn: "For NRI or working children abroad: our verified buddy picks up your parents, handles queues/OPD visits, and sends live updates.",
      descHi: "विदेश या बाहर रहने वाले बच्चों के माता-पिता को अस्पताल ले जाना, ओपीडी में साथ रहना और परिवार को लाइव अपडेट भेजना।",
      scenes: [
        { speaker: "priya", listener: "amit", badge: "NRI Family Worry", lineEn: "Dad has a cardiology checkup in Delhi tomorrow, and I am stuck abroad in London.", lineHi: "पापा की कल दिल्ली में डॉक्टर अपॉइंटमेंट है और मैं लंदन में हूँ—उन्हें कौन ले जाएगा?" },
        { speaker: "amit", listener: "priya", badge: "Verified Dispatch", lineEn: "Do not worry. Our Aadhaar and police-verified companion will arrive at his doorstep on time.", lineHi: "चिंता न करें। हमारा पुलिस-सत्यापित साथी समय पर घर पहुँचकर उन्हें साथ ले जाएगा।" },
        { speaker: "meera", listener: "sharma", badge: "OPD & Paperwork", lineEn: "Uncle, I have your file ready. Let us take the lift and finish your checkup comfortably.", lineHi: "अंकल, आपकी फ़ाइल तैयार है। चलिए आराम से लिफ्ट से चलकर डॉक्टर से मिलते हैं।" },
        { speaker: "sharma", listener: "meera", badge: "WhatsApp Update", lineEn: "Checkup went smoothly—and my daughter already got the update on WhatsApp.", lineHi: "जाँच बहुत आराम से हो गई—और बेटी को व्हाट्सएप पर पूरी रिपोर्ट भी मिल गई।" },
      ],
    },
    {
      id: "temple-darshan",
      icon: "🛕",
      prop: "temple",
      tagEn: "CULTURAL · 0:30",
      tagHi: "दर्शन व सैर · 0:30",
      titleEn: "Temple Darshan & Spiritual Outings",
      titleHi: "मंदिर दर्शन और सांस्कृतिक भ्रमण",
      descEn: "Respectful, patient companionship for elderly parents who wish to visit temples, parks, or community gatherings safely.",
      descHi: "बुजुर्ग माता-पिता को सम्मान और धैर्य के साथ मंदिर दर्शन, पार्क या धार्मिक कार्यक्रमों में सुरक्षित ले जाना।",
      scenes: [
        { speaker: "sharma", listener: "amit", badge: "Temple Visit Wish", lineEn: "I want to visit the temple this morning, but walking in crowds alone feels difficult.", lineHi: "सुबह मंदिर दर्शन करने का मन है, लेकिन भीड़ में अकेले जाना मुश्किल लगता है।" },
        { speaker: "amit", listener: "sharma", badge: "Dedicated Saathi", lineEn: "Your fixed buddy will walk beside you at your pace and stay till you return home safely.", lineHi: "आपका स्थायी साथी आपकी गति से साथ चलेगा और सुरक्षित घर तक छोड़कर आएगा।" },
        { speaker: "meera", listener: "sharma", badge: "Peaceful Darshan", lineEn: "Take your time, Uncle—I have your footwear and water right here with me.", lineHi: "आराम से दर्शन कीजिए अंकल—पानी और आपका सामान मेरे पास सुरक्षित है।" },
        { speaker: "sharma", listener: "meera", badge: "Joyful Return", lineEn: "Such a peaceful morning! Having respectful young company makes all the difference.", lineHi: "आज की सुबह बहुत सुखद रही! आत्मीय साथ मिलने से जीवन में नई ऊर्जा आ जाती है।" },
      ],
    },
    {
      id: "wedding-shopping",
      icon: "🛍️",
      prop: "shopping",
      tagEn: "LIFESTYLE · 0:30",
      tagHi: "शॉपिंग मदद · 0:30",
      titleEn: "Wedding & Occasion Shopping Buddy",
      titleHi: "शादी और त्योहार शॉपिंग साथी",
      descEn: "Need an honest second opinion, bag carrier, and energetic companion for wedding shopping, festive markets, or gifting?",
      descHi: "शादी की खरीदारी, त्योहार या बाज़ार के कामों में सही सलाह, सामान सँभालने और भरोसेमंद साथ के लिए।",
      scenes: [
        { speaker: "priya", listener: "amit", badge: "Wedding Prep", lineEn: "I have to shop across three busy markets for a family wedding and I am completely alone.", lineHi: "परिवार की शादी के लिए तीन बड़े बाज़ारों में शॉपिंग करनी है और मैं अकेली हूँ।" },
        { speaker: "amit", listener: "priya", badge: "Smart Buddy Match", lineEn: "Book a local companion who knows the markets, helps carry bags, and keeps you company.", lineHi: "ऐसा स्थानीय साथी बुक करें जो बाज़ार जानता हो, बैग सँभाले और अच्छा साथ दे।" },
        { speaker: "meera", listener: "priya", badge: "Honest Advice", lineEn: "This emerald shade suits you best! Let us compare the next boutique together.", lineHi: "यह रंग आप पर बहुत जँच रहा है! चलिए पास वाली दुकान में भी विकल्प देख लेते हैं।" },
        { speaker: "priya", listener: "meera", badge: "Stress-Free Day", lineEn: "Everything finished in half the time—and it actually felt fun like shopping with a friend.", lineHi: "सारी खरीदारी आधे समय में पूरी हो गई—बिल्कुल किसी दोस्त के साथ घूमने जैसा लगा।" },
      ],
    },
    {
      id: "city-social-guide",
      icon: "🌆",
      prop: "city",
      tagEn: "NEW IN CITY · 0:30",
      tagHi: "शहर व सोशल · 0:30",
      titleEn: "New-to-City Guide & Event Plus-One",
      titleHi: "नए शहर के गाइड और इवेंट साथी",
      descEn: "Relocated to a new city? Get a friendly platonic companion to explore neighborhoods, settle in, or attend social events together.",
      descHi: "नए शहर में शिफ्ट हुए हैं? शहर समझने, ज़रूरी सेटअप करने या किसी सामाजिक कार्यक्रम व पार्टी में सुरक्षित साथ के लिए।",
      scenes: [
        { speaker: "priya", listener: "amit", badge: "New City Move", lineEn: "I just relocated here—I need help exploring the city and a trusted plus-one for an event.", lineHi: "मैं अभी इस शहर में आया हूँ—शहर घूमने और एक इवेंट में साथ जाने के लिए कोई भरोसेमंद चाहिए।" },
        { speaker: "amit", listener: "priya", badge: "Platonic & Verified", lineEn: "Our verified companions provide strictly platonic, respectful company for city tours and events.", lineHi: "हमारे सत्यापित साथी पूरी तरह शालीन, सुरक्षित और भरोसेमंद कंपनी देते हैं।" },
        { speaker: "meera", listener: "priya", badge: "Local Insider", lineEn: "I will show you the best cafes, metro routes, and stay right with you at the gathering.", lineHi: "मैं आपको शहर के सुरक्षित रास्ते, कैफ़े दिखाऊँगी और पूरे इवेंट में साथ रहूँगी।" },
        { speaker: "priya", listener: "meera", badge: "Instant Belonging", lineEn: "I no longer feel like an outsider in this city—this service is a lifesaver.", lineHi: "अब इस नए शहर में अनजान जैसा नहीं लगता—यह सेवा सच में बहुत मददगार है।" },
      ],
    },
    {
      id: "elder-routine",
      icon: "☕",
      prop: "park",
      tagEn: "DAILY CARE · 0:30",
      tagHi: "दैनिक देखभाल · 0:30",
      titleEn: "Senior Daily Walks, Tea & Tech Help",
      titleHi: "बुजुर्गों की सैर, चाय और फ़ोन मदद",
      descEn: "Morning walks, newspaper reading, chess, smartphone/UPI safety guidance, and genuine intergenerational friendship.",
      descHi: "सुबह-शाम की सैर, अख़बार पढ़ना, खेल, स्मार्टफ़ोन व UPI सीखने में मदद और आत्मीय संगति।",
      scenes: [
        { speaker: "sharma", listener: "amit", badge: "Quiet Afternoons", lineEn: "My kids are busy all day and smartphones keep changing—I miss simple company.", lineHi: "बच्चे दिन भर व्यस्त रहते हैं और नया फ़ोन समझ नहीं आता—बस थोड़ी बात करने का मन रहता है।" },
        { speaker: "amit", listener: "sharma", badge: "Fixed Routine", lineEn: "We send the exact same friendly buddy twice a week for walks, tea, and easy tech help.", lineHi: "हम सप्ताह में दो बार वही एक साथी भेजते हैं जो सैर, चाय और फ़ोन सिखाने में मदद करे।" },
        { speaker: "meera", listener: "sharma", badge: "UPI & Video Calls", lineEn: "See how easy video calling your grandson is? Now let us enjoy our evening walk.", lineHi: "देखा पोते को वीडियो कॉल करना कितना आसान है? अब चलिए शाम की सैर पर चलते हैं।" },
        { speaker: "sharma", listener: "meera", badge: "Active & Smiling", lineEn: "I look forward to Tuesday and Friday visits every single week now!", lineHi: "अब मुझे हर हफ्ते अपने साथी के आने का इंतज़ार रहता है!" },
      ],
    },
  ],
  plans: [
    {
      id: "virtual-call",
      badgeEn: "India + Global",
      badgeHi: "भारत + ग्लोबल",
      titleEn: "Virtual Listening & Check-In",
      titleHi: "वर्चुअल लिसनिंग और चेक-इन",
      subtitleEn: "Calm, judgment-free voice or video conversations from anywhere in the world.",
      subtitleHi: "दुनिया के किसी भी कोने से सुकून भरी वॉइस या वीडियो बातचीत।",
      priceInr: "₹399 / 45 min",
      priceUsd: "$9 / 45 min",
      featuresEn: ["Same dedicated companion every session", "Conversations in English or Hindi", "Flexible scheduling across global time zones"],
      featuresHi: ["हर सेशन में वही एक तय साथी", "शुद्ध हिंदी या अंग्रेज़ी में बातचीत", "ग्लोबल टाइम ज़ोन के अनुसार सुविधाजनक समय"],
      active: true,
    },
    {
      id: "ncr-trial",
      badgeEn: "In-Person Trial",
      badgeHi: "परिचय विज़िट",
      titleEn: "First Home / Escort Familiarization Visit",
      titleHi: "पहली होम या आउटिंग परिचय विज़िट",
      subtitleEn: "Meet your police-verified buddy in person for walks, errands, temple, or hospital visits.",
      subtitleHi: "सैर, अस्पताल, मंदिर या शॉपिंग से पहले अपने पुलिस-वेरिफाइड साथी से व्यक्तिगत रूप से मिलें।",
      priceInr: "₹699 / 90 min",
      priceUsd: "$12 / 90 min",
      featuresEn: ["Government ID & police-verified companion", "Walks, temple, shopping, or OPD accompaniment", "Instant WhatsApp check-in update sent to family"],
      featuresHi: ["सरकारी पहचान पत्र और पुलिस-वेरिफाइड साथी", "सैर, मंदिर, शॉपिंग या अस्पताल में साथ", "परिवार को तुरंत व्हाट्सएप पर विज़िट अपडेट"],
      active: true,
    },
    {
      id: "nri-parents",
      badgeEn: "Most Popular",
      badgeHi: "सबसे लोकप्रिय",
      titleEn: "Fixed Personal Companion (Monthly)",
      titleHi: "फिक्स्ड पर्सनल साथी (मासिक प्लान)",
      subtitleEn: "Consistent weekly visits or virtual sessions with full family updates.",
      subtitleHi: "नियमित साप्ताहिक विज़िट या वर्चुअल सेशन और परिवार को पूरी रिपोर्ट।",
      priceInr: "₹4,999 / month (8 sessions)",
      priceUsd: "$69 / month (8 sessions)",
      featuresEn: ["One fixed companion assigned—no rotating strangers", "Emotional listening + physical escort options", "Written summary and check-in confirmation every visit"],
      featuresHi: ["सिर्फ़ एक स्थायी साथी—बार-बार अनजान चेहरा नहीं", "भावनात्मक और फिजिकल दोनों सहायता विकल्प", "हर विज़िट के बाद परिवार को विस्तृत अपडेट"],
      active: true,
    },
  ],
  buddies: [
    {
      id: "buddy-1",
      name: "Amit Pandey",
      initials: "AP",
      roleEn: "Founder & Personal Companion · Noida, Delhi-NCR & Virtual",
      roleHi: "संस्थापक एवं पर्सनल साथी · नोएडा, दिल्ली-एनसीआर और वर्चुअल",
      cityEn: "Noida, South Delhi & Global Virtual",
      cityHi: "नोएडा, दक्षिण दिल्ली और ग्लोबल वर्चुअल",
      languagesEn: "English, Hindi",
      languagesHi: "अंग्रेज़ी, हिंदी",
      specialtiesEn: "Emotional listening, hospital OPD, temple outings, shopping & city guide",
      specialtiesHi: "सहानुभूतिपूर्ण संवाद, अस्पताल विज़िट, मंदिर दर्शन, शॉपिंग व शहर गाइड",
      verificationEn: "Aadhaar KYC + Police Verified • Non-Clinical",
      verificationHi: "आधार KYC + पुलिस वेरिफाइड • नॉन-क्लिनिकल",
      bioEn: "Based in Noida, building genuine long-term trust with seniors, professionals, and global families.",
      bioHi: "नोएडा से संचालित—बुजुर्गों, अकेले वयस्कों और परिवारों के लिए भरोसेमंद, परिवार जैसा साथ।",
      active: true,
    },
    {
      id: "buddy-2",
      name: "Meera Kapoor",
      initials: "MK",
      roleEn: "Senior & Lifestyle Companion · Gurugram & Worldwide",
      roleHi: "सीनियर एवं लाइफस्टाइल साथी · गुरुग्राम और विश्व स्तर पर",
      cityEn: "Gurugram & Virtual Worldwide",
      cityHi: "गुरुग्राम और विश्वव्यापी वर्चुअल",
      languagesEn: "English, Hindi, Punjabi",
      languagesHi: "अंग्रेज़ी, हिंदी, पंजाबी",
      specialtiesEn: "Daily check-in calls, temple & shopping buddy, warm conversation",
      specialtiesHi: "दैनिक चेक-इन कॉल, मंदिर व शॉपिंग साथी, आत्मीय संवाद",
      verificationEn: "Aadhaar KYC + Police Verified • Non-Clinical",
      verificationHi: "आधार KYC + पुलिस वेरिफाइड • नॉन-क्लिनिकल",
      bioEn: "Warm, patient companion helping elders stay active and helping newcomers feel right at home.",
      bioHi: "धैर्यवान और आत्मीय साथी जो बुजुर्गों को सक्रिय रखने और नए लोगों को घर जैसा महसूस कराने में मदद करती हैं।",
      active: true,
    },
  ],
  faqs: [
    {
      id: "faq-1",
      qEn: "Is this medical therapy or psychiatric counseling?",
      qHi: "क्या यह मेडिकल थेरेपी या मानसिक रोगों का इलाज है?",
      aEn: "No. EkPal and KinlyPal provide strictly non-clinical human companionship, active listening, and daily assistance. We do not diagnose or treat medical conditions.",
      aHi: "नहीं। EkPal और KinlyPal पूरी तरह से नॉन-क्लिनिकल मानव संगति और दैनिक सहायता सेवा है। हम कोई चिकित्सा या मनोवैज्ञानिक उपचार नहीं करते हैं।",
    },
    {
      id: "faq-2",
      qEn: "Will we meet a different person every time?",
      qHi: "क्या हर बार कोई नया व्यक्ति आएगा?",
      aEn: "Never. Our Fixed Personal Companion model assigns one consistent, vetted buddy so real comfort and family-like trust develop over time.",
      aHi: "बिल्कुल नहीं। हमारा 'फिक्स्ड पर्सनल साथी' मॉडल हमेशा एक ही सत्यापित साथी उपलब्ध कराता है ताकि परिवार जैसा विश्वास बन सके।",
    },
    {
      id: "faq-3",
      qEn: "How do you ensure safety during in-person visits and outings?",
      qHi: "होम विज़िट, मंदिर, शॉपिंग या इवेंट साथ के दौरान सुरक्षा कैसे सुनिश्चित होती है?",
      aEn: "Every in-person companion completes Government ID KYC and police verification, and visits are strictly platonic with live check-in/check-out logs.",
      aHi: "हर साथी का सरकारी पहचान पत्र (KYC) और पुलिस वेरिफिकेशन अनिवार्य है, और हर विज़िट का समय व अपडेट लॉग किया जाता है।",
    },
  ],
  payments: {
    upiId: "8448706929-2@ibl",
    razorpayLinkIn: "",
    stripeLinkGlobal: "",
    noteEn: "Start with a free 10-min intro call or pay directly via UPI / Razorpay (India ₹) or Stripe / Card (Global $).",
    noteHi: "पहले मुफ़्त 10-मिनट इंट्रो कॉल चुनें या सीधे UPI / Razorpay (भारत ₹) अथवा Card / Stripe (ग्लोबल $) से भुगतान करें।",
  },
  templates: {
    inquiry: {
      emailSubject: "[{{brand}}] Thank you for reaching out, {{name}}!",
      emailBody:
        "Dear {{name}},\n\nThank you for contacting {{brand}} regarding {{category}} ({{plan}}).\n\nWhat happens next:\n1. Our coordinator will message/call you on {{phone}} to schedule your free 10-minute intro call.\n2. Every companion is Aadhaar KYC + Police Verified for strictly non-clinical human companionship.\n\nDirect WhatsApp: {{whatsapp}}\nWarm regards,\n{{brand}} Support Team ({{supportEmail}})",
      smsWhatsappBody:
        "Hi {{name}}, thank you for contacting {{brand}} for {{category}}! Our coordinator will reach out shortly. WhatsApp {{whatsapp}}.",
    },
    trial: {
      emailSubject: "[{{brand}}] Your Familiarization Trial Request is Confirmed, {{name}}",
      emailBody:
        "Dear {{name}},\n\nWe received your familiarization visit / trial request on {{brand}} ({{plan}}).\nWe will match you with a dedicated fixed companion and share their verified profile before your session.\n\nWarm regards,\n{{brand}} Care Team ({{supportEmail}})",
      smsWhatsappBody:
        "Hello {{name}}, your {{brand}} trial request ({{plan}}) is logged! We will share companion details shortly on WhatsApp {{whatsapp}}.",
    },
    newsletter: {
      emailSubject: "Welcome to {{brand}} — Elder Care & Companionship Guide",
      emailBody:
        "Namaste {{name}},\n\nWelcome to the {{brand}} community! Here is our Non-Clinical Companionship & Elder Care Guide.\nReply anytime or WhatsApp {{whatsapp}}.\n\nWarm regards,\n{{brand}} Team",
      smsWhatsappBody:
        "Welcome to {{brand}}, {{name}}! Thank you for subscribing to our elder-care & companionship updates. Reach us anytime at {{whatsapp}}.",
    },
  },
  disclaimerEn:
    "Important Notice: EkPal and KinlyPal provide strictly non-clinical human companionship, active listening, and everyday buddy support. We do NOT provide medical, psychological, or psychiatric diagnosis or treatment.",
  disclaimerHi:
    "महत्वपूर्ण सूचना: EkPal और KinlyPal पूरी तरह नॉन-क्लिनिकल मानव संगति, सक्रिय श्रवण और दैनिक सहायता सेवाएँ प्रदान करते हैं। हम किसी भी प्रकार का चिकित्सीय या मनोवैज्ञानिक उपचार नहीं करते हैं।",
};

function jsonResponse(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    },
  });
}

async function hashPin(pin, salt) {
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey("raw", enc.encode(pin), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits(
    { name: "PBKDF2", salt: enc.encode(salt), iterations: 100000, hash: "SHA-256" },
    key,
    256
  );
  return Array.from(new Uint8Array(bits))
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}

function randomHex(bytes = 16) {
  const buf = new Uint8Array(bytes);
  crypto.getRandomValues(buf);
  return Array.from(buf)
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}

async function ensureSeeded(db, env) {
  await db.prepare(
    `CREATE TABLE IF NOT EXISTS newsletter_subscribers (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      brand TEXT NOT NULL,
      name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE,
      phone TEXT NOT NULL,
      preferred_language TEXT NOT NULL,
      created_at INTEGER NOT NULL
    )`
  ).run();
  await db.prepare(
    `CREATE TABLE IF NOT EXISTS notification_logs (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      event_type TEXT NOT NULL,
      channel TEXT NOT NULL,
      recipient TEXT NOT NULL,
      subject TEXT NOT NULL,
      body TEXT NOT NULL,
      delivery_status TEXT NOT NULL,
      created_at INTEGER NOT NULL
    )`
  ).run();

  const now = Math.floor(Date.now() / 1000);
  const existingCfg = await db.prepare("SELECT id FROM site_config WHERE id = 1").first();
  if (!existingCfg) {
    await db
      .prepare("INSERT INTO site_config (id, data, updated_at) VALUES (1, ?, ?)")
      .bind(JSON.stringify(DEFAULT_CONFIG), now)
      .run();
  }
  const existingAuth = await db.prepare("SELECT id FROM admin_auth WHERE id = 1").first();
  if (!existingAuth) {
    const salt = randomHex(16);
    const defaultPin = env.ADMIN_PIN || "1234";
    const digest = await hashPin(defaultPin, salt);
    await db
      .prepare("INSERT INTO admin_auth (id, salt, pin_hash, updated_at) VALUES (1, ?, ?, ?)")
      .bind(salt, digest, now)
      .run();
  }
}

async function verifyAdmin(db, request) {
  const token = (request.headers.get("X-Admin-Token") || "").trim();
  if (!token) return false;
  const now = Math.floor(Date.now() / 1000);
  await db.prepare("DELETE FROM admin_sessions WHERE expires_at < ?").bind(now).run();
  const row = await db
    .prepare("SELECT token FROM admin_sessions WHERE token = ? AND expires_at >= ?")
    .bind(token, now)
    .first();
  return Boolean(row);
}

function fillTemplate(text, values) {
  let out = String(text || "");
  Object.entries(values || {}).forEach(([k, v]) => {
    out = out.replaceAll(`{{${k}}}`, String(v || ""));
  });
  return out;
}

async function dispatchEventNotifications(env, db, cfg, eventType, values, email, phone) {
  const templates = cfg.templates || DEFAULT_CONFIG.templates;
  const tpl = templates[eventType] || templates.inquiry;
  const subject = fillTemplate(tpl.emailSubject, values);
  const emailBody = fillTemplate(tpl.emailBody, values);
  const shortBody = fillTemplate(tpl.smsWhatsappBody, values);
  const now = Math.floor(Date.now() / 1000);

  if (email) {
    let emailStatus = "queued_add_RESEND_API_KEY";
    if (env.RESEND_API_KEY) {
      try {
        const res = await fetch("https://api.resend.com/emails", {
          method: "POST",
          headers: {
            Authorization: `Bearer ${env.RESEND_API_KEY}`,
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            from: env.EMAIL_FROM || `${values.brand} <${values.supportEmail}>`,
            to: [email],
            subject,
            text: emailBody,
          }),
        });
        emailStatus = res.ok ? "sent" : `error_${res.status}`;
      } catch (_) {
        emailStatus = "network_error";
      }
    }
    await db
      .prepare(
        "INSERT INTO notification_logs (event_type, channel, recipient, subject, body, delivery_status, created_at) VALUES (?, 'email', ?, ?, ?, ?, ?)"
      )
      .bind(eventType, email.slice(0, 120), subject.slice(0, 200), emailBody.slice(0, 2000), emailStatus, now)
      .run();
  }

  if (phone) {
    let waStatus = "queued_add_WHATSAPP_API_TOKEN";
    if (env.WHATSAPP_API_TOKEN && env.WHATSAPP_PHONE_ID) {
      try {
        const digits = phone.replace(/\D+/g, "");
        const res = await fetch(`https://graph.facebook.com/v20.0/${env.WHATSAPP_PHONE_ID}/messages`, {
          method: "POST",
          headers: {
            Authorization: `Bearer ${env.WHATSAPP_API_TOKEN}`,
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            messaging_product: "whatsapp",
            to: digits,
            type: "text",
            text: { body: shortBody },
          }),
        });
        waStatus = res.ok ? "sent" : `error_${res.status}`;
      } catch (_) {
        waStatus = "network_error";
      }
    }
    await db
      .prepare(
        "INSERT INTO notification_logs (event_type, channel, recipient, subject, body, delivery_status, created_at) VALUES (?, 'whatsapp', ?, ?, ?, ?, ?)"
      )
      .bind(eventType, phone.slice(0, 80), eventType, shortBody.slice(0, 800), waStatus, now)
      .run();

    let smsStatus = "queued_add_TWILIO_OR_MSG91_KEY";
    if (env.TWILIO_ACCOUNT_SID && env.TWILIO_AUTH_TOKEN && env.TWILIO_FROM) {
      try {
        const form = new URLSearchParams({ To: phone, From: env.TWILIO_FROM, Body: shortBody });
        const auth = btoa(`${env.TWILIO_ACCOUNT_SID}:${env.TWILIO_AUTH_TOKEN}`);
        const res = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${env.TWILIO_ACCOUNT_SID}/Messages.json`, {
          method: "POST",
          headers: { Authorization: `Basic ${auth}`, "Content-Type": "application/x-www-form-urlencoded" },
          body: form.toString(),
        });
        smsStatus = res.ok ? "sent" : `error_${res.status}`;
      } catch (_) {
        smsStatus = "network_error";
      }
    }
    await db
      .prepare(
        "INSERT INTO notification_logs (event_type, channel, recipient, subject, body, delivery_status, created_at) VALUES (?, 'sms', ?, ?, ?, ?, ?)"
      )
      .bind(eventType, phone.slice(0, 80), eventType, shortBody.slice(0, 800), smsStatus, now)
      .run();
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;

    if (!path.startsWith("/api/")) {
      return handlePublicSeo(request, env);
    }

    if (!env.DB) {
      return jsonResponse({ error: "Cloudflare D1 binding (DB) is not configured yet." }, 503);
    }

    await ensureSeeded(env.DB, env);

    if (path === "/api/health" && request.method === "GET") {
      return jsonResponse({ ok: true });
    }

    if (path === "/api/site" && request.method === "GET") {
      const row = await env.DB.prepare("SELECT data FROM site_config WHERE id = 1").first();
      return jsonResponse({ config: row ? JSON.parse(row.data) : DEFAULT_CONFIG });
    }

    if (path === "/api/bookings" && request.method === "POST") {
      const body = await request.json();
      const fullName = String(body.fullName || "").trim();
      const phone = String(body.phone || "").trim();
      const email = String(body.email || "").trim();
      const contact = String(body.contact || "").trim() || [phone, email].filter(Boolean).join(" | ");
      if (fullName.length < 2 || contact.length < 4) {
        return jsonResponse({ error: "Please enter your name and WhatsApp/email contact." }, 400);
      }
      const now = Math.floor(Date.now() / 1000);
      const brandDomain = String(body.brand || "kinlypal.com").slice(0, 40);
      const planId = String(body.planId || "intro-call").slice(0, 60);
      const ageGroup = String(body.ageGroup || "adult").slice(0, 40);
      const res = await env.DB.prepare(
        `INSERT INTO bookings (brand, full_name, contact, city_country, age_group, service_mode, plan_id, preferred_language, notes, status, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'new', ?)`
      )
        .bind(
          brandDomain,
          fullName.slice(0, 120),
          contact.slice(0, 120),
          String(body.cityCountry || "").slice(0, 120),
          ageGroup,
          String(body.serviceMode || "intro-call").slice(0, 60),
          planId,
          String(body.preferredLanguage || "English").slice(0, 60),
          String(body.notes || "").slice(0, 800),
          now
        )
        .run();

      const cfgRow = await env.DB.prepare("SELECT data FROM site_config WHERE id = 1").first();
      const cfg = cfgRow ? JSON.parse(cfgRow.data) : DEFAULT_CONFIG;
      const isIn = brandDomain.toLowerCase().includes("ekpal");
      const brandInfo = (cfg.brands || DEFAULT_CONFIG.brands)[isIn ? "in" : "global"];
      await dispatchEventNotifications(
        env,
        env.DB,
        cfg,
        planId.includes("trial") ? "trial" : "inquiry",
        {
          name: fullName,
          brand: brandInfo.name,
          category: ageGroup,
          plan: planId,
          phone: phone || contact,
          whatsapp: brandInfo.whatsapp,
          supportEmail: brandInfo.supportEmail || brandInfo.email,
        },
        email || (contact.includes("@") ? contact : ""),
        phone || (!contact.includes("@") ? contact : "")
      );
      return jsonResponse({ ok: true, bookingId: res.meta?.last_row_id || 1 }, 201);
    }

    if (path === "/api/newsletter" && request.method === "POST") {
      const body = await request.json();
      const name = String(body.name || "").trim() || "Friend";
      const email = String(body.email || "").trim().toLowerCase();
      const phone = String(body.phone || "").trim();
      if (!email.includes("@") || email.length < 5) {
        return jsonResponse({ error: "Please enter a valid email address." }, 400);
      }
      const brandDomain = String(body.brand || "kinlypal.com").slice(0, 40);
      const lang = String(body.preferredLanguage || "English").slice(0, 40);
      const now = Math.floor(Date.now() / 1000);
      await env.DB.prepare(
        `INSERT INTO newsletter_subscribers (brand, name, email, phone, preferred_language, created_at)
         VALUES (?, ?, ?, ?, ?, ?)
         ON CONFLICT(email) DO UPDATE SET name=excluded.name, phone=excluded.phone, preferred_language=excluded.preferred_language`
      )
        .bind(brandDomain, name.slice(0, 120), email.slice(0, 140), phone.slice(0, 80), lang, now)
        .run();

      const cfgRow = await env.DB.prepare("SELECT data FROM site_config WHERE id = 1").first();
      const cfg = cfgRow ? JSON.parse(cfgRow.data) : DEFAULT_CONFIG;
      const isIn = brandDomain.toLowerCase().includes("ekpal");
      const brandInfo = (cfg.brands || DEFAULT_CONFIG.brands)[isIn ? "in" : "global"];
      await dispatchEventNotifications(
        env,
        env.DB,
        cfg,
        "newsletter",
        {
          name,
          brand: brandInfo.name,
          category: "Newsletter Guide",
          plan: "Newsletter",
          phone,
          whatsapp: brandInfo.whatsapp,
          supportEmail: brandInfo.supportEmail || brandInfo.email,
        },
        email,
        phone
      );
      return jsonResponse({ ok: true }, 201);
    }

    if (path === "/api/admin/login" && request.method === "POST") {
      const body = await request.json();
      const pin = String(body.pin || "").trim();
      const row = await env.DB.prepare("SELECT salt, pin_hash FROM admin_auth WHERE id = 1").first();
      if (!row || (await hashPin(pin, row.salt)) !== row.pin_hash) {
        return jsonResponse({ error: "Incorrect Admin PIN" }, 401);
      }
      const token = randomHex(24);
      const expiresAt = Math.floor(Date.now() / 1000) + SESSION_TTL_SECONDS;
      await env.DB.prepare("INSERT INTO admin_sessions (token, expires_at) VALUES (?, ?)").bind(token, expiresAt).run();
      return jsonResponse({ token, expiresAt });
    }

    if (path === "/api/admin/logout" && request.method === "POST") {
      const token = (request.headers.get("X-Admin-Token") || "").trim();
      if (token) await env.DB.prepare("DELETE FROM admin_sessions WHERE token = ?").bind(token).run();
      return jsonResponse({ ok: true });
    }

    if (!(await verifyAdmin(env.DB, request))) {
      return jsonResponse({ error: "Admin login required" }, 401);
    }

    if (path === "/api/admin/site" && request.method === "PUT") {
      const body = await request.json();
      const cfg = body.config || body;
      const now = Math.floor(Date.now() / 1000);
      await env.DB.prepare("UPDATE site_config SET data = ?, updated_at = ? WHERE id = 1")
        .bind(JSON.stringify(cfg), now)
        .run();
      return jsonResponse({ config: cfg });
    }

    if (path === "/api/admin/bookings" && request.method === "GET") {
      const res = await env.DB.prepare("SELECT * FROM bookings ORDER BY created_at DESC, id DESC").all();
      return jsonResponse({ bookings: res.results || [] });
    }

    if (path === "/api/admin/subscribers" && request.method === "GET") {
      const [subs, logs] = await Promise.all([
        env.DB.prepare("SELECT * FROM newsletter_subscribers ORDER BY created_at DESC, id DESC").all(),
        env.DB.prepare("SELECT * FROM notification_logs ORDER BY created_at DESC, id DESC LIMIT 100").all(),
      ]);
      return jsonResponse({ subscribers: subs.results || [], logs: logs.results || [] });
    }

    if (path.startsWith("/api/admin/bookings/") && request.method === "PUT") {
      const id = Number(path.split("/").pop());
      const body = await request.json();
      const status = String(body.status || "").trim();
      if (!["new", "contacted", "scheduled", "completed", "archived"].includes(status)) {
        return jsonResponse({ error: "Invalid status" }, 400);
      }
      await env.DB.prepare("UPDATE bookings SET status = ? WHERE id = ?").bind(status, id).run();
      return jsonResponse({ ok: true });
    }

    if (path === "/api/admin/pin" && request.method === "POST") {
      const body = await request.json();
      const newPin = String(body.newPin || "").trim();
      if (newPin.length < 4) return jsonResponse({ error: "PIN must be at least 4 characters" }, 400);
      const salt = randomHex(16);
      const digest = await hashPin(newPin, salt);
      const now = Math.floor(Date.now() / 1000);
      await env.DB.prepare("UPDATE admin_auth SET salt = ?, pin_hash = ?, updated_at = ? WHERE id = 1")
        .bind(salt, digest, now)
        .run();
      return jsonResponse({ ok: true });
    }

    return jsonResponse({ error: "Endpoint not found" }, 404);
  },
};
