const BRAND_LOGOS = {
  in: `<svg class="brand-logo-svg" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
    <rect width="40" height="40" rx="11" fill="#0b192c"/>
    <circle cx="15" cy="17" r="4.2" fill="#ffffff"/>
    <circle cx="25" cy="17" r="4.2" fill="#c9973e"/>
    <path d="M10 29c2.8-5 17.2-5 20 0" stroke="#ffffff" stroke-width="2.8" stroke-linecap="round"/>
  </svg>`,
  global: `<svg class="brand-logo-svg" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
    <rect width="40" height="40" rx="11" fill="#eef2f7" stroke="#cfd8e6"/>
    <circle cx="15" cy="18" r="5" fill="#0b192c"/>
    <circle cx="25" cy="18" r="5" fill="#c9973e"/>
    <path d="M12 28.5c3.5-4.2 12.5-4.2 16 0" stroke="#0b192c" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="31" cy="10" r="2.6" fill="#137a63"/>
  </svg>`,
};

const UI_TEXT = {
  en: {
    topbarNotice: "Non-Clinical Companion Service · ID & Police Verified Buddies · Zero Medical Claims",
    ctaPrimary: "Book Free 10-Min Intro Call",
    ctaSecondary: "Watch 30s Explainers",
    slides: [
      { title: "Trusted Companionship for Every Outing", sub: "Same fixed, verified companion every time" },
      { title: "24/7 Global Virtual Listening", sub: "Judgment-free calls in English or Hindi" },
      { title: "Family Peace of Mind Worldwide", sub: "Live WhatsApp updates after every visit" },
    ],
    stats: [
      { val: "1-on-1", lbl: "Fixed Personal Companion" },
      { val: "6+", lbl: "Emotional & Physical Categories" },
      { val: "100%", lbl: "ID & Police Verified" },
      { val: "24/7", lbl: "Global Time-Zone Friendly" },
    ],
    audTitle: "Who We Help",
    audSubtitle: "Dedicated companionship tailored for seniors, busy adults, and families living abroad.",
    audiences: {
      seniors: {
        tab: "Senior Citizens",
        title: "Senior Citizens & Aging Parents",
        img: "/images/slide-1.webp",
        points: [
          "Park walks, temple darshan, newspaper reading, tea, and warm conversation",
          "Patient smartphone, WhatsApp, video-call, and UPI safety guidance",
          "Accompanying to hospital OPDs, diagnostic labs, or neighborhood errands",
          "Same fixed, police-verified companion so elders feel safe and respected",
        ],
      },
      adults: {
        tab: "Lonely & Relocating Adults",
        title: "Working Professionals & Newcomers",
        img: "/images/slide-2.webp",
        points: [
          "Judgment-free voice or video listening calls when you want to feel heard",
          "Wedding shopping buddy, city orientation, and platonic event plus-one",
          "Available in clear English or Hindi across global time zones",
          "100% private and non-clinical—like having a steady, trusted friend",
        ],
      },
      nri: {
        tab: "NRI & Outstation Families",
        title: "Families Caring from Abroad",
        img: "/images/slide-3.webp",
        points: [
          "Arrange reliable hospital, temple, or home visits for parents from abroad",
          "Receive a prompt WhatsApp check-in and summary after every session",
          "Combine virtual check-in calls with trustworthy local companion visits",
          "Transparent pricing with zero hidden fees or rotating gig workers",
        ],
      },
    },
    catTitle: "Every Emotional & Physical Companion Service Category",
    catSubtitle: "Select any category below to watch its 30-second animated explainer or book directly.",
    watchStoryBtn: "▶ Watch 30s Explainer",
    bookCatBtn: "Book This Service",
    expTitle: "30-Second Animated Character Explainers (Hindi & English Audio)",
    expSubtitle: "Turn on voice narration to hear characters explain how each service works in your selected language.",
    howTitle: "How It Works — 4 Simple Steps",
    howSubtitle: "Designed to be effortless for seniors, busy professionals, and global families.",
    flowSteps: [
      { title: "Free 10-Min Intro Call", desc: "Share your preferences, language, and service category so we match properly." },
      { title: "Fixed Buddy Matching", desc: "We assign one dedicated, police-verified companion—never a rotating stranger." },
      { title: "In-Person or Virtual Support", desc: "Emotional listening calls worldwide or hospital, temple, shopping & city visits." },
      { title: "Family Check-In Summary", desc: "Designated family members receive a reassuring WhatsApp update after visits." },
    ],
    cmpTitle: "Why Families Choose Us Over Typical Apps",
    cmpSubtitle: "A clear look at how our Fixed Personal Companion model compares.",
    cmpHeaders: ["Feature", "EkPal / KinlyPal", "Typical Gig / Listening Apps", "Medical Nursing Agencies"],
    cmpRows: [
      ["Same Fixed Buddy Every Time", "Yes — Dedicated Match", "No — Random Assignment", "Rarely — Shift Rotation"],
      ["ID & Police Verification", "Mandatory Before Visit", "Varies by Platform", "Agency Dependent"],
      ["Emotional + Physical Categories", "Listening, Hospital, Temple, Shopping, City", "Call-Only / Scripted", "Task & Medical Only"],
      ["Global Virtual + Local Visits", "Both Unified", "Usually Virtual Only", "In-Person Clinical Only"],
      ["Post-Visit Family Updates", "Included on WhatsApp", "Not Provided", "Minimal"],
    ],
    plansTitle: "Simple, Transparent Plans",
    plansSubtitle: "Start with a free 10-minute intro call or a single trial visit before choosing a monthly plan.",
    selectPlanBtn: "Select Plan",
    alsoAvail: "Also available:",
    buddiesTitle: "Meet Our Verified Core Companions",
    buddiesSubtitle: "Intentionally selective and personal—every companion is personally vetted and police-verified.",
    areasLbl: "Areas:",
    langsLbl: "Languages:",
    supportLbl: "Support:",
    safetyTitle: "Safety, Verification & Clear Boundaries",
    safetySubtitle: "Strict safeguards protect seniors, families, and companions at every step.",
    safetyCards: [
      { title: "Aadhaar & ID KYC", desc: "Every companion passes strict identity and address verification before onboarding." },
      { title: "Police Verification", desc: "Background clearance is mandatory before any in-person visit or outing." },
      { title: "Visit Check-In & SOS", desc: "Each visit logs start/end times with direct family WhatsApp confirmation." },
      { title: "Age & Minor Safeguards", desc: "Services for anyone under 18 require verified parent consent and virtual-only mode." },
    ],
    bookTitle: "Book Your Free 10-Minute Intro Call",
    bookSubtitle: "Tell us which category you need—for yourself or your family—and we will arrange a quick intro call first.",
    bookDirectLabel: "Direct Contact",
    lblName: "Your Name *",
    lblPhone: "WhatsApp / Phone Number *",
    lblEmail: "Email ID (for Confirmations & Guide) *",
    lblCity: "City / Country",
    lblGroup: "Service Category",
    lblMode: "Preferred Mode",
    lblLang: "Preferred Language",
    lblPlan: "Interested Plan",
    lblNotes: "Notes (Timing, Neighborhood, or Preferences)",
    lblOptIn: "Send me service guides, elder-care tips, and helpful updates by Email / WhatsApp",
    submitBtn: "Request Free Intro Call",
    modeOptions: [
      ["intro-call", "Free 10-Min Intro Call"],
      ["in-person", "In-Person Companion / Escort"],
      ["virtual-call", "Virtual Voice / Video Call (Global)"],
    ],
    langOptions: [
      ["English", "English"],
      ["Hindi", "Hindi"],
      ["English & Hindi", "English & Hindi"],
    ],
    introOption: "Free 10-Min Intro Call (Decide Later)",
    faqTitle: "Frequently Asked Questions",
    nlBadge: "Weekly Care & Wellness Guide",
    nlTitle: "Receive Companion Guides, Elder-Care Tips & Updates",
    nlSubtitle: "Leave your email and WhatsApp so we can send you our non-clinical starter guide, safety checklist, and service updates.",
    nlNamePh: "Your Name *",
    nlPhonePh: "WhatsApp Number (Optional)",
    nlEmailPh: "Your Email Address *",
    nlSubmitBtn: "Subscribe & Receive Free Guide",
    footerBrand: "© 2026 EkPal & KinlyPal — Non-Clinical Human Companion Platform",
  },
  hi: {
    topbarNotice: "नॉन-क्लिनिकल कंपैनियन सेवा · आधार व पुलिस वेरिफाइड साथी · कोई चिकित्सीय दावा नहीं",
    ctaPrimary: "मुफ़्त 10-मिनट इंट्रो कॉल बुक करें",
    ctaSecondary: "30-सेकंड वीडियो देखें",
    slides: [
      { title: "हर कदम और आउटिंग के लिए भरोसेमंद साथ", sub: "हर बार वही एक सत्यापित और स्थायी साथी" },
      { title: "24/7 विश्वव्यापी वर्चुअल संवाद", sub: "अंग्रेज़ी या शुद्ध हिंदी में आत्मीय बातचीत" },
      { title: "दुनिया भर के परिवारों को निश्चिंतता", sub: "हर विज़िट के बाद व्हाट्सएप पर अपडेट" },
    ],
    stats: [
      { val: "1-पर-1", lbl: "स्थायी व्यक्तिगत साथी" },
      { val: "6+", lbl: "भावनात्मक और फिजिकल श्रेणियाँ" },
      { val: "100%", lbl: "आधार व पुलिस सत्यापित" },
      { val: "24/7", lbl: "ग्लोबल टाइम ज़ोन सपोर्ट" },
    ],
    audTitle: "हम किसकी मदद करते हैं",
    audSubtitle: "वरिष्ठ नागरिकों, अकेले वयस्कों और प्रवासी परिवारों के लिए समर्पित साथ।",
    audiences: {
      seniors: {
        tab: "वरिष्ठ नागरिक",
        title: "वरिष्ठ नागरिक एवं बुजुर्ग माता-पिता",
        img: "/images/slide-1.webp",
        points: [
          "पार्क वॉक, मंदिर दर्शन, अख़बार पढ़ना, चाय और आत्मीय बातचीत",
          "स्मार्टफ़ोन, व्हाट्सएप, वीडियो कॉल और UPI के सुरक्षित उपयोग में मदद",
          "अस्पताल ओपीडी, लैब टेस्ट या स्थानीय कामों में सुरक्षित साथ",
          "हमेशा वही एक सत्यापित साथी, जिससे बुजुर्ग सुरक्षित महसूस करें",
        ],
      },
      adults: {
        tab: "अकेले व नए शहर के वयस्क",
        title: "वर्किंग प्रोफेशनल्स और नए शहर में आए लोग",
        img: "/images/slide-2.webp",
        points: [
          "जब आप बिना किसी जजमेंट के किसी से दिल की बात कहना चाहें, तब शांत बातचीत",
          "शादी की शॉपिंग, शहर समझने और सामाजिक कार्यक्रमों में शालीन साथ",
          "अंग्रेज़ी या शुद्ध हिंदी में दुनिया के किसी भी टाइम ज़ोन से कॉल",
          "100% गोपनीय और नॉन-क्लिनिकल—एक सच्चे दोस्त जैसा सहारा",
        ],
      },
      nri: {
        tab: "एनआरआई और प्रवासी परिवार",
        title: "विदेश से माता-पिता की देखभाल",
        img: "/images/slide-3.webp",
        points: [
          "विदेश से माता-पिता के लिए अस्पताल, मंदिर या होम विज़िट की भरोसेमंद बुकिंग",
          "हर विज़िट के बाद तुरंत व्हाट्सएप पर चेक-इन और संक्षिप्त विवरण",
          "वर्चुअल फैमिली कॉल्स के साथ स्थानीय विज़िट का सुरक्षित संयोजन",
          "बिना किसी छिपे शुल्क के स्पष्ट साप्ताहिक और मासिक पैकेज",
        ],
      },
    },
    catTitle: "हर भावनात्मक और फिजिकल कंपैनियन सेवा श्रेणी",
    catSubtitle: "किसी भी श्रेणी पर क्लिक करके 30-सेकंड का एनिमेटेड एक्सप्लेनर वीडियो देखें या सीधे बुक करें।",
    watchStoryBtn: "▶ 30s वीडियो देखें",
    bookCatBtn: "यह सेवा बुक करें",
    expTitle: "30-सेकंड एनिमेटेड कैरेक्टर वीडियो (हिंदी व अंग्रेज़ी ऑडियो)",
    expSubtitle: "आवाज़ चालू करें और देखें कि हमारे कैरेक्टर हर सेवा को कैसे समझाते हैं।",
    howTitle: "यह कैसे काम करता है — 4 सरल चरण",
    howSubtitle: "बुजुर्गों, व्यस्त प्रोफेशनल्स और परिवारों के लिए बेहद आसान प्रक्रिया।",
    flowSteps: [
      { title: "मुफ़्त 10-मिनट इंट्रो कॉल", desc: "अपनी भाषा, समय और सेवा श्रेणी साझा करें ताकि हम सही साथी चुन सकें।" },
      { title: "स्थायी साथी का चुनाव", desc: "हम आपके लिए एक पुलिस-वेरिफाइड साथी तय करते हैं—बार-बार नया व्यक्ति नहीं।" },
      { title: "फिजिकल या वर्चुअल सहयोग", desc: "दुनिया भर में शांत कॉल या अस्पताल, मंदिर, शॉपिंग व शहर में साथ।" },
      { title: "परिवार को व्हाट्सएप रिपोर्ट", desc: "हर विज़िट के बाद परिवार के सदस्य को सुरक्षित चेक-इन अपडेट भेजा जाता है।" },
    ],
    cmpTitle: "परिवार अन्य ऐप्स के बजाय हमें क्यों चुनते हैं",
    cmpSubtitle: "हमारे 'फिक्स्ड पर्सनल साथी' मॉडल और सामान्य सेवाओं में अंतर।",
    cmpHeaders: ["विशेषता", "EkPal / KinlyPal", "सामान्य गिग / कॉल ऐप्स", "मेडिकल नर्सिंग एजेंसियाँ"],
    cmpRows: [
      ["हर बार वही स्थायी साथी", "हाँ — 1 तय साथी", "नहीं — हर बार नया व्यक्ति", "मुश्किल — शिफ्ट बदलती है"],
      ["पहचान व पुलिस वेरिफिकेशन", "हर विज़िट से पहले अनिवार्य", "अनिश्चित", "एजेंसी पर निर्भर"],
      ["भावनात्मक + फिजिकल श्रेणियाँ", "लिसनिंग, अस्पताल, मंदिर, शॉपिंग, शहर", "केवल कॉल / औपचारिक", "सिर्फ़ मेडिकल कार्य"],
      ["ग्लोबल वर्चुअल + लोकल विज़िट", "दोनों एक साथ", "अधिकतर केवल ऑनलाइन", "केवल फिजिकल नर्सिंग"],
      ["परिवार को व्हाट्सएप अपडेट", "शामिल है", "उपलब्ध नहीं", "न्यूनतम"],
    ],
    plansTitle: "सरल और पारदर्शी प्लान्स",
    plansSubtitle: "मासिक प्लान लेने से पहले मुफ़्त 10-मिनट इंट्रो कॉल या एक ट्रायल विज़िट से शुरुआत करें।",
    selectPlanBtn: "प्लान चुनें",
    alsoAvail: "अन्य मुद्रा में:",
    buddiesTitle: "हमारे सत्यापित मुख्य साथी",
    buddiesSubtitle: "सीमित और चुनिंदा टीम—हर साथी की पहचान और पुलिस वेरिफिकेशन की जाती है।",
    areasLbl: "क्षेत्र:",
    langsLbl: "भाषाएँ:",
    supportLbl: "सहयोग:",
    safetyTitle: "सुरक्षा, सत्यापन और स्पष्ट सीमाएँ",
    safetySubtitle: "हर कदम पर बुजुर्गों, परिवारों और साथियों की सुरक्षा के लिए सख़्त नियम।",
    safetyCards: [
      { title: "आधार व पहचान KYC", desc: "ऑनबोर्डिंग से पहले हर साथी का सरकारी पहचान और पता सत्यापन होता है।" },
      { title: "पुलिस वेरिफिकेशन", desc: "किसी भी होम विज़िट या आउटिंग से पहले पुलिस क्लियरेंस अनिवार्य है।" },
      { title: "विज़िट लॉग और SOS", desc: "हर विज़िट के शुरू और समाप्त होने की पुष्टि परिवार को भेजी जाती है।" },
      { title: "आयु सुरक्षा नियम", desc: "18 वर्ष से कम उम्र के लिए माता-पिता की सहमति और केवल वर्चुअल विकल्प लागू है।" },
    ],
    bookTitle: "मुफ़्त 10-मिनट इंट्रो कॉल बुक करें",
    bookSubtitle: "बताएं कि आपको कौन-सी सेवा श्रेणी चाहिए—हम पहले व्यक्तिगत परिचय कॉल करेंगे।",
    bookDirectLabel: "सीधा संपर्क",
    lblName: "आपका नाम *",
    lblPhone: "व्हाट्सएप / फ़ोन नंबर *",
    lblEmail: "ईमेल आईडी (गाइड व पुष्टि के लिए) *",
    lblCity: "शहर / देश",
    lblGroup: "सेवा श्रेणी चुनें",
    lblMode: "पसंदीदा माध्यम",
    lblLang: "पसंदीदा भाषा",
    lblPlan: "पसंदीदा प्लान",
    lblNotes: "अतिरिक्त जानकारी (समय, क्षेत्र या आवश्यकता)",
    lblOptIn: "मुझे ईमेल / व्हाट्सएप पर सेवा गाइड व उपयोगी अपडेट भेजें",
    submitBtn: "इंट्रो कॉल का अनुरोध भेजें",
    modeOptions: [
      ["intro-call", "मुफ़्त 10-मिनट इंट्रो कॉल"],
      ["in-person", "फिजिकल साथी / विज़िट"],
      ["virtual-call", "वर्चुअल वॉइस / वीडियो कॉल (ग्लोबल)"],
    ],
    langOptions: [
      ["Hindi", "हिंदी"],
      ["English", "अंग्रेज़ी"],
      ["English & Hindi", "हिंदी और अंग्रेज़ी"],
    ],
    introOption: "मुफ़्त 10-मिनट इंट्रो कॉल (बाद में चुनें)",
    faqTitle: "अक्सर पूछे जाने वाले प्रश्न",
    nlBadge: "साप्ताहिक केयर व गाइड न्यूज़लेटर",
    nlTitle: "हमारे न्यूज़लेटर व सेवा गाइड से जुड़ें",
    nlSubtitle: "अपना ईमेल और व्हाट्सएप दर्ज करें—ताकि हम आपको वेलकम गाइड, सुरक्षा चेकलिस्ट और नए अपडेट भेज सकें।",
    nlNamePh: "आपका नाम *",
    nlPhonePh: "व्हाट्सएप नंबर (वैकल्पिक)",
    nlEmailPh: "आपका ईमेल पता *",
    nlSubmitBtn: "सब्सक्राइब करें और फ्री गाइड पाएँ",
    footerBrand: "© 2026 EkPal & KinlyPal — नॉन-क्लिनिकल मानव संगति प्लेटफॉर्म",
  },
};

