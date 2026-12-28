#!/usr/bin/env python3
"""One-shot generator for seo-content.json. Not used at runtime."""

import json
from pathlib import Path

PLEDGE = "100% Strictly Non-Intimate · Non-Physical · Platonic Companionship"
NCR = "Delhi, Noida, Greater Noida, Gurugram, Faridabad, and Ghaziabad"
ABROAD = "the US, UK, Canada, Europe, Australia, UAE, and Singapore"

PAGES = [
    {
        "path": "/full-day-buddy",
        "id": "full-day-buddy",
        "labelEn": "Full-Day Buddy",
        "labelHi": "फुल-डे साथी",
        "ekpal": {
            "en": {
                "title": "Full-Day Buddy in Delhi NCR | EkPal Platonic Companion",
                "description": "Book a police-verified Full-Day Buddy in Delhi NCR for 8–10 hours of strictly non-intimate, non-physical, platonic companionship in safe public venues.",
                "h1": "Full-Day Buddy in Delhi NCR",
                "kicker": "8–10 HOURS · DELHI NCR IN PERSON",
                "intro": "EkPal Full-Day Buddy gives you one police-verified companion for a calm 8–10 hour day across Delhi NCR. Sit, talk, walk, shop, or run daytime errands together in safe public venues. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                "who": [
                    "Adults in Delhi NCR who want a full daytime companion without dating or intimacy.",
                    "Seniors who prefer one familiar, police-verified buddy for a long public outing.",
                    "Families in India arranging a supervised, platonic day for a parent or relative in NCR.",
                ],
                "where": [
                    f"In-person Full-Day Buddy visits are available only in {NCR}.",
                    "Meetings stay in safe public venues such as cafes, malls, parks, markets, and daytime city routes.",
                    "Virtual companionship is available across India when an in-person NCR day is not needed.",
                ],
                "how": [
                    "Share your date, NCR locality, language preference, and the kind of daytime company you want.",
                    "EkPal matches one fixed, police-verified companion and confirms the public meeting plan.",
                    "Your buddy stays with you for the booked 8–10 hour window, then closes with a family WhatsApp update if requested.",
                ],
                "faqs": [
                    ["Is Full-Day Buddy a dating or intimate service?", "No. EkPal Full-Day Buddy is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship with police-verified companions in safe public venues."],
                    ["Which cities does EkPal cover for a full-day booking?", f"In-person Full-Day Buddy service is limited to {NCR}. Virtual companionship is available across India."],
                    ["Can I request the same companion again?", "Yes. EkPal uses a fixed personal companion model so you can continue with the same verified buddy whenever schedules allow."],
                    ["How do I book a Full-Day Buddy?", "Use the booking form on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in for coordination."],
                ],
            },
            "hi": {
                "title": "दिल्ली एनसीआर में फुल-डे साथी | EkPal प्लेटोनिक कंपेनियन",
                "description": "दिल्ली एनसीआर में 8–10 घंटे के लिए पुलिस-वेरिफाइड फुल-डे साथी बुक करें। सेवा 100% नॉन-इंटिमेट, नॉन-फिजिकल और प्लेटोनिक है।",
                "h1": "दिल्ली एनसीआर में फुल-डे साथी",
                "kicker": "8–10 घंटे · दिल्ली एनसीआर में व्यक्तिगत साथ",
                "intro": "EkPal फुल-डे साथी दिल्ली एनसीआर में 8–10 घंटे के लिए एक पुलिस-वेरिफाइड साथी देता है। सुरक्षित सार्वजनिक स्थानों पर साथ बैठें, बात करें, सैर करें या दिन के काम निपटाएँ। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                "who": [
                    "दिल्ली एनसीआर के वे वयस्क जिन्हें डेटिंग या अंतरंगता के बिना पूरे दिन का साथ चाहिए।",
                    "वे बुजुर्ग जो लंबे सार्वजनिक आउटिंग के लिए एक परिचित, पुलिस-वेरिफाइड साथी चाहते हैं।",
                    "भारत में रहने वाले परिवार जो एनसीआर में माता-पिता या रिश्तेदार के लिए शालीन दिनचर्या साथ चाहते हैं।",
                ],
                "where": [
                    "व्यक्तिगत फुल-डे सेवा केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में उपलब्ध है।",
                    "मुलाकातें कैफ़े, मॉल, पार्क, बाज़ार और दिन के सुरक्षित सार्वजनिक मार्गों तक सीमित रहती हैं।",
                    "यदि व्यक्तिगत एनसीआर दिन की ज़रूरत न हो, तो पूरे भारत में वर्चुअल संगति उपलब्ध है।",
                ],
                "how": [
                    "तारीख, एनसीआर इलाका, भाषा और दिनभर के साथ का प्रकार बताएँ।",
                    "EkPal एक स्थायी पुलिस-वेरिफाइड साथी तय करता है और सार्वजनिक मिलन योजना की पुष्टि करता है।",
                    "साथी बुक किए गए 8–10 घंटे साथ रहता है और अनुरोध पर परिवार को व्हाट्सऐप अपडेट देता है।",
                ],
                "faqs": [
                    ["क्या फुल-डे साथी डेटिंग या अंतरंग सेवा है?", "नहीं। EkPal फुल-डे साथी 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है। साथी पुलिस-वेरिफाइड होते हैं और मुलाकात सुरक्षित सार्वजनिक स्थानों पर होती है।"],
                    ["फुल-डे बुकिंग किन शहरों में उपलब्ध है?", "व्यक्तिगत सेवा केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है। वर्चुअल संगति पूरे भारत में उपलब्ध है।"],
                    ["क्या वही साथी दोबारा मिल सकता है?", "हाँ। EkPal फिक्स्ड पर्सनल साथी मॉडल अपनाता है ताकि समय उपलब्ध होने पर वही सत्यापित साथी जारी रह सके।"],
                    ["फुल-डे साथी कैसे बुक करें?", "ekpal.in पर बुकिंग फॉर्म भरें या +91 92175 45701 पर व्हाट्सऐप करें। समन्वय के लिए hello@ekpal.in लिखें।"],
                ],
            },
        },
        "kinlypal": {
            "en": {
                "title": "Full-Day Buddy for People Abroad | KinlyPal Delhi NCR Companion",
                "description": "KinlyPal Full-Day Buddy is for people abroad: virtual companionship worldwide, plus police-verified Delhi NCR day bookings for visitors and loved ones. Not for India residents.",
                "h1": "Full-Day Buddy for People Abroad",
                "kicker": "ABROAD VIRTUAL + DELHI NCR VISITOR DAYS",
                "intro": "KinlyPal Full-Day Buddy is built for people living outside India. Use virtual companionship from abroad, or book a police-verified 8–10 hour Delhi NCR companion when you are visiting or arranging care for parents, family, friends, or loved ones in NCR. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                "who": [
                    "People living in the US, UK, Canada, Europe, Australia, UAE, or Singapore who want a full day of platonic company while visiting Delhi NCR.",
                    "Adults abroad booking a verified daytime companion for parents or loved ones who live in Delhi NCR.",
                    "Overseas visitors who want one fixed buddy for a long public day in NCR, without dating or intimacy.",
                ],
                "where": [
                    f"Virtual Full-Day companionship conversations are available across {ABROAD}.",
                    f"In-person Full-Day Buddy visits happen only in {NCR}, and only for people abroad who are visiting or booking for someone living there.",
                    "KinlyPal does not offer this service to India residents. India residents should use EkPal at ekpal.in.",
                ],
                "how": [
                    "Tell KinlyPal you are abroad, share the NCR date or virtual time zone, and describe the daytime support needed.",
                    "We match one police-verified companion and confirm a safe public itinerary or a virtual day-check-in plan.",
                    "You receive coordination on WhatsApp, with optional updates for family overseas.",
                ],
                "faqs": [
                    ["Can India residents book KinlyPal Full-Day Buddy?", "No. KinlyPal is for people abroad only. India residents should book EkPal at ekpal.in."],
                    ["Is this dating or intimate companionship?", "No. KinlyPal Full-Day Buddy is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship with police-verified companions in safe public venues."],
                    ["Can I book from overseas for my parents in Delhi NCR?", "Yes. People abroad can book an in-person Delhi NCR Full-Day Buddy for parents, family, friends, or loved ones living in NCR."],
                    ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                ],
            }
        },
    },
]