let siteConfig = window.EKPAL_DEFAULT_CONFIG;
let activeRegion = window.location.hostname.includes("ekpal") ? "in" : "global";
let activeLang = "en";
let activeGroup = "seniors";
let activeSlide = 0;
let activePayMode = "intro";
let explainerInstance = null;
const PREVIEW_STORAGE_KEY = "ekpal_preview_site_config";

function buildWaUrl(phone, text) {
  const digits = String(phone || "+919217545701").replace(/\D+/g, "");
  return `https://wa.me/${digits}?text=${encodeURIComponent(text || "")}`;
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text == null ? "" : String(text);
  return div.innerHTML;
}

function setSlide(idx) {
  const slides = document.querySelectorAll("#heroSlider .slide-item");
  const dots = document.querySelectorAll("#sliderDots .dot-btn");
  if (!slides.length) return;
  activeSlide = (idx + slides.length) % slides.length;
  slides.forEach((s, i) => s.classList.toggle("active", i === activeSlide));
  dots.forEach((d, i) => d.classList.toggle("active", i === activeSlide));
}

function getCategories() {
  return (siteConfig.categories && siteConfig.categories.length ? siteConfig.categories : window.EKPAL_DEFAULT_CONFIG.categories);
}

function renderAll() {
  const ui = UI_TEXT[activeLang];
  const brands = siteConfig.brands || window.EKPAL_DEFAULT_CONFIG.brands;
  const brand = brands[activeRegion] || window.EKPAL_DEFAULT_CONFIG.brands[activeRegion];
  const navMap = (siteConfig.navLabels && siteConfig.navLabels[activeLang]) || window.EKPAL_DEFAULT_CONFIG.navLabels[activeLang];

  const primaryEmail = brand.email || (activeRegion === "in" ? "hello@ekpal.in" : "hello@kinlypal.com");
  const supportEmail = brand.supportEmail || (activeRegion === "in" ? "help@ekpal.in" : "help@kinlypal.com");
  const waHelloText =
    activeLang === "hi"
      ? `नमस्ते ${brand.name}, मुझे आपकी कंपैनियन सेवा के बारे में जानकारी चाहिए।`
      : `Hello ${brand.name}, I would like to know more about booking a companion service.`;
  const waUrl = buildWaUrl(brand.whatsapp, waHelloText);

  document.getElementById("topbarNotice").textContent = ui.topbarNotice;
  document.getElementById("topContact").innerHTML = `<a href="mailto:${escapeHtml(primaryEmail)}" style="color:inherit;text-decoration:none;">${escapeHtml(primaryEmail)}</a> · <a href="mailto:${escapeHtml(supportEmail)}" style="color:inherit;text-decoration:none;">${escapeHtml(supportEmail)}</a> · <a href="${escapeHtml(waUrl)}" target="_blank" rel="noopener noreferrer" style="color:#86efac;text-decoration:none;">${escapeHtml(brand.whatsapp)}</a>`;
  document.getElementById("brandLogoIcon").innerHTML = BRAND_LOGOS[activeRegion];
  document.getElementById("brandName").textContent = brand.name;

  const heroWaBtn = document.getElementById("heroWaBtn");
  if (heroWaBtn) {
    heroWaBtn.href = waUrl;
    heroWaBtn.textContent = activeLang === "hi" ? "💬 व्हाट्सएप पर बात करें" : "💬 Chat on WhatsApp";
  }
  const floatingWaBtn = document.getElementById("floatingWaBtn");
  if (floatingWaBtn) {
    floatingWaBtn.href = waUrl;
    floatingWaBtn.textContent = activeLang === "hi" ? "💬 व्हाट्सएप मदद" : "💬 WhatsApp Us";
  }
  const directWaBtn = document.getElementById("directWaBtn");
  if (directWaBtn) {
    directWaBtn.href = waUrl;
    directWaBtn.textContent = activeLang === "hi" ? "💬 अभी व्हाट्सएप करें" : "💬 Message on WhatsApp";
  }
  const bookingWaBtn = document.getElementById("bookingWaBtn");
  if (bookingWaBtn) {
    bookingWaBtn.href = waUrl;
    bookingWaBtn.textContent = activeLang === "hi" ? "💬 फॉर्म की बजाय व्हाट्सएप से बुक करें" : "💬 Book via WhatsApp Instead";
  }

  document.querySelectorAll("[data-nav]").forEach((el) => {
    const key = el.dataset.nav;
    if (navMap[key]) el.textContent = navMap[key];
  });
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (ui[key]) el.textContent = ui[key];
  });

  document.getElementById("heroBadge").textContent =
    activeLang === "hi" ? brand.heroBadgeHi || brand.heroBadge : brand.heroBadgeEn || brand.heroBadge;
  document.getElementById("heroTitle").textContent =
    activeLang === "hi" ? brand.heroTitleHi || brand.heroTitle : brand.heroTitleEn || brand.heroTitle;
  document.getElementById("heroSubtitle").textContent =
    activeLang === "hi" ? brand.heroSubHi || brand.heroSubtitle : brand.heroSubEn || brand.heroSubtitle;
  document.getElementById("ctaPrimary").textContent = ui.ctaPrimary;
  document.getElementById("ctaSecondary").textContent = ui.ctaSecondary;

  ui.slides.forEach((s, i) => {
    document.getElementById(`slide${i + 1}Title`).textContent = s.title;
    document.getElementById(`slide${i + 1}Sub`).textContent = s.sub;
  });

  document.getElementById("statsStrip").innerHTML = ui.stats
    .map(
      (s) => `
      <div class="stat-item">
        <div class="stat-val">${escapeHtml(s.val)}</div>
        <div class="stat-lbl">${escapeHtml(s.lbl)}</div>
      </div>`
    )
    .join("");

  document.getElementById("audTitle").textContent = ui.audTitle;
  document.getElementById("audSubtitle").textContent = ui.audSubtitle;
  document.getElementById("audienceTabs").innerHTML = ["seniors", "adults", "nri"]
    .map(
      (g) =>
        `<button class="tab-btn ${activeGroup === g ? "active" : ""}" data-group="${g}">${escapeHtml(ui.audiences[g].tab)}</button>`
    )
    .join("");
  document.querySelectorAll("[data-group]").forEach((btn) => {
    btn.onclick = () => {
      activeGroup = btn.dataset.group;
      renderAll();
    };
  });

  const aud = ui.audiences[activeGroup];
  document.getElementById("audienceCard").innerHTML = `
    <div>
      <h3 style="margin-top:0;">${escapeHtml(aud.title)}</h3>
      <ul class="feature-ul" style="margin-bottom:0;">
        ${aud.points.map((p) => `<li>${escapeHtml(p)}</li>`).join("")}
      </ul>
    </div>
    <div style="border-radius:16px; overflow:hidden; border:1px solid var(--border);">
      <img src="${aud.img}" alt="${escapeHtml(aud.title)}" style="width:100%; height:240px; object-fit:cover; display:block;" />
    </div>
  `;

  const cats = getCategories();
  const catThumbs = {
    phone: "/images/cat-listening-1.webp",
    hospital: "/images/cat-hospital-1.webp",
    temple: "/images/cat-temple-1.webp",
    shopping: "/images/cat-shopping-1.webp",
    city: "/images/cat-city-1.webp",
    park: "/images/cat-elder-tech.webp",
  };
  document.getElementById("catTitle").textContent = ui.catTitle;
  document.getElementById("catSubtitle").textContent = ui.catSubtitle;
  document.getElementById("categoriesGrid").innerHTML = cats
    .map(
      (c) => `
      <article class="card">
        <div class="cat-thumb-wrap">
          <img src="${escapeHtml(catThumbs[c.prop] || "/images/cat-listening-1.webp")}" alt="${escapeHtml(activeLang === "hi" ? c.titleHi : c.titleEn)}" loading="lazy" />
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
          <span style="font-size:1.45rem;">${escapeHtml(c.icon || "🤝")}</span>
          <span class="badge" style="margin:0;">${escapeHtml(activeLang === "hi" ? c.tagHi : c.tagEn)}</span>
        </div>
        <h3 style="margin:0 0 8px;">${escapeHtml(activeLang === "hi" ? c.titleHi : c.titleEn)}</h3>
        <p class="muted" style="margin:0 0 16px; font-size:0.93rem;">${escapeHtml(activeLang === "hi" ? c.descHi : c.descEn)}</p>
        <div class="cta-row">
          <button type="button" class="btn btn-primary" style="padding:9px 14px; font-size:0.84rem;" data-watch-cat="${escapeHtml(c.id)}">${escapeHtml(ui.watchStoryBtn)}</button>
          <a href="#book" class="btn btn-secondary" style="padding:9px 14px; font-size:0.84rem;" data-book-cat="${escapeHtml(c.id)}">${escapeHtml(ui.bookCatBtn)}</a>
        </div>
      </article>`
    )
    .join("");

  document.querySelectorAll("[data-watch-cat]").forEach((btn) => {
    btn.onclick = () => {
      if (explainerInstance) explainerInstance.selectById(btn.dataset.watchCat, true);
      document.getElementById("explainers").scrollIntoView({ behavior: "smooth" });
    };
  });
  document.querySelectorAll("[data-book-cat]").forEach((btn) => {
    btn.onclick = () => {
      document.getElementById("ageGroup").value = btn.dataset.bookCat;
    };
  });

  document.getElementById("expTitle").textContent = ui.expTitle;
  document.getElementById("expSubtitle").textContent = ui.expSubtitle;
  if (explainerInstance) explainerInstance.refresh();

  document.getElementById("howTitle").textContent = ui.howTitle;
  document.getElementById("howSubtitle").textContent = ui.howSubtitle;
  const flowIcons = ["📞", "🪪", "🚶", "💬"];
  document.getElementById("flowGrid").innerHTML = ui.flowSteps
    .map(
      (step, i) => `
      <article class="flow-card">
        <div>
          <span class="flow-step-num">${i + 1}</span>
          <span class="flow-icon">${flowIcons[i]}</span>
        </div>
        <h3 style="margin:6px 0 8px;">${escapeHtml(step.title)}</h3>
        <p class="muted" style="margin:0; font-size:0.94rem;">${escapeHtml(step.desc)}</p>
      </article>`
    )
    .join("");

  document.getElementById("cmpTitle").textContent = ui.cmpTitle;
  document.getElementById("cmpSubtitle").textContent = ui.cmpSubtitle;
  document.getElementById("compareTableWrap").innerHTML = `
    <table class="compare-table">
      <thead>
        <tr>
          ${ui.cmpHeaders.map((h, idx) => `<th class="${idx === 1 ? "highlight" : ""}">${escapeHtml(h)}</th>`).join("")}
        </tr>
      </thead>
      <tbody>
        ${ui.cmpRows
          .map(
            (row) => `
          <tr>
            ${row.map((cell, idx) => `<td class="${idx === 1 ? "highlight" : ""}">${escapeHtml(cell)}</td>`).join("")}
          </tr>`
          )
          .join("")}
      </tbody>
    </table>
  `;

  document.getElementById("plansTitle").textContent = ui.plansTitle;
  document.getElementById("plansSubtitle").textContent = ui.plansSubtitle;
  const plans = (siteConfig.plans || window.EKPAL_DEFAULT_CONFIG.plans).filter((p) => p.active !== false);
  document.getElementById("plansGrid").innerHTML = plans
    .map((p) => {
      const badge = activeLang === "hi" ? p.badgeHi || p.badge : p.badgeEn || p.badge;
      const title = activeLang === "hi" ? p.titleHi || p.title : p.titleEn || p.title;
      const subtitle = activeLang === "hi" ? p.subtitleHi || p.subtitle : p.subtitleEn || p.subtitle;
      const features = activeLang === "hi" ? p.featuresHi || p.features : p.featuresEn || p.features;
      const price = activeRegion === "global" ? p.priceUsd : p.priceInr;
      const altPrice = activeRegion === "global" ? p.priceInr : p.priceUsd;
      return `
        <article class="card">
          <span class="badge" style="margin-bottom:8px;">${escapeHtml(badge)}</span>
          <h3 style="margin:4px 0;">${escapeHtml(title)}</h3>
          <p class="muted" style="margin:0; font-size:0.93rem;">${escapeHtml(subtitle)}</p>
          <div class="price-tag">${escapeHtml(price)}</div>
          <div class="muted" style="font-size:0.84rem;">${escapeHtml(ui.alsoAvail)} ${escapeHtml(altPrice)}</div>
          <ul class="feature-ul">
            ${(features || []).map((f) => `<li>${escapeHtml(f)}</li>`).join("")}
          </ul>
          <div class="cta-row">
            <a class="btn btn-primary" href="#book" data-pick-plan="${escapeHtml(p.id)}" style="padding:10px 15px; font-size:0.86rem;">${escapeHtml(ui.selectPlanBtn)}</a>
            <a class="btn btn-wa" href="${escapeHtml(buildWaUrl(brand.whatsapp, activeLang === "hi" ? `नमस्ते ${brand.name}, मुझे "${title}" (${price}) प्लान बुक करना है।` : `Hello ${brand.name}, I would like to book the "${title}" (${price}) plan.`))}" target="_blank" rel="noopener noreferrer" style="padding:10px 14px; font-size:0.86rem;">💬 WhatsApp</a>
          </div>
        </article>`;
    })
    .join("");

  document.getElementById("planId").innerHTML =
    `<option value="intro-call">${escapeHtml(ui.introOption)}</option>` +
    plans
      .map((p) => {
        const title = activeLang === "hi" ? p.titleHi || p.title : p.titleEn || p.title;
        return `<option value="${escapeHtml(p.id)}">${escapeHtml(title)}</option>`;
      })
      .join("");

  document.querySelectorAll("[data-pick-plan]").forEach((a) => {
    a.onclick = () => {
      document.getElementById("planId").value = a.dataset.pickPlan;
      activePayMode = "paynow";
      renderPaymentBox(brand, plans);
    };
  });
  renderPaymentBox(brand, plans);

  document.getElementById("buddiesTitle").textContent = ui.buddiesTitle;
  document.getElementById("buddiesSubtitle").textContent = ui.buddiesSubtitle;
  const buddies = (siteConfig.buddies || window.EKPAL_DEFAULT_CONFIG.buddies).filter((b) => b.active !== false);
  document.getElementById("buddiesGrid").innerHTML = buddies
    .map((b) => {
      const role = activeLang === "hi" ? b.roleHi || b.role : b.roleEn || b.role;
      const bio = activeLang === "hi" ? b.bioHi || b.bio : b.bioEn || b.bio;
      const city = activeLang === "hi" ? b.cityHi || b.city : b.cityEn || b.city;
      const langs = activeLang === "hi" ? b.languagesHi || b.languages : b.languagesEn || b.languages;
      const spec = activeLang === "hi" ? b.specialtiesHi || b.specialties : b.specialtiesEn || b.specialties;
      const ver = activeLang === "hi" ? b.verificationHi || b.verification : b.verificationEn || b.verification;
      return `
        <article class="card">
          <div class="buddy-header">
            <div class="buddy-avatar">${escapeHtml(b.initials || b.name.slice(0, 2).toUpperCase())}</div>
            <div>
              <h3 style="margin:0;">${escapeHtml(b.name)}</h3>
              <div class="muted" style="font-size:0.88rem; font-weight:600;">${escapeHtml(role)}</div>
            </div>
          </div>
          <span class="buddy-badge">${escapeHtml(ver)}</span>
          <p style="margin:4px 0 12px;">${escapeHtml(bio)}</p>
          <p class="muted" style="font-size:0.88rem; margin:0;">
            <strong>${escapeHtml(ui.areasLbl)}</strong> ${escapeHtml(city)}<br/>
            <strong>${escapeHtml(ui.langsLbl)}</strong> ${escapeHtml(langs)}<br/>
            <strong>${escapeHtml(ui.supportLbl)}</strong> ${escapeHtml(spec)}
          </p>
        </article>`;
    })
    .join("");

  document.getElementById("safetyTitle").textContent = ui.safetyTitle;
  document.getElementById("safetySubtitle").textContent = ui.safetySubtitle;
  const safetyIcons = ["🪪", "🛡️", "📍", "👪"];
  document.getElementById("safetyGrid").innerHTML = ui.safetyCards
    .map(
      (c, i) => `
      <article class="card">
        <div style="font-size:1.5rem; margin-bottom:8px;">${safetyIcons[i]}</div>
        <h3 style="margin:0 0 6px; font-size:1.05rem;">${escapeHtml(c.title)}</h3>
        <p class="muted" style="margin:0; font-size:0.9rem;">${escapeHtml(c.desc)}</p>
      </article>`
    )
    .join("");

  const disc =
    activeLang === "hi"
      ? siteConfig.disclaimerHi || window.EKPAL_DEFAULT_CONFIG.disclaimerHi
      : siteConfig.disclaimerEn || siteConfig.disclaimer || window.EKPAL_DEFAULT_CONFIG.disclaimerEn;
  document.getElementById("disclaimerBox").textContent = disc;

  document.getElementById("bookTitle").textContent = ui.bookTitle;
  document.getElementById("bookSubtitle").textContent = ui.bookSubtitle;
  document.getElementById("bookDirectLabel").textContent = ui.bookDirectLabel;
  document.getElementById("bookContactInfo").innerHTML =
    `WhatsApp: <strong>${escapeHtml(brand.whatsapp)}</strong><br/>` +
    `${activeLang === "hi" ? "सामान्य पूछताछ" : "General Inquiry"}: <a href="mailto:${escapeHtml(primaryEmail)}"><strong>${escapeHtml(primaryEmail)}</strong></a><br/>` +
    `${activeLang === "hi" ? "सहायता डेस्क" : "Support Helpdesk"}: <a href="mailto:${escapeHtml(supportEmail)}"><strong>${escapeHtml(supportEmail)}</strong></a>`;
  document.getElementById("submitBtn").textContent = ui.submitBtn;

  document.getElementById("ageGroup").innerHTML = cats
    .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(activeLang === "hi" ? c.titleHi : c.titleEn)}</option>`)
    .join("");
  document.getElementById("serviceMode").innerHTML = ui.modeOptions.map(([v, l]) => `<option value="${v}">${escapeHtml(l)}</option>`).join("");
  document.getElementById("preferredLanguage").innerHTML = ui.langOptions.map(([v, l]) => `<option value="${v}">${escapeHtml(l)}</option>`).join("");

  document.getElementById("faqTitle").textContent = ui.faqTitle;
  const nlBadge = document.getElementById("nlBadge");
  if (nlBadge) {
    nlBadge.textContent = ui.nlBadge;
    document.getElementById("nlTitle").textContent = ui.nlTitle;
    document.getElementById("nlSubtitle").textContent = ui.nlSubtitle;
    document.getElementById("nlName").placeholder = ui.nlNamePh;
    document.getElementById("nlPhone").placeholder = ui.nlPhonePh;
    document.getElementById("nlEmail").placeholder = ui.nlEmailPh;
    document.getElementById("nlSubmitBtn").textContent = ui.nlSubmitBtn;
  }
  const faqs = siteConfig.faqs || window.EKPAL_DEFAULT_CONFIG.faqs;
  document.getElementById("faqList").innerHTML = faqs
    .map((f) => {
      const q = activeLang === "hi" ? f.qHi || f.q : f.qEn || f.q;
      const a = activeLang === "hi" ? f.aHi || f.a : f.aEn || f.a;
      return `<details class="card"><summary>${escapeHtml(q)}</summary><p>${escapeHtml(a)}</p></details>`;
    })
    .join("");

  document.getElementById("footerBrand").textContent = ui.footerBrand;
  document.querySelectorAll("[data-lang]").forEach((b) => b.classList.toggle("active", b.dataset.lang === activeLang));
  document.querySelectorAll("[data-region]").forEach((b) => b.classList.toggle("active", b.dataset.region === activeRegion));
}

function renderPaymentBox(brand, plans) {
  const box = document.getElementById("paymentBox");
  if (!box) return;
  const payCfg = siteConfig.payments || window.EKPAL_DEFAULT_CONFIG.payments;
  const selectedId = document.getElementById("planId")?.value || "intro-call";
  const selectedPlan = (plans || []).find((p) => p.id === selectedId);
  const priceLabel = selectedPlan
    ? activeRegion === "global"
      ? selectedPlan.priceUsd
      : selectedPlan.priceInr
    : activeLang === "hi"
      ? "मुफ़्त इंट्रो कॉल (₹0)"
      : "Free Intro Call ($0 / ₹0)";

  const activeUpi = payCfg.upiId || "8448706929-2@ibl";
  const inrMatch = selectedPlan?.priceInr?.replace(/,/g, "").match(/\d+/);
  const upiAm = inrMatch ? `&am=${inrMatch[0]}` : "";
  const upiUri = `upi://pay?pa=${encodeURIComponent(activeUpi)}&pn=${encodeURIComponent(brand.name)}&tn=${encodeURIComponent(selectedPlan ? selectedPlan.id : "booking")}${upiAm}&cu=INR`;
  const rzpUrl = (payCfg.razorpayLinkIn || "").trim();
  const stripeUrl = (payCfg.stripeLinkGlobal || "").trim();
  const payNote = activeLang === "hi" ? payCfg.noteHi : payCfg.noteEn;

  box.innerHTML = `
    <div style="font-weight:700; font-size:0.9rem; margin-bottom:8px;">
      ${activeLang === "hi" ? "पेमेंट व बुकिंग विकल्प:" : "Booking & Payment Preference:"}
    </div>
    <div class="pay-tabs">
      <button type="button" class="pay-tab ${activePayMode === "intro" ? "active" : ""}" data-pay-tab="intro">
        ${activeLang === "hi" ? "पहले मुफ़्त इंट्रो कॉल (₹0)" : "Free 10-Min Intro Call First"}
      </button>
      <button type="button" class="pay-tab ${activePayMode === "paynow" ? "active" : ""}" data-pay-tab="paynow">
        ${activeLang === "hi" ? "अभी प्लान पेमेंट करें (UPI / Card)" : "Pay Plan Now (UPI / Card)"}
      </button>
    </div>
    <p class="muted" style="margin:0; font-size:0.84rem;">${escapeHtml(payNote)} <strong>(${escapeHtml(priceLabel)})</strong></p>
    ${
      activePayMode === "paynow"
        ? `<div class="cta-row" style="margin-top:10px;">
            ${
              activeRegion === "in"
                ? `<a class="btn btn-primary" href="${escapeHtml(rzpUrl || upiUri)}" ${rzpUrl ? 'target="_blank" rel="noopener noreferrer"' : ""} style="padding:8px 14px; font-size:0.84rem;">
                    ${rzpUrl ? "💳 Pay with Razorpay / UPI" : `🇮🇳 Pay via UPI (${escapeHtml(activeUpi)})`}
                  </a>`
                : `<a class="btn btn-primary" href="${escapeHtml(stripeUrl || rzpUrl || buildWaUrl(brand.whatsapp, `Hi ${brand.name}, please share the payment link for ${priceLabel}.`))}" target="_blank" rel="noopener noreferrer" style="padding:8px 14px; font-size:0.84rem;">
                    ${stripeUrl ? "💳 Pay via Stripe / Card" : rzpUrl ? "💳 Pay International Card" : "💳 Request Stripe Payment Link on WhatsApp"}
                  </a>`
            }
            <button type="button" class="btn btn-secondary" id="copyUpiBtn" style="padding:8px 12px; font-size:0.82rem;">
              ${activeLang === "hi" ? `UPI कॉपी: ${escapeHtml(activeUpi)}` : `Copy UPI: ${escapeHtml(activeUpi)}`}
            </button>
          </div>`
        : ""
    }
  `;

  box.querySelectorAll("[data-pay-tab]").forEach((btn) => {
    btn.onclick = () => {
      activePayMode = btn.dataset.payTab;
      renderPaymentBox(brand, plans);
    };
  });
  const copyBtn = document.getElementById("copyUpiBtn");
  if (copyBtn) {
    copyBtn.onclick = () => {
      navigator.clipboard?.writeText(activeUpi);
      copyBtn.textContent = activeLang === "hi" ? "✓ UPI कॉपी हो गया" : "✓ UPI Copied";
    };
  }
}