def meal_page(path, id_, label_en, label_hi, meal_en, meal_hi, venue_en, venue_hi):
    return {
        "path": path,
        "id": id_,
        "labelEn": label_en,
        "labelHi": label_hi,
        "ekpal": {
            "en": {
                "title": f"{label_en} in Delhi NCR | EkPal Platonic Companion",
                "description": f"Book a police-verified {label_en} in Delhi NCR for a calm {meal_en} in a safe public venue. Strictly non-intimate, non-physical, platonic companionship.",
                "h1": f"{label_en} in Delhi NCR",
                "kicker": f"{meal_en.upper()} · SAFE PUBLIC VENUES",
                "intro": f"EkPal {label_en} pairs you with a police-verified companion for a respectful {meal_en} in Delhi NCR. Meet at a {venue_en}, talk without judgment, and keep clear platonic boundaries. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                "who": [
                    f"Adults in Delhi NCR who want company for {meal_en} without dating or intimacy.",
                    "Newcomers, seniors, and working professionals who prefer a public, verified meet.",
                    "Families arranging a calm public meal companion for a relative in NCR.",
                ],
                "where": [
                    f"In-person {label_en} meetings are available only in {NCR}.",
                    f"Meet at a safe public {venue_en}. Private residences and intimate settings are not part of this service.",
                    "Virtual companionship is available across India if you only want a conversation.",
                ],
                "how": [
                    f"Share your preferred NCR locality, time, language, and {meal_en} plan.",
                    "EkPal confirms one police-verified companion and a public meeting point.",
                    "Meet, share the meal conversation, and close the booking with optional family update.",
                ],
                "faqs": [
                    [f"Is {label_en} a date?", f"No. {label_en} is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                    ["Where do meetings happen?", f"Meetings happen in safe public venues across {NCR}."],
                    ["Are companions verified?", "Yes. In-person companions complete ID checks and police verification before visits."],
                    ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                ],
            },
            "hi": {
                "title": f"दिल्ली एनसीआर में {label_hi} | EkPal प्लेटोनिक साथी",
                "description": f"दिल्ली एनसीआर में सुरक्षित सार्वजनिक स्थान पर {meal_hi} के लिए पुलिस-वेरिफाइड {label_hi} बुक करें। सेवा पूर्णतः नॉन-इंटिमेट, नॉन-फिजिकल और प्लेटोनिक है।",
                "h1": f"दिल्ली एनसीआर में {label_hi}",
                "kicker": f"{meal_hi} · सुरक्षित सार्वजनिक स्थान",
                "intro": f"EkPal {label_hi} दिल्ली एनसीआर में एक पुलिस-वेरिफाइड साथी के साथ सम्मानजनक {meal_hi} का विकल्प देता है। {venue_hi} पर मिलें, बिना जजमेंट बात करें और स्पष्ट प्लेटोनिक मर्यादा रखें। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                "who": [
                    f"दिल्ली एनसीआर के वे वयस्क जिन्हें डेटिंग या अंतरंगता के बिना {meal_hi} का साथ चाहिए।",
                    "नए निवासी, बुजुर्ग और कामकाजी लोग जो सार्वजनिक, सत्यापित मुलाकात पसंद करते हैं।",
                    "वे परिवार जो एनसीआर में किसी रिश्तेदार के लिए शांत सार्वजनिक भोजन साथी चाहते हैं।",
                ],
                "where": [
                    f"व्यक्तिगत {label_hi} मुलाकात केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में होती है।",
                    f"मुलाकात सुरक्षित सार्वजनिक {venue_hi} पर होती है। निजी घर या अंतरंग स्थान इस सेवा का हिस्सा नहीं हैं।",
                    "यदि केवल बातचीत चाहिए, तो पूरे भारत में वर्चुअल संगति उपलब्ध है।",
                ],
                "how": [
                    f"एनसीआर इलाका, समय, भाषा और {meal_hi} योजना बताएँ।",
                    "EkPal एक पुलिस-वेरिफाइड साथी और सार्वजनिक मिलन स्थल तय करता है।",
                    "मिलें, बातचीत करें और अनुरोध पर परिवार को अपडेट के साथ बुकिंग पूरी करें।",
                ],
                "faqs": [
                    [f"क्या {label_hi} डेट है?", f"नहीं। {label_hi} 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                    ["मुलाकात कहाँ होती है?", "मुलाकात दिल्ली एनसीआर के सुरक्षित सार्वजनिक स्थानों पर होती है।"],
                    ["क्या साथी सत्यापित होते हैं?", "हाँ। व्यक्तिगत साथी विज़िट से पहले पहचान जाँच और पुलिस वेरिफिकेशन पूरा करते हैं।"],
                    ["बुकिंग कैसे करें?", "ekpal.in पर बुक करें या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                ],
            },
        },
        "kinlypal": {
            "en": {
                "title": f"{label_en} for People Abroad | KinlyPal Companion",
                "description": f"KinlyPal {label_en} is for people abroad. Virtual company worldwide, plus public {meal_en} companion bookings in Delhi NCR for visitors and loved ones. Not for India residents.",
                "h1": f"{label_en} for People Abroad",
                "kicker": f"ABROAD · PUBLIC {meal_en.upper()} COMPANY",
                "intro": f"KinlyPal {label_en} is for people living outside India. Talk virtually from {ABROAD}, or book a police-verified companion for a public {meal_en} in Delhi NCR when you visit or arrange company for loved ones there. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                "who": [
                    f"People abroad who want a platonic {meal_en} companion while visiting Delhi NCR.",
                    f"Overseas families booking a public {meal_en} companion for parents or loved ones in NCR.",
                    "Adults outside India who want virtual mealtime conversation without intimacy or dating.",
                ],
                "where": [
                    f"Virtual {label_en} conversations are available across {ABROAD}.",
                    f"In-person {meal_en} meetings happen only in safe public venues in {NCR}, for people abroad visiting or booking for someone living there.",
                    "India residents cannot book KinlyPal. They should use EkPal at ekpal.in.",
                ],
                "how": [
                    "Confirm you are booking from abroad and share the time zone or NCR visit plan.",
                    "KinlyPal matches one police-verified companion for a virtual session or public NCR meet.",
                    "Complete the session and receive WhatsApp coordination, including family updates if requested.",
                ],
                "faqs": [
                    ["Is KinlyPal available to India residents?", "No. KinlyPal serves people abroad only. India residents should use ekpal.in."],
                    [f"Is {label_en} intimate or romantic?", "No. The service is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                    ["Can I book from overseas for someone in Delhi NCR?", "Yes. People abroad can book in-person Delhi NCR companionship for parents, family, friends, or loved ones living there."],
                    ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                ],
            }
        },
    }


PAGES.extend(
    [
        {
            "path": "/bazaar-buddy",
            "id": "bazaar-buddy",
            "labelEn": "Bazaar Buddy",
            "labelHi": "बाज़ार साथी",
            "ekpal": {
                "en": {
                    "title": "Bazaar Buddy in Delhi NCR | EkPal Shopping Companion",
                    "description": "Book a police-verified Bazaar Buddy in Delhi NCR for market walks, wedding shopping, and festive errands. Strictly platonic companionship in safe public markets.",
                    "h1": "Bazaar Buddy in Delhi NCR",
                    "kicker": "MARKETS · WEDDING & FESTIVE SHOPPING",
                    "intro": "EkPal Bazaar Buddy walks crowded Delhi NCR markets with you for wedding shopping, festive buying, and everyday bazaar errands. Your companion offers a second opinion, helps with bags, and keeps the outing public and respectful. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Shoppers in Delhi NCR who do not want to navigate busy markets alone.",
                        "Families arranging a verified market companion for a parent or relative.",
                        "Visitors within India who are in NCR for wedding or festival shopping.",
                    ],
                    "where": [
                        f"In-person Bazaar Buddy service is available only in {NCR}.",
                        "Outings stay in public markets, malls, and shopping streets.",
                        "Virtual planning calls are available across India before a market day.",
                    ],
                    "how": [
                        "Share the market list, locality, date, and whether you need bag help or a second opinion.",
                        "EkPal assigns one police-verified companion and confirms a public meeting point.",
                        "Shop together, return safely, and request a WhatsApp summary if family is tracking the outing.",
                    ],
                    "faqs": [
                        ["Is Bazaar Buddy a personal shopper plus date?", "No. It is market companionship only: 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Which markets can we cover?", f"Public markets and malls across {NCR}."],
                        ["Can elders use Bazaar Buddy?", "Yes. Many families book a patient companion for parents who find crowded bazaars tiring."],
                        ["How do I book?", "Use ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में बाज़ार साथी | EkPal शॉपिंग कंपेनियन",
                    "description": "दिल्ली एनसीआर में बाज़ार, शादी की खरीदारी और त्योहार के कामों के लिए पुलिस-वेरिफाइड बाज़ार साथी बुक करें। सेवा पूर्णतः प्लेटोनिक है।",
                    "h1": "दिल्ली एनसीआर में बाज़ार साथी",
                    "kicker": "बाज़ार · शादी व त्योहार शॉपिंग",
                    "intro": "EkPal बाज़ार साथी दिल्ली एनसीआर के भीड़ भरे बाज़ारों में शादी, त्योहार और रोज़मर्रा की खरीदारी में साथ चलता है। साथी दूसरी राय देता है, बैग सँभालने में मदद करता है और आउटिंग को सार्वजनिक व सम्मानजनक रखता है। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "दिल्ली एनसीआर के वे खरीदार जो भीड़ भरे बाज़ार अकेले नहीं घूमना चाहते।",
                        "वे परिवार जो माता-पिता या रिश्तेदार के लिए सत्यापित बाज़ार साथी चाहते हैं।",
                        "भारत के वे आगंतुक जो एनसीआर में शादी या त्योहार की खरीदारी के लिए आए हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत बाज़ार सेवा केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है।",
                        "आउटिंग सार्वजनिक बाज़ार, मॉल और शॉपिंग स्ट्रीट तक सीमित रहती है।",
                        "बाज़ार वाले दिन से पहले पूरे भारत में वर्चुअल प्लानिंग कॉल उपलब्ध है।",
                    ],
                    "how": [
                        "बाज़ार सूची, इलाका, तारीख और ज़रूरत बताएँ।",
                        "EkPal एक पुलिस-वेरिफाइड साथी और सार्वजनिक मिलन स्थल तय करता है।",
                        "साथ खरीदें, सुरक्षित लौटें और परिवार के लिए व्हाट्सऐप सार माँग सकते हैं।",
                    ],
                    "faqs": [
                        ["क्या बाज़ार साथी डेटिंग सेवा है?", "नहीं। यह केवल बाज़ार संगति है: 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship।"],
                        ["किन बाज़ारों में सेवा मिलती है?", "दिल्ली एनसीआर के सार्वजनिक बाज़ार और मॉल में।"],
                        ["क्या बुजुर्ग बाज़ार साथी ले सकते हैं?", "हाँ। कई परिवार भीड़ भरे बाज़ारों के लिए माता-पिता हेतु धैर्यवान साथी बुक करते हैं।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Bazaar Buddy for People Abroad | KinlyPal Delhi NCR Shopping Companion",
                    "description": "KinlyPal Bazaar Buddy is for people abroad visiting Delhi NCR or booking market help for loved ones. Virtual planning worldwide. Not for India residents.",
                    "h1": "Bazaar Buddy for People Abroad",
                    "kicker": "ABROAD BOOKINGS · NCR MARKET DAYS",
                    "intro": "KinlyPal Bazaar Buddy helps people abroad plan or book a police-verified market companion in Delhi NCR. Use it when you visit NCR, or when you arrange wedding and festive shopping help for parents, family, friends, or loved ones living there. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad visiting Delhi NCR who want a public market companion.",
                        "Overseas families booking bazaar help for loved ones living in NCR.",
                        "Adults outside India who want virtual planning before a Delhi NCR shopping day.",
                    ],
                    "where": [
                        f"Virtual planning is available across {ABROAD}.",
                        f"In-person bazaar outings happen only in public markets in {NCR}.",
                        "India residents should book EkPal at ekpal.in, not KinlyPal.",
                    ],
                    "how": [
                        "Share that you are abroad, the NCR market plan, and who the companion is for.",
                        "KinlyPal matches a police-verified buddy and confirms a public meeting point.",
                        "Receive WhatsApp coordination and optional family updates after the outing.",
                    ],
                    "faqs": [
                        ["Can India residents book KinlyPal Bazaar Buddy?", "No. KinlyPal is for people abroad only."],
                        ["Is this a dating service?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book from overseas for my parents?", "Yes. People abroad can book Delhi NCR bazaar companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        {
            "path": "/companion-buddy",
            "id": "companion-buddy",
            "labelEn": "Companion Buddy",
            "labelHi": "साथी बडी",
            "ekpal": {
                "en": {
                    "title": "Companion Buddy in Delhi NCR | EkPal Platonic Company",
                    "description": "Book a police-verified Companion Buddy in Delhi NCR for conversation, walks, and public company. Virtual companionship across India. Strictly platonic.",
                    "h1": "Companion Buddy in Delhi NCR",
                    "kicker": "EVERYDAY PLATONIC COMPANY",
                    "intro": "EkPal Companion Buddy is everyday human company for people who want to be heard. Meet in a safe public venue in Delhi NCR, or talk virtually from anywhere in India. The service is conversation, presence, and respectful company. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Adults in Delhi NCR who feel isolated and want a verified public companion.",
                        "Seniors who want regular conversation, walks, and a familiar face.",
                        "People anywhere in India who want virtual platonic listening.",
                    ],
                    "where": [
                        f"In-person Companion Buddy meetings are available only in {NCR}.",
                        "Meetings stay in safe public venues.",
                        "Virtual companionship is available across India.",
                    ],
                    "how": [
                        "Share whether you want an in-person NCR meet or a virtual India session.",
                        "EkPal matches one police-verified companion and confirms time and public venue or call link.",
                        "Talk, walk, or sit together, then close with optional family update.",
                    ],
                    "faqs": [
                        ["Is Companion Buddy therapy?", "No. It is non-clinical, platonic companionship, not medical or psychiatric care."],
                        ["Is the service intimate?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I stay with one companion?", "Yes. EkPal prefers a fixed personal companion so trust can grow."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में साथी बडी | EkPal प्लेटोनिक संगति",
                    "description": "दिल्ली एनसीआर में बातचीत, सैर और सार्वजनिक साथ के लिए पुलिस-वेरिफाइड साथी बडी बुक करें। पूरे भारत में वर्चुअल संगति उपलब्ध है।",
                    "h1": "दिल्ली एनसीआर में साथी बडी",
                    "kicker": "रोज़मर्रा की प्लेटोनिक संगति",
                    "intro": "EkPal साथी बडी उन लोगों के लिए रोज़मर्रा का मानवीय साथ है जो सुने जाना चाहते हैं। दिल्ली एनसीआर के सुरक्षित सार्वजनिक स्थान पर मिलें, या भारत में कहीं से वर्चुअल बात करें। सेवा बातचीत, उपस्थिति और सम्मानजनक साथ है। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "दिल्ली एनसीआर के वे वयस्क जो अकेलापन महसूस करते हैं और सत्यापित सार्वजनिक साथी चाहते हैं।",
                        "वे बुजुर्ग जिन्हें नियमित बातचीत, सैर और परिचित चेहरा चाहिए।",
                        "भारत में कहीं भी रहने वाले लोग जो वर्चुअल प्लेटोनिक संवाद चाहते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत मुलाकात केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है।",
                        "मुलाकात सुरक्षित सार्वजनिक स्थानों पर होती है।",
                        "वर्चुअल संगति पूरे भारत में उपलब्ध है।",
                    ],
                    "how": [
                        "बताएँ कि व्यक्तिगत एनसीआर मुलाकात चाहिए या भारत में वर्चुअल सेशन।",
                        "EkPal एक पुलिस-वेरिफाइड साथी तय करता है और समय व स्थान या कॉल की पुष्टि करता है।",
                        "बात करें, सैर करें या साथ बैठें, फिर अनुरोध पर परिवार अपडेट के साथ समापन करें।",
                    ],
                    "faqs": [
                        ["क्या साथी बडी थेरेपी है?", "नहीं। यह नॉन-क्लिनिकल प्लेटोनिक संगति है, चिकित्सा या मनोचिकित्सा नहीं।"],
                        ["क्या सेवा अंतरंग है?", "नहीं। यह 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["क्या एक ही साथी रह सकता है?", "हाँ। EkPal फिक्स्ड पर्सनल साथी मॉडल अपनाता है ताकि विश्वास बन सके।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Companion Buddy for People Abroad | KinlyPal Virtual & NCR Company",
                    "description": "KinlyPal Companion Buddy offers virtual platonic companionship for people abroad, plus Delhi NCR in-person company for visitors and loved ones. Not for India residents.",
                    "h1": "Companion Buddy for People Abroad",
                    "kicker": "VIRTUAL ABROAD · NCR FOR VISITORS & FAMILY",
                    "intro": "KinlyPal Companion Buddy is for people living outside India who want steady, platonic human company. Talk virtually from anywhere abroad, or book an in-person Delhi NCR companion when you visit or arrange company for loved ones in NCR. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad who want a fixed virtual companion across time zones.",
                        "Overseas visitors who want public company while in Delhi NCR.",
                        "Families abroad booking companionship for parents or loved ones in NCR.",
                    ],
                    "where": [
                        f"Virtual companionship is available across {ABROAD}.",
                        f"In-person meetings happen only in {NCR} for visitors from abroad or loved ones living there.",
                        "India residents should use EkPal at ekpal.in.",
                    ],
                    "how": [
                        "Tell us you are abroad and whether you need virtual company or an NCR visit booking.",
                        "KinlyPal matches one police-verified companion and confirms the session.",
                        "Complete the conversation or public meet, with WhatsApp coordination as needed.",
                    ],
                    "faqs": [
                        ["Is KinlyPal for people living in India?", "No. KinlyPal is for people abroad only."],
                        ["Is Companion Buddy intimate?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book for my parents in Delhi NCR from overseas?", "Yes. People abroad can book in-person NCR companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        meal_page("/coffee-buddy", "coffee-buddy", "Coffee Buddy", "कॉफ़ी साथी", "coffee meetup", "कॉफ़ी मुलाकात", "cafe", "कैफ़े"),
        meal_page("/lunch-buddy", "lunch-buddy", "Lunch Buddy", "लंच साथी", "lunch meetup", "लंच मुलाकात", "restaurant", "रेस्तराँ"),
        meal_page("/dinner-buddy", "dinner-buddy", "Dinner Buddy", "डिनर साथी", "dinner meetup", "डिनर मुलाकात", "restaurant", "रेस्तराँ"),
        {
            "path": "/movie-buddy",
            "id": "movie-buddy",
            "labelEn": "Movie Buddy",
            "labelHi": "मूवी साथी",
            "ekpal": {
                "en": {
                    "title": "Movie Buddy in Delhi NCR | EkPal Cinema Companion",
                    "description": "Book a police-verified Movie Buddy in Delhi NCR for a cinema outing in a public multiplex. Strictly non-intimate, non-physical, platonic companionship.",
                    "h1": "Movie Buddy in Delhi NCR",
                    "kicker": "CINEMA · PUBLIC MULTIPLEX OUTINGS",
                    "intro": "EkPal Movie Buddy joins you for a film in a public Delhi NCR multiplex, plus a short conversation before or after the show. The outing stays social, public, and boundaried. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Adults in Delhi NCR who want cinema company without a date.",
                        "Newcomers who prefer a verified companion for an evening public outing.",
                        "Families booking a movie companion for a relative who does not want to go alone.",
                    ],
                    "where": [
                        f"In-person Movie Buddy outings are available only in {NCR}.",
                        "Meet at a public multiplex or cinema lobby.",
                        "Virtual film-chat sessions are available across India.",
                    ],
                    "how": [
                        "Share the film, cinema locality, show time, and language preference.",
                        "EkPal confirms a police-verified companion and a public meeting point.",
                        "Watch the film, keep the outing platonic, and close with optional family update.",
                    ],
                    "faqs": [
                        ["Is Movie Buddy a date night?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Where do we meet?", f"Public cinemas across {NCR}."],
                        ["Can I book for a parent?", "Yes. Families often book a verified companion so a parent can enjoy a public film outing."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में मूवी साथी | EkPal सिनेमा कंपेनियन",
                    "description": "दिल्ली एनसीआर के सार्वजनिक मल्टीप्लेक्स में फ़िल्म के लिए पुलिस-वेरिफाइड मूवी साथी बुक करें। सेवा पूर्णतः प्लेटोनिक है।",
                    "h1": "दिल्ली एनसीआर में मूवी साथी",
                    "kicker": "सिनेमा · सार्वजनिक मल्टीप्लेक्स आउटिंग",
                    "intro": "EkPal मूवी साथी दिल्ली एनसीआर के सार्वजनिक मल्टीप्लेक्स में फ़िल्म देखने साथ चलता है और शो से पहले या बाद में छोटी बातचीत करता है। आउटिंग सामाजिक, सार्वजनिक और मर्यादित रहती है। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "दिल्ली एनसीआर के वे वयस्क जिन्हें डेट के बिना सिनेमा साथ चाहिए।",
                        "नए निवासी जो शाम की सार्वजनिक आउटिंग के लिए सत्यापित साथी चाहते हैं।",
                        "वे परिवार जो अकेले न जाने वाले रिश्तेदार के लिए मूवी साथी बुक करते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत मूवी आउटिंग केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है।",
                        "मुलाकात सार्वजनिक मल्टीप्लेक्स या सिनेमा लॉबी में होती है।",
                        "फ़िल्म पर वर्चुअल बातचीत पूरे भारत में उपलब्ध है।",
                    ],
                    "how": [
                        "फ़िल्म, सिनेमा इलाका, शो समय और भाषा बताएँ।",
                        "EkPal पुलिस-वेरिफाइड साथी और सार्वजनिक मिलन स्थल तय करता है।",
                        "फ़िल्म देखें, आउटिंग प्लेटोनिक रखें और अनुरोध पर परिवार अपडेट दें।",
                    ],
                    "faqs": [
                        ["क्या मूवी साथी डेट नाइट है?", "नहीं। यह 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["मुलाकात कहाँ होती है?", "दिल्ली एनसीआर के सार्वजनिक सिनेमाघरों में।"],
                        ["क्या माता-पिता के लिए बुक कर सकते हैं?", "हाँ। परिवार अक्सर सत्यापित साथी बुक करते हैं ताकि बुजुर्ग सार्वजनिक फ़िल्म आउटिंग का आनंद ले सकें।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Movie Buddy for People Abroad | KinlyPal Cinema Companion",
                    "description": "KinlyPal Movie Buddy is for people abroad: virtual film conversation worldwide, plus public cinema company in Delhi NCR for visitors and loved ones. Not for India residents.",
                    "h1": "Movie Buddy for People Abroad",
                    "kicker": "ABROAD · PUBLIC CINEMA COMPANY",
                    "intro": "KinlyPal Movie Buddy is for people living outside India. Chat about films virtually, or book a police-verified cinema companion in Delhi NCR when you visit or arrange a public movie outing for loved ones there. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad visiting Delhi NCR who want public cinema company.",
                        "Overseas families booking a movie companion for loved ones in NCR.",
                        "Adults outside India who want virtual film conversation.",
                    ],
                    "where": [
                        f"Virtual Movie Buddy conversations are available across {ABROAD}.",
                        f"In-person cinema outings happen only in public multiplexes in {NCR}.",
                        "India residents should book EkPal at ekpal.in.",
                    ],
                    "how": [
                        "Confirm you are abroad and share the virtual time or NCR show plan.",
                        "KinlyPal matches a police-verified companion.",
                        "Complete the virtual chat or public cinema outing with WhatsApp coordination.",
                    ],
                    "faqs": [
                        ["Can India residents book KinlyPal Movie Buddy?", "No. KinlyPal is for people abroad only."],
                        ["Is this a date?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book from overseas for family in NCR?", "Yes. People abroad can book Delhi NCR cinema companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        {
            "path": "/weekend-buddy",
            "id": "weekend-buddy",
            "labelEn": "Weekend Buddy",
            "labelHi": "वीकेंड साथी",
            "ekpal": {
                "en": {
                    "title": "Weekend Buddy in Delhi NCR | EkPal Saturday Sunday Companion",
                    "description": "Book a police-verified Weekend Buddy in Delhi NCR for Saturday or Sunday public company, walks, cafes, and daytime plans. Strictly platonic.",
                    "h1": "Weekend Buddy in Delhi NCR",
                    "kicker": "SATURDAY & SUNDAY · PUBLIC DAY PLANS",
                    "intro": "EkPal Weekend Buddy covers Saturday and Sunday isolation with a police-verified companion for public daytime plans in Delhi NCR. Walk, sit at a cafe, visit a park, or keep a calm weekend routine. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Adults in Delhi NCR whose weekends feel empty or isolating.",
                        "Seniors who want a familiar companion for weekend walks and tea.",
                        "Families arranging weekend company for a relative in NCR.",
                    ],
                    "where": [
                        f"In-person Weekend Buddy plans are available only in {NCR}.",
                        "Plans stay in safe public venues.",
                        "Virtual weekend check-ins are available across India.",
                    ],
                    "how": [
                        "Share the weekend date, locality, and preferred public plan.",
                        "EkPal matches one police-verified companion.",
                        "Spend the booked weekend window together in public, then close with optional family update.",
                    ],
                    "faqs": [
                        ["Is Weekend Buddy a dating weekend?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book only Saturday or only Sunday?", "Yes. Share the exact weekend window you need."],
                        ["Is overnight company included?", "No. Weekend Buddy is a daytime public companionship booking."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में वीकेंड साथी | EkPal शनिवार रविवार कंपेनियन",
                    "description": "दिल्ली एनसीआर में शनिवार या रविवार की सार्वजनिक संगति, सैर और कैफ़े योजना के लिए पुलिस-वेरिफाइड वीकेंड साथी बुक करें।",
                    "h1": "दिल्ली एनसीआर में वीकेंड साथी",
                    "kicker": "शनिवार व रविवार · सार्वजनिक दिन योजना",
                    "intro": "EkPal वीकेंड साथी शनिवार और रविवार के अकेलेपन में दिल्ली एनसीआर की सार्वजनिक दिन योजना के लिए पुलिस-वेरिफाइड साथी देता है। सैर करें, कैफ़े में बैठें, पार्क जाएँ या शांत दिनचर्या रखें। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "दिल्ली एनसीआर के वे वयस्क जिनके वीकेंड सूने या अकेले लगते हैं।",
                        "वे बुजुर्ग जिन्हें वीकेंड सैर और चाय के लिए परिचित साथी चाहिए।",
                        "वे परिवार जो एनसीआर में रिश्तेदार के लिए वीकेंड साथ बुक करते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत वीकेंड योजना केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है।",
                        "योजना सुरक्षित सार्वजनिक स्थानों तक सीमित रहती है।",
                        "वर्चुअल वीकेंड चेक-इन पूरे भारत में उपलब्ध है।",
                    ],
                    "how": [
                        "वीकेंड तारीख, इलाका और पसंदीदा सार्वजनिक योजना बताएँ।",
                        "EkPal एक पुलिस-वेरिफाइड साथी तय करता है।",
                        "बुक किया गया समय सार्वजनिक स्थान पर साथ बिताएँ और अनुरोध पर परिवार अपडेट दें।",
                    ],
                    "faqs": [
                        ["क्या वीकेंड साथी डेटिंग वीकेंड है?", "नहीं। यह 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["क्या केवल शनिवार या केवल रविवार बुक कर सकते हैं?", "हाँ। जितना वीकेंड समय चाहिए, वही बताएँ।"],
                        ["क्या रात भर का साथ शामिल है?", "नहीं। वीकेंड साथी दिन की सार्वजनिक संगति बुकिंग है।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Weekend Buddy for People Abroad | KinlyPal Weekend Companion",
                    "description": "KinlyPal Weekend Buddy offers virtual weekend companionship for people abroad, plus Delhi NCR weekend company for visitors and loved ones. Not for India residents.",
                    "h1": "Weekend Buddy for People Abroad",
                    "kicker": "ABROAD WEEKENDS · NCR VISITOR PLANS",
                    "intro": "KinlyPal Weekend Buddy supports people abroad through quiet Saturdays and Sundays. Book virtual weekend conversation from overseas, or arrange a police-verified public weekend companion in Delhi NCR when you visit or book for loved ones there. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad who want virtual weekend company across time zones.",
                        "Overseas visitors spending a weekend in Delhi NCR.",
                        "Families abroad booking weekend companionship for loved ones in NCR.",
                    ],
                    "where": [
                        f"Virtual Weekend Buddy sessions are available across {ABROAD}.",
                        f"In-person weekend plans happen only in public venues in {NCR}.",
                        "India residents should use EkPal at ekpal.in.",
                    ],
                    "how": [
                        "Confirm you are abroad and share the weekend window or NCR visit dates.",
                        "KinlyPal matches a police-verified companion.",
                        "Complete the virtual session or public NCR weekend plan with WhatsApp coordination.",
                    ],
                    "faqs": [
                        ["Can India residents book KinlyPal Weekend Buddy?", "No. KinlyPal is for people abroad only."],
                        ["Is overnight company included?", "No. This is platonic daytime or virtual companionship."],
                        ["Can I book from overseas for parents in NCR?", "Yes. People abroad can book Delhi NCR weekend companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        {
            "path": "/holiday-buddy",
            "id": "holiday-buddy",
            "labelEn": "Holiday Buddy",
            "labelHi": "हॉलिडे साथी",
            "ekpal": {
                "en": {
                    "title": "Holiday Buddy in Delhi NCR | EkPal Festival & Holiday Companion",
                    "description": "Book a police-verified Holiday Buddy in Delhi NCR for festivals, public holidays, and family-away days. Strictly platonic company in safe public venues.",
                    "h1": "Holiday Buddy in Delhi NCR",
                    "kicker": "FESTIVALS & PUBLIC HOLIDAYS",
                    "intro": "EkPal Holiday Buddy is for festival days and public holidays when family is away or a celebration feels quiet. Meet a police-verified companion for a public outing, meal conversation, or calm holiday routine in Delhi NCR. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Adults in Delhi NCR spending a festival or public holiday alone.",
                        "Seniors whose children are travelling during holidays.",
                        "Families arranging holiday company for a relative in NCR.",
                    ],
                    "where": [
                        f"In-person Holiday Buddy visits are available only in {NCR}.",
                        "Holiday plans stay in safe public venues.",
                        "Virtual holiday check-ins are available across India.",
                    ],
                    "how": [
                        "Share the holiday date, locality, and the kind of public company you want.",
                        "EkPal matches a police-verified companion and confirms the plan.",
                        "Spend the holiday window together in public, with optional family update.",
                    ],
                    "faqs": [
                        ["Is Holiday Buddy a romantic holiday date?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book Diwali, Christmas, or other festival days?", "Yes. Share the exact holiday date and preferred public plan."],
                        ["Is this available outside Delhi NCR in person?", "No. In-person EkPal service is Delhi NCR only. Virtual companionship is available across India."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में हॉलिडे साथी | EkPal त्योहार व अवकाश कंपेनियन",
                    "description": "दिल्ली एनसीआर में त्योहार, सार्वजनिक अवकाश और परिवार के बाहर होने वाले दिनों के लिए पुलिस-वेरिफाइड हॉलिडे साथी बुक करें।",
                    "h1": "दिल्ली एनसीआर में हॉलिडे साथी",
                    "kicker": "त्योहार व सार्वजनिक अवकाश",
                    "intro": "EkPal हॉलिडे साथी उन त्योहारों और सार्वजनिक अवकाशों के लिए है जब परिवार दूर हो या उत्सव सूना लगे। दिल्ली एनसीआर में पुलिस-वेरिफाइड साथी के साथ सार्वजनिक आउटिंग, भोजन पर बातचीत या शांत दिनचर्या रखें। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "दिल्ली एनसीआर के वे वयस्क जो त्योहार या अवकाश अकेले बिता रहे हैं।",
                        "वे बुजुर्ग जिनके बच्चे छुट्टियों में यात्रा पर हैं।",
                        "वे परिवार जो एनसीआर में रिश्तेदार के लिए हॉलिडे साथ बुक करते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत हॉलिडे सेवा केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में है।",
                        "हॉलिडे योजना सुरक्षित सार्वजनिक स्थानों तक सीमित रहती है।",
                        "वर्चुअल हॉलिडे चेक-इन पूरे भारत में उपलब्ध है।",
                    ],
                    "how": [
                        "अवकाश की तारीख, इलाका और पसंदीदा सार्वजनिक साथ बताएँ।",
                        "EkPal पुलिस-वेरिफाइड साथी तय करता है और योजना की पुष्टि करता है।",
                        "अवकाश का समय सार्वजनिक स्थान पर साथ बिताएँ और अनुरोध पर परिवार अपडेट दें।",
                    ],
                    "faqs": [
                        ["क्या हॉलिडे साथी रोमांटिक डेट है?", "नहीं। यह 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["क्या दिवाली, क्रिसमस या अन्य त्योहार बुक कर सकते हैं?", "हाँ। सही तारीख और सार्वजनिक योजना बताएँ।"],
                        ["क्या दिल्ली एनसीआर के बाहर व्यक्तिगत सेवा है?", "नहीं। EkPal की व्यक्तिगत सेवा केवल दिल्ली एनसीआर में है। वर्चुअल संगति पूरे भारत में उपलब्ध है।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Holiday Buddy for People Abroad | KinlyPal Festival Companion",
                    "description": "KinlyPal Holiday Buddy supports people abroad on festivals and public holidays, with virtual company worldwide and Delhi NCR holiday bookings for visitors and loved ones. Not for India residents.",
                    "h1": "Holiday Buddy for People Abroad",
                    "kicker": "ABROAD HOLIDAYS · NCR FESTIVAL COMPANY",
                    "intro": "KinlyPal Holiday Buddy is for people living outside India who feel a festival or public holiday more sharply away from home. Book virtual holiday conversation, or arrange a police-verified public holiday companion in Delhi NCR when you visit or book for loved ones there. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad spending a festival or holiday without family nearby.",
                        "Overseas visitors in Delhi NCR during a holiday period.",
                        "Families abroad booking holiday companionship for loved ones in NCR.",
                    ],
                    "where": [
                        f"Virtual Holiday Buddy sessions are available across {ABROAD}.",
                        f"In-person holiday plans happen only in public venues in {NCR}.",
                        "India residents should use EkPal at ekpal.in.",
                    ],
                    "how": [
                        "Confirm you are abroad and share the holiday date or NCR visit plan.",
                        "KinlyPal matches a police-verified companion.",
                        "Complete the virtual session or public NCR holiday outing with WhatsApp coordination.",
                    ],
                    "faqs": [
                        ["Can India residents book KinlyPal Holiday Buddy?", "No. KinlyPal is for people abroad only."],
                        ["Is this a romantic holiday service?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book from overseas for parents in NCR?", "Yes. People abroad can book Delhi NCR holiday companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        {
            "path": "/tour-and-vacation-buddy",
            "id": "tour-and-vacation-buddy",
            "labelEn": "Tour & Vacation Buddy",
            "labelHi": "टूर व वैकेशन साथी",
            "ekpal": {
                "en": {
                    "title": "Tour and Vacation Buddy in Delhi NCR | EkPal Travel Companion",
                    "description": "Book a police-verified Tour and Vacation Buddy for Delhi NCR city days, heritage walks, and local vacation company. Strictly platonic. Virtual planning across India.",
                    "h1": "Tour and Vacation Buddy in Delhi NCR",
                    "kicker": "CITY DAYS · HERITAGE WALKS · LOCAL VACATION COMPANY",
                    "intro": "EkPal Tour and Vacation Buddy helps you spend a Delhi NCR city day or short local vacation with a police-verified companion. Explore public heritage sites, cafes, and daytime routes at an unhurried pace. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People in India spending a vacation or city day in Delhi NCR who want verified company.",
                        "Seniors and couples' family members who want a patient public tour companion. Couples may book a companion for logistics and company; the service remains platonic.",
                        "Families arranging a local NCR outing companion for a relative.",
                    ],
                    "where": [
                        f"In-person Tour and Vacation Buddy days are available only in {NCR}.",
                        "Outings stay on public tourist, heritage, park, and daytime city routes.",
                        "Virtual trip-planning conversations are available across India.",
                    ],
                    "how": [
                        "Share dates, NCR localities, pace, and whether the booking is for you or a relative.",
                        "EkPal matches a police-verified companion and confirms a public itinerary.",
                        "Travel the day together, then close with optional family WhatsApp update.",
                    ],
                    "faqs": [
                        ["Is Tour and Vacation Buddy a romantic travel package?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Does EkPal offer in-person tours outside Delhi NCR?", "In-person EkPal companionship is Delhi NCR only. Virtual planning is available across India."],
                        ["Can elders book a slower heritage day?", "Yes. Companions can keep a gentle pace for public heritage and park visits."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "दिल्ली एनसीआर में टूर व वैकेशन साथी | EkPal यात्रा कंपेनियन",
                    "description": "दिल्ली एनसीआर के शहर दिवस, हेरिटेज वॉक और स्थानीय अवकाश साथ के लिए पुलिस-वेरिफाइड टूर व वैकेशन साथी बुक करें। सेवा पूर्णतः प्लेटोनिक है।",
                    "h1": "दिल्ली एनसीआर में टूर व वैकेशन साथी",
                    "kicker": "शहर दिवस · हेरिटेज वॉक · स्थानीय अवकाश साथ",
                    "intro": "EkPal टूर व वैकेशन साथी दिल्ली एनसीआर के शहर दिवस या छोटे स्थानीय अवकाश में पुलिस-वेरिफाइड साथी देता है। सार्वजनिक धरोहर स्थल, कैफ़े और दिन के मार्ग आराम से देखें। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "भारत में रहने वाले वे लोग जो दिल्ली एनसीआर में अवकाश या शहर दिवस पर सत्यापित साथ चाहते हैं।",
                        "वे बुजुर्ग जिन्हें धैर्यवान सार्वजनिक टूर साथी चाहिए।",
                        "वे परिवार जो रिश्तेदार के लिए स्थानीय एनसीआर आउटिंग साथी बुक करते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत टूर दिवस केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में हैं।",
                        "आउटिंग सार्वजनिक पर्यटन, धरोहर, पार्क और दिन के शहर मार्गों पर रहती है।",
                        "वर्चुअल यात्रा योजना पूरे भारत में उपलब्ध है।",
                    ],
                    "how": [
                        "तारीखें, एनसीआर इलाके, गति और बताएँ कि बुकिंग आपके लिए है या रिश्तेदार के लिए।",
                        "EkPal पुलिस-वेरिफाइड साथी तय करता है और सार्वजनिक यात्रा योजना की पुष्टि करता है।",
                        "दिन साथ बिताएँ और अनुरोध पर परिवार को व्हाट्सऐप अपडेट दें।",
                    ],
                    "faqs": [
                        ["क्या यह रोमांटिक यात्रा पैकेज है?", "नहीं। यह 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["क्या दिल्ली एनसीआर के बाहर व्यक्तिगत टूर मिलता है?", "EkPal की व्यक्तिगत संगति केवल दिल्ली एनसीआर में है। वर्चुअल योजना पूरे भारत में उपलब्ध है।"],
                        ["क्या बुजुर्ग धीमी हेरिटेज यात्रा बुक कर सकते हैं?", "हाँ। साथी सार्वजनिक धरोहर और पार्क विज़िट में सहज गति रख सकते हैं।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "Tour and Vacation Buddy for People Abroad | KinlyPal Delhi NCR Travel Companion",
                    "description": "KinlyPal Tour and Vacation Buddy is for people abroad visiting Delhi NCR or booking a travel companion for loved ones. Virtual planning worldwide. Not for India residents.",
                    "h1": "Tour and Vacation Buddy for People Abroad",
                    "kicker": "ABROAD VISITORS · DELHI NCR CITY DAYS",
                    "intro": "KinlyPal Tour and Vacation Buddy is for people living outside India who are visiting Delhi NCR, or booking a companion for parents, family, friends, or loved ones living there. Plan virtually from overseas, then use a police-verified companion for public city days in NCR. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "People abroad visiting Delhi NCR who want a verified public tour companion.",
                        "Overseas families booking a city-day companion for loved ones in NCR.",
                        "Adults outside India who want virtual vacation planning before an NCR visit.",
                    ],
                    "where": [
                        f"Virtual planning is available across {ABROAD}.",
                        f"In-person tour days happen only in public venues and routes in {NCR}.",
                        "India residents should book EkPal at ekpal.in.",
                    ],
                    "how": [
                        "Confirm you are abroad and share visit dates, NCR localities, and who the companion is for.",
                        "KinlyPal matches a police-verified companion and confirms a public itinerary.",
                        "Complete the city day and receive WhatsApp coordination for family overseas.",
                    ],
                    "faqs": [
                        ["Can India residents book KinlyPal Tour and Vacation Buddy?", "No. KinlyPal is for people abroad only."],
                        ["Is this a romantic vacation package?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["Can I book from overseas for my parents?", "Yes. People abroad can book Delhi NCR tour companionship for loved ones living there."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
        {
            "path": "/nri-delhi-ncr-bookings",
            "id": "nri-delhi-ncr-bookings",
            "labelEn": "NRI Delhi NCR Bookings",
            "labelHi": "एनआरआई दिल्ली एनसीआर बुकिंग",
            "ekpal": {
                "en": {
                    "title": "Family Delhi NCR Companion Bookings | EkPal India Desk",
                    "description": "EkPal helps families in India arrange police-verified Delhi NCR companion visits for parents and relatives. Virtual coordination across India. Strictly platonic.",
                    "h1": "Family Companion Bookings for Delhi NCR",
                    "kicker": "INDIA FAMILIES · PARENT & RELATIVE CARE IN NCR",
                    "intro": "EkPal Family Delhi NCR Bookings help relatives living in India arrange a police-verified companion for parents or loved ones in Delhi NCR. Coordinate hospital visits, walks, temple outings, or a calm public day, with WhatsApp updates after the visit. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "Adult children living elsewhere in India who need on-ground company for parents in Delhi NCR.",
                        "Relatives arranging hospital, temple, market, or walking support in NCR.",
                        "Families who want one fixed, police-verified companion and clear visit updates.",
                    ],
                    "where": [
                        f"In-person visits are available only in {NCR}.",
                        "Coordination calls are available across India.",
                        "Meetings and escorts stay in safe public venues and agreed daytime routes.",
                    ],
                    "how": [
                        "Share the NCR address locality, visit type, date, and family contact for updates.",
                        "EkPal matches a police-verified companion and confirms the public or doorstep plan.",
                        "The companion completes the visit and sends a WhatsApp summary to the booking family.",
                    ],
                    "faqs": [
                        ["Is this a medical nursing service?", "No. EkPal provides non-clinical platonic companionship and visit support, not medical treatment."],
                        ["Can families outside Delhi NCR book?", "Yes, if the in-person visit is for someone living in Delhi NCR. Virtual coordination is available across India."],
                        ["Is the companion intimate or live-in care?", "No. The service is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship."],
                        ["How do I book?", "Book on ekpal.in or WhatsApp +91 92175 45701. Email hello@ekpal.in."],
                    ],
                },
                "hi": {
                    "title": "परिवार के लिए दिल्ली एनसीआर साथी बुकिंग | EkPal भारत डेस्क",
                    "description": "EkPal भारत में रहने वाले परिवारों को दिल्ली एनसीआर में माता-पिता और रिश्तेदारों के लिए पुलिस-वेरिफाइड साथी विज़िट व्यवस्थित करने में मदद करता है।",
                    "h1": "दिल्ली एनसीआर के लिए पारिवारिक साथी बुकिंग",
                    "kicker": "भारत के परिवार · एनसीआर में माता-पिता व रिश्तेदार साथ",
                    "intro": "EkPal पारिवारिक दिल्ली एनसीआर बुकिंग भारत में रहने वाले रिश्तेदारों को दिल्ली एनसीआर में माता-पिता या प्रियजनों के लिए पुलिस-वेरिफाइड साथी दिलाने में मदद करती है। अस्पताल विज़िट, सैर, मंदिर या शांत सार्वजनिक दिन समन्वयित करें और विज़िट के बाद व्हाट्सऐप अपडेट पाएँ। हर बुकिंग 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।",
                    "who": [
                        "भारत में अन्यत्र रहने वाले वे वयस्क बच्चे जिन्हें दिल्ली एनसीआर में माता-पिता के लिए स्थानीय साथ चाहिए।",
                        "वे रिश्तेदार जो एनसीआर में अस्पताल, मंदिर, बाज़ार या सैर सहायता व्यवस्थित करते हैं।",
                        "वे परिवार जो एक स्थायी पुलिस-वेरिफाइड साथी और स्पष्ट विज़िट अपडेट चाहते हैं।",
                    ],
                    "where": [
                        "व्यक्तिगत विज़िट केवल दिल्ली, नोएडा, ग्रेटर नोएडा, गुरुग्राम, फरीदाबाद और गाज़ियाबाद में होती है।",
                        "समन्वय कॉल पूरे भारत में उपलब्ध हैं।",
                        "मुलाकात और साथ सुरक्षित सार्वजनिक स्थानों व तय दिन मार्गों पर रहता है।",
                    ],
                    "how": [
                        "एनसीआर इलाका, विज़िट प्रकार, तारीख और अपडेट के लिए परिवार संपर्क बताएँ।",
                        "EkPal पुलिस-वेरिफाइड साथी तय करता है और योजना की पुष्टि करता है।",
                        "साथी विज़िट पूरी करता है और बुकिंग परिवार को व्हाट्सऐप सार भेजता है।",
                    ],
                    "faqs": [
                        ["क्या यह मेडिकल नर्सिंग सेवा है?", "नहीं। EkPal नॉन-क्लिनिकल प्लेटोनिक संगति और विज़िट सहायता देता है, चिकित्सा उपचार नहीं।"],
                        ["क्या दिल्ली एनसीआर के बाहर के परिवार बुक कर सकते हैं?", "हाँ, यदि व्यक्तिगत विज़िट दिल्ली एनसीआर में रहने वाले व्यक्ति के लिए हो। वर्चुअल समन्वय पूरे भारत में उपलब्ध है।"],
                        ["क्या साथी अंतरंग या लिव-इन केयर है?", "नहीं। सेवा 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship है।"],
                        ["बुकिंग कैसे करें?", "ekpal.in या +91 92175 45701 पर व्हाट्सऐप करें। ईमेल hello@ekpal.in।"],
                    ],
                },
            },
            "kinlypal": {
                "en": {
                    "title": "NRI Delhi NCR Bookings | KinlyPal Companion Desk for People Abroad",
                    "description": "KinlyPal NRI Delhi NCR Bookings let people abroad arrange police-verified companion visits for parents and loved ones in Delhi NCR, plus virtual family coordination. Not for India residents.",
                    "h1": "NRI Delhi NCR Bookings for People Abroad",
                    "kicker": "ABROAD FAMILIES · PARENT CARE IN DELHI NCR",
                    "intro": "KinlyPal NRI Delhi NCR Bookings are for people living outside India who need trusted on-ground companionship for parents, family, friends, or loved ones in Delhi NCR. Coordinate from the US, UK, Canada, Europe, Australia, UAE, or Singapore, receive WhatsApp updates, and keep every visit platonic. KinlyPal is not for India residents. Every booking is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship.",
                    "who": [
                        "NRIs and other people abroad booking companion visits for parents in Delhi NCR.",
                        "Overseas families arranging hospital, walking, temple, or holiday company for loved ones in NCR.",
                        "People abroad visiting Delhi NCR who also want a verified companion during their stay.",
                    ],
                    "where": [
                        f"Virtual coordination is available across {ABROAD}.",
                        f"In-person visits happen only in {NCR}.",
                        "India residents should use EkPal at ekpal.in. KinlyPal does not serve India residents.",
                    ],
                    "how": [
                        "Share your country, time zone, the NCR locality, visit type, and family contacts.",
                        "KinlyPal matches a police-verified companion and confirms the visit plan.",
                        "After the visit, the booking family abroad receives a WhatsApp summary.",
                    ],
                    "faqs": [
                        ["Can someone living in India book KinlyPal NRI Delhi NCR Bookings?", "No. KinlyPal is for people abroad only. India residents should use ekpal.in."],
                        ["Can I book from the US or UK for my parents in Noida or Delhi?", "Yes. People abroad can book in-person Delhi NCR companionship for parents, family, friends, or loved ones living there."],
                        ["Is this intimate or medical care?", "No. It is 100% Strictly Non-Intimate · Non-Physical · Platonic Companionship and non-clinical visit support."],
                        ["How do I contact KinlyPal?", "Book on kinlypal.com or WhatsApp +91 92175 45701. Email hello@kinlypal.com."],
                    ],
                }
            },
        },
    ]
)

# Fix couples wording on tour page - keep platonic and clear
for page in PAGES:
    if page["id"] == "tour-and-vacation-buddy":
        page["ekpal"]["en"]["who"][1] = "Seniors and families who want a patient public tour companion for a Delhi NCR city day."

content = {
    "pledge": PLEDGE,
    "whatsapp": "+91 92175 45701",
    "whatsappLink": "https://wa.me/919217545701",
    "pages": PAGES,
    "home": {
        "ekpal": {
            "en": {
                "title": "EkPal · Strictly Non-Intimate Companionship in Delhi NCR & Virtual India",
                "description": "EkPal offers police-verified, strictly non-intimate, non-physical, platonic companionship in Delhi NCR and virtual companionship across India.",
                "h1": "A trusted human companion who listens, cares, and walks beside you.",
            },
            "hi": {
                "title": "EkPal · दिल्ली एनसीआर में नॉन-इंटिमेट संगति और पूरे भारत में वर्चुअल साथ",
                "description": "EkPal दिल्ली एनसीआर में पुलिस-वेरिफाइड, पूर्णतः नॉन-इंटिमेट, नॉन-फिजिकल, प्लेटोनिक संगति और पूरे भारत में वर्चुअल साथ देता है।",
                "h1": "एक भरोसेमंद साथी, जो आपकी बात सुने, समझे और साथ चले।",
            },
        },
        "kinlypal": {
            "en": {
                "title": "KinlyPal · Virtual Companionship for People Abroad & Delhi NCR Visitor Bookings",
                "description": "KinlyPal is for people abroad: virtual platonic companionship across the US, UK, Canada, Europe, Australia, UAE, and Singapore, plus Delhi NCR companion bookings for visitors and loved ones. Not for India residents.",
                "h1": "A warm, steady human companion for people living abroad.",
            }
        },
    },
    "stories": {
        "ekpal": {
            "en": {
                "title": "EkPal Stories & Reviews · Delhi NCR Platonic Companionship",
                "description": "Read EkPal companion stories and community reviews for strictly non-intimate, platonic support across Delhi NCR and virtual India.",
                "h1": "Human stories across Delhi NCR and India",
            },
            "hi": {
                "title": "EkPal कहानियाँ व रिव्यू · दिल्ली एनसीआर प्लेटोनिक संगति",
                "description": "दिल्ली एनसीआर और वर्चुअल भारत में EkPal की नॉन-इंटिमेट प्लेटोनिक सेवा कहानियाँ और सामुदायिक रिव्यू पढ़ें।",
                "h1": "दिल्ली एनसीआर और भारत की मानवीय कहानियाँ",
            },
        },
        "kinlypal": {
            "en": {
                "title": "KinlyPal Stories & Reviews · Companionship for People Abroad",
                "description": "Read KinlyPal stories from people abroad, including virtual companionship and Delhi NCR bookings for visitors and loved ones. Not for India residents.",
                "h1": "Human stories from people living abroad",
            }
        },
    },
}

# Ensure page order matches the required 11 routes
order = [
    "/full-day-buddy",
    "/bazaar-buddy",
    "/companion-buddy",
    "/coffee-buddy",
    "/lunch-buddy",
    "/dinner-buddy",
    "/movie-buddy",
    "/weekend-buddy",
    "/holiday-buddy",
    "/tour-and-vacation-buddy",
    "/nri-delhi-ncr-bookings",
]
by_path = {p["path"]: p for p in content["pages"]}
content["pages"] = [by_path[p] for p in order]
assert len(content["pages"]) == 11

out = Path(__file__).resolve().parent / "seo-content.json"
out.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out} with {len(content['pages'])} pages")