async function init() {
  let loadedFromApi = false;
  try {
    const res = await fetch("/api/site");
    const ct = res.headers.get("content-type") || "";
    if (res.ok && ct.includes("application/json")) {
      const data = await res.json();
      if (data && data.config) {
        siteConfig = { ...window.EKPAL_DEFAULT_CONFIG, ...data.config };
        loadedFromApi = true;
      }
    }
  } catch (_) {}

  if (!loadedFromApi) {
    try {
      const cached = localStorage.getItem(PREVIEW_STORAGE_KEY);
      if (cached) siteConfig = { ...window.EKPAL_DEFAULT_CONFIG, ...JSON.parse(cached) };
    } catch (_) {}
  }

  document.getElementById("planId")?.addEventListener("change", () => {
    const brands = siteConfig.brands || window.EKPAL_DEFAULT_CONFIG.brands;
    const brand = brands[activeRegion] || window.EKPAL_DEFAULT_CONFIG.brands[activeRegion];
    const plans = (siteConfig.plans || window.EKPAL_DEFAULT_CONFIG.plans).filter((p) => p.active !== false);
    renderPaymentBox(brand, plans);
  });

  explainerInstance = window.createExplainerPlayer(
    document.getElementById("explainerPlayer"),
    getCategories,
    () => activeLang
  );
  renderAll();

  document.querySelectorAll("#sliderDots .dot-btn").forEach((d) => {
    d.onclick = () => setSlide(Number(d.dataset.slide));
  });
  document.getElementById("prevSlide").onclick = () => setSlide(activeSlide - 1);
  document.getElementById("nextSlide").onclick = () => setSlide(activeSlide + 1);
  setInterval(() => setSlide(activeSlide + 1), 4500);

  if ("IntersectionObserver" in window) {
    const obs = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) e.target.classList.add("visible");
        });
      },
      { threshold: 0.08 }
    );
    document.querySelectorAll(".reveal").forEach((el) => obs.observe(el));
  } else {
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("visible"));
  }
}

document.querySelectorAll("[data-lang]").forEach((btn) => {
  btn.addEventListener("click", () => {
    activeLang = btn.dataset.lang;
    renderAll();
  });
});

document.querySelectorAll("[data-region]").forEach((btn) => {
  btn.addEventListener("click", () => {
    activeRegion = btn.dataset.region;
    renderAll();
  });
});

document.getElementById("bookingForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const statusEl = document.getElementById("bookingStatus");
  statusEl.className = "status-msg";
  statusEl.textContent = "";

  const form = e.target;
  const brand = (siteConfig.brands && siteConfig.brands[activeRegion]) || window.EKPAL_DEFAULT_CONFIG.brands[activeRegion];
  const phoneVal = (form.phone?.value || "").trim();
  const emailVal = (form.email?.value || "").trim();
  const payload = {
    brand: brand.domain,
    fullName: form.fullName.value,
    phone: phoneVal,
    email: emailVal,
    contact: `${phoneVal} | ${emailVal}`,
    cityCountry: form.cityCountry.value,
    ageGroup: form.ageGroup.value,
    serviceMode: form.serviceMode.value,
    planId: form.planId.value,
    preferredLanguage: form.preferredLanguage.value,
    notes: form.notes.value,
    optInNewsletter: Boolean(document.getElementById("optInNewsletter")?.checked),
  };

  try {
    const res = await fetch("/api/bookings", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const ct = res.headers.get("content-type") || "";
    if (!ct.includes("application/json")) throw new Error("STATIC_FALLBACK");
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Could not submit booking");
    if (payload.optInNewsletter && emailVal) {
      fetch("/api/newsletter", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          brand: brand.domain,
          name: payload.fullName,
          email: emailVal,
          phone: phoneVal,
          preferredLanguage: payload.preferredLanguage,
        }),
      }).catch(() => {});
    }
    statusEl.className = "status-msg ok";
    statusEl.textContent =
      activeLang === "hi"
        ? `अनुरोध #${data.bookingId} दर्ज हो गया है! कन्फर्मेशन ईमेल / WhatsApp कतार में जुड़ गया है।`
        : `Request #${data.bookingId} saved! Automated welcome email & coordinator alert queued.`;
    form.reset();
  } catch (err) {
    if (err.message === "STATIC_FALLBACK" || err.name === "TypeError") {
      const targetEmail = brand.email || (activeRegion === "in" ? "hello@ekpal.in" : "hello@kinlypal.com");
      const msgText =
        `Hello ${brand.name}!\nName: ${payload.fullName}\nPhone: ${phoneVal}\nEmail: ${emailVal}\nCity/Country: ${payload.cityCountry}\nCategory: ${payload.ageGroup}\nMode: ${payload.serviceMode}\nPlan: ${payload.planId}\nLanguage: ${payload.preferredLanguage}\nNotes: ${payload.notes}`;
      const mailSubject = encodeURIComponent(`[${brand.name}] Booking Request from ${payload.fullName}`);
      const mailBody = encodeURIComponent(msgText);
      const waSubmitUrl = buildWaUrl(brand.whatsapp, msgText);
      statusEl.className = "status-msg ok";
      statusEl.innerHTML =
        activeLang === "hi"
          ? `धन्यवाद! अभी तुरंत <a href="${escapeHtml(waSubmitUrl)}" target="_blank" rel="noopener noreferrer" style="color:#15803d;font-weight:700;text-decoration:underline;">WhatsApp पर भेजें</a> या <a href="mailto:${escapeHtml(targetEmail)}?subject=${mailSubject}&body=${mailBody}" style="color:inherit;text-decoration:underline;">ईमेल (${escapeHtml(targetEmail)})</a> से भेजें।`
          : `Thank you! Send instantly via <a href="${escapeHtml(waSubmitUrl)}" target="_blank" rel="noopener noreferrer" style="color:#15803d;font-weight:700;text-decoration:underline;">WhatsApp</a> or <a href="mailto:${escapeHtml(targetEmail)}?subject=${mailSubject}&body=${mailBody}" style="color:inherit;text-decoration:underline;">Email (${escapeHtml(targetEmail)})</a>.`;
      return;
    }
    statusEl.className = "status-msg err";
    statusEl.textContent = err.message;
  }
});

document.getElementById("newsletterForm")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const statusEl = document.getElementById("nlStatus");
  statusEl.className = "status-msg";
  statusEl.textContent = "";

  const form = e.target;
  const brands = siteConfig.brands || window.EKPAL_DEFAULT_CONFIG.brands;
  const brand = brands[activeRegion] || window.EKPAL_DEFAULT_CONFIG.brands[activeRegion];
  const payload = {
    brand: brand.domain,
    name: form.nlName.value.trim(),
    phone: form.nlPhone.value.trim(),
    email: form.nlEmail.value.trim(),
    preferredLanguage: activeLang === "hi" ? "Hindi" : "English",
  };

  try {
    const res = await fetch("/api/newsletter", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const ct = res.headers.get("content-type") || "";
    if (!ct.includes("application/json")) throw new Error("STATIC_FALLBACK");
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Subscription failed");
    statusEl.className = "status-msg ok";
    statusEl.textContent =
      activeLang === "hi"
        ? "धन्यवाद! आप न्यूज़लेटर में जुड़ गए हैं—वेलकम गाइड शीघ्र भेजा जाएगा।"
        : "Subscribed! Your welcome guide & updates have been queued.";
    form.reset();
  } catch (err) {
    if (err.message === "STATIC_FALLBACK" || err.name === "TypeError") {
      const targetEmail = brand.email || "hello@kinlypal.com";
      const msg = `Subscribe me to ${brand.name} Guides:\nName: ${payload.name}\nEmail: ${payload.email}\nWhatsApp: ${payload.phone}`;
      statusEl.className = "status-msg ok";
      statusEl.innerHTML =
        activeLang === "hi"
          ? `धन्यवाद! तुरंत <a href="${escapeHtml(buildWaUrl(brand.whatsapp, msg))}" target="_blank" rel="noopener noreferrer" style="color:#86efac;font-weight:700;">WhatsApp</a> या <a href="mailto:${escapeHtml(targetEmail)}?subject=Newsletter%20Signup&body=${encodeURIComponent(msg)}" style="color:#f4d38c;">ईमेल</a> से जुड़ें।`
          : `Thank you! Confirm via <a href="${escapeHtml(buildWaUrl(brand.whatsapp, msg))}" target="_blank" rel="noopener noreferrer" style="color:#86efac;font-weight:700;">WhatsApp</a> or <a href="mailto:${escapeHtml(targetEmail)}?subject=Newsletter%20Signup&body=${encodeURIComponent(msg)}" style="color:#f4d38c;">Email</a>.`;
      return;
    }
    statusEl.className = "status-msg err";
    statusEl.textContent = err.message;
  }
});

init();
