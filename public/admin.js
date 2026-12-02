const TOKEN_KEY = "ekpal_admin_token";
let siteConfig = JSON.parse(JSON.stringify(window.EKPAL_DEFAULT_CONFIG));
let bookings = [];
let subscribers = [];
let dispatchLogs = [];
let staticMode = false;

function getToken() {
  return localStorage.getItem(TOKEN_KEY) || "";
}

function showBanner(msg, ok = true) {
  const el = document.getElementById("adminSaveBanner");
  el.className = `status-msg ${ok ? "ok" : "err"}`;
  el.textContent = msg;
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text == null ? "" : String(text);
  return div.innerHTML;
}

async function api(path, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (getToken()) headers["X-Admin-Token"] = getToken();
  if (options.body && !headers["Content-Type"]) headers["Content-Type"] = "application/json";
  const res = await fetch(path, { ...options, headers });
  const ct = res.headers.get("content-type") || "";
  if (!ct.includes("application/json")) {
    const err = new Error("STATIC_MODE");
    err.status = res.status;
    throw err;
  }
  const data = await res.json();
  if (!res.ok) {
    const err = new Error(data.error || "Request failed");
    err.status = res.status;
    throw err;
  }
  return data;
}

const PREVIEW_STORAGE_KEY = "ekpal_preview_site_config";

async function loadAllAdminData() {
  try {
    const [siteData, bookingData] = await Promise.all([api("/api/site"), api("/api/admin/bookings")]);
    siteConfig = { ...window.EKPAL_DEFAULT_CONFIG, ...siteData.config };
    bookings = bookingData.bookings || [];
    try {
      const subData = await api("/api/admin/subscribers");
      subscribers = subData.subscribers || [];
      dispatchLogs = subData.logs || [];
    } catch (_) {}
    staticMode = false;
    document.getElementById("backendModeNotice").style.display = "none";
  } catch (err) {
    if (err.message === "STATIC_MODE" || err.status === 404 || err.status === 503) {
      staticMode = true;
      try {
        const cached = localStorage.getItem(PREVIEW_STORAGE_KEY);
        if (cached) siteConfig = { ...window.EKPAL_DEFAULT_CONFIG, ...JSON.parse(cached) };
      } catch (_) {}
      const notice = document.getElementById("backendModeNotice");
      notice.style.display = "block";
      notice.innerHTML =
        "<strong>Preview Mode (Browser Saved):</strong> Your changes save cleanly in this browser. To sync edits for <strong>every visitor worldwide</strong>, connect Cloudflare D1 (<code>worker.js</code> + <code>schema.sql</code>).";
    } else {
      throw err;
    }
  }
  renderBookings();
  renderNavAndBrandEditors();
  renderCategoryEditors();
  renderPlanEditors();
  renderBuddyEditors();
  renderFaqEditors();
  renderTemplateEditors();
  renderSubscribersAndLogs();
}

function renderBookings() {
  document.getElementById("bookingCount").textContent = bookings.length;
  const tbody = document.getElementById("bookingsBody");
  if (!bookings.length) {
    tbody.innerHTML = `<tr><td colspan="7" class="muted">No bookings yet. Submissions appear here automatically once backend/D1 is active.</td></tr>`;
    return;
  }
  tbody.innerHTML = bookings
    .map((b) => {
      const dt = new Date(b.created_at * 1000).toLocaleString();
      return `
        <tr>
          <td>${escapeHtml(dt)}</td>
          <td><strong>${escapeHtml(b.brand)}</strong></td>
          <td>${escapeHtml(b.full_name)}<br/><span class="muted">${escapeHtml(b.contact)}</span></td>
          <td>${escapeHtml(b.city_country || "—")}<br/><span class="muted">${escapeHtml(b.age_group)}</span></td>
          <td>${escapeHtml(b.service_mode)}<br/><span class="muted">${escapeHtml(b.plan_id)} · ${escapeHtml(b.preferred_language)}</span></td>
          <td>${escapeHtml(b.notes || "—")}</td>
          <td>
            <select data-booking-status="${b.id}">
              ${["new", "contacted", "scheduled", "completed", "archived"]
                .map((s) => `<option value="${s}" ${b.status === s ? "selected" : ""}>${s}</option>`)
                .join("")}
            </select>
          </td>
        </tr>`;
    })
    .join("");

  tbody.querySelectorAll("[data-booking-status]").forEach((sel) => {
    sel.addEventListener("change", async () => {
      try {
        await api(`/api/admin/bookings/${sel.dataset.bookingStatus}`, {
          method: "PUT",
          body: JSON.stringify({ status: sel.value }),
        });
        showBanner("Booking status updated.");
      } catch (err) {
        showBanner(err.message, false);
      }
    });
  });
}

function renderNavAndBrandEditors() {
  const navWrap = document.getElementById("navEditors");
  navWrap.innerHTML = ["en", "hi"]
    .map((lang) => {
      const n = (siteConfig.navLabels && siteConfig.navLabels[lang]) || window.EKPAL_DEFAULT_CONFIG.navLabels[lang];
      return `
        <div class="card" data-nav-lang="${lang}">
          <h3 style="margin-top:0;">Menu Labels (${lang === "en" ? "English" : "Hindi"})</h3>
          <div class="field"><label>Who We Help</label><input data-f="audience" value="${escapeHtml(n.audience)}" /></div>
          <div class="field"><label>Service Guide / Explainers</label><input data-f="categories" value="${escapeHtml(n.categories)}" /></div>
          <div class="field"><label>How It Works</label><input data-f="how" value="${escapeHtml(n.how)}" /></div>
          <div class="field"><label>Plans</label><input data-f="plans" value="${escapeHtml(n.plans)}" /></div>
          <div class="field"><label>Safety</label><input data-f="safety" value="${escapeHtml(n.safety)}" /></div>
          <div class="field"><label>Book Call</label><input data-f="book" value="${escapeHtml(n.book)}" /></div>
        </div>`;
    })
    .join("");

  const wrap = document.getElementById("brandEditors");
  wrap.innerHTML = ["in", "global"]
    .map((key) => {
      const b = siteConfig.brands[key];
      return `
        <div class="card" data-brand-key="${key}">
          <h3 style="margin-top:0;">${key === "in" ? "India (EkPal.in)" : "Global (KinlyPal.com)"}</h3>
          <div class="field"><label>Brand Name</label><input data-f="name" value="${escapeHtml(b.name)}" /></div>
          <div class="field"><label>WhatsApp / Phone</label><input data-f="whatsapp" value="${escapeHtml(b.whatsapp)}" /></div>
          <div class="field"><label>Primary Email (hello@)</label><input data-f="email" value="${escapeHtml(b.email)}" /></div>
          <div class="field"><label>Helpdesk Email (help@)</label><input data-f="supportEmail" value="${escapeHtml(b.supportEmail || "")}" /></div>
          <div class="field"><label>Badge (EN)</label><input data-f="heroBadgeEn" value="${escapeHtml(b.heroBadgeEn || "")}" /></div>
          <div class="field"><label>Badge (HI)</label><input data-f="heroBadgeHi" value="${escapeHtml(b.heroBadgeHi || "")}" /></div>
          <div class="field"><label>Hero Title (EN)</label><input data-f="heroTitleEn" value="${escapeHtml(b.heroTitleEn || "")}" /></div>
          <div class="field"><label>Hero Title (HI)</label><input data-f="heroTitleHi" value="${escapeHtml(b.heroTitleHi || "")}" /></div>
          <div class="field"><label>Subtitle (EN)</label><textarea data-f="heroSubEn" rows="2">${escapeHtml(b.heroSubEn || "")}</textarea></div>
          <div class="field"><label>Subtitle (HI)</label><textarea data-f="heroSubHi" rows="2">${escapeHtml(b.heroSubHi || "")}</textarea></div>
        </div>`;
    })
    .join("");
}

function renderCategoryEditors() {
  const wrap = document.getElementById("categoryEditors");
  wrap.innerHTML = (siteConfig.categories || [])
    .map(
      (c, idx) => `
      <div class="card" data-cat-idx="${idx}">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong>Category #${idx + 1}</strong>
          <button type="button" class="btn btn-secondary" data-del-cat="${idx}" style="padding:5px 10px;">Remove</button>
        </div>
        <div class="field"><label>Icon</label><input data-f="icon" value="${escapeHtml(c.icon || "🤝")}" /></div>
        <div class="field"><label>MP4 Video URL (Optional — overrides storyboard)</label><input data-f="videoUrl" value="${escapeHtml(c.videoUrl || "")}" placeholder="/videos/service.mp4 or https://..." /></div>
        <div class="field"><label>Title (EN)</label><input data-f="titleEn" value="${escapeHtml(c.titleEn)}" /></div>
        <div class="field"><label>Title (HI)</label><input data-f="titleHi" value="${escapeHtml(c.titleHi)}" /></div>
        <div class="field"><label>Description (EN)</label><textarea data-f="descEn" rows="2">${escapeHtml(c.descEn)}</textarea></div>
        <div class="field"><label>Description (HI)</label><textarea data-f="descHi" rows="2">${escapeHtml(c.descHi)}</textarea></div>
        <div class="field"><label>Scene 1 Line (EN)</label><input data-scene="0-en" value="${escapeHtml(c.scenes?.[0]?.lineEn || "")}" /></div>
        <div class="field"><label>Scene 1 Line (HI)</label><input data-scene="0-hi" value="${escapeHtml(c.scenes?.[0]?.lineHi || "")}" /></div>
      </div>`
    )
    .join("");

  wrap.querySelectorAll("[data-del-cat]").forEach((btn) => {
    btn.onclick = () => {
      siteConfig.categories.splice(Number(btn.dataset.delCat), 1);
      renderCategoryEditors();
    };
  });
}

function renderPlanEditors() {
  const wrap = document.getElementById("planEditors");
  wrap.innerHTML = (siteConfig.plans || [])
    .map(
      (p, idx) => `
      <div class="card" data-plan-idx="${idx}">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong>Plan #${idx + 1}</strong>
          <button type="button" class="btn btn-secondary" data-del-plan="${idx}" style="padding:5px 10px;">Remove</button>
        </div>
        <div class="field"><label>Title (EN)</label><input data-f="titleEn" value="${escapeHtml(p.titleEn || p.title || "")}" /></div>
        <div class="field"><label>Title (HI)</label><input data-f="titleHi" value="${escapeHtml(p.titleHi || "")}" /></div>
        <div class="field"><label>Price (INR)</label><input data-f="priceInr" value="${escapeHtml(p.priceInr)}" /></div>
        <div class="field"><label>Price (USD)</label><input data-f="priceUsd" value="${escapeHtml(p.priceUsd)}" /></div>
        <div class="field"><label>Features EN (one per line)</label><textarea data-f="featuresEn" rows="3">${escapeHtml((p.featuresEn || p.features || []).join("\n"))}</textarea></div>
        <div class="field"><label>Features HI (one per line)</label><textarea data-f="featuresHi" rows="3">${escapeHtml((p.featuresHi || []).join("\n"))}</textarea></div>
      </div>`
    )
    .join("");

  wrap.querySelectorAll("[data-del-plan]").forEach((btn) => {
    btn.onclick = () => {
      siteConfig.plans.splice(Number(btn.dataset.delPlan), 1);
      renderPlanEditors();
    };
  });

  const payWrap = document.getElementById("paymentEditors");
  if (payWrap) {
    const pay = siteConfig.payments || window.EKPAL_DEFAULT_CONFIG.payments;
    payWrap.innerHTML = `
      <h3 style="margin-top:0;">💳 Payment Gateway &amp; UPI Settings</h3>
      <div class="card-grid">
        <div class="field"><label>UPI ID (India ₹)</label><input data-pay-f="upiId" value="${escapeHtml(pay.upiId || "")}" placeholder="8448706929-2@ibl" /></div>
        <div class="field"><label>Razorpay Payment Page / Link (India ₹)</label><input data-pay-f="razorpayLinkIn" value="${escapeHtml(pay.razorpayLinkIn || "")}" placeholder="https://rzp.io/l/..." /></div>
        <div class="field"><label>Stripe Payment Link (Global $)</label><input data-pay-f="stripeLinkGlobal" value="${escapeHtml(pay.stripeLinkGlobal || "")}" placeholder="https://buy.stripe.com/..." /></div>
        <div class="field"><label>Checkout Note (English)</label><input data-pay-f="noteEn" value="${escapeHtml(pay.noteEn || "")}" /></div>
        <div class="field"><label>Checkout Note (Hindi)</label><input data-pay-f="noteHi" value="${escapeHtml(pay.noteHi || "")}" /></div>
      </div>
    `;
  }
}

function renderBuddyEditors() {
  const wrap = document.getElementById("buddyEditors");
  wrap.innerHTML = (siteConfig.buddies || [])
    .map(
      (b, idx) => `
      <div class="card" data-buddy-idx="${idx}">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong>Buddy #${idx + 1}</strong>
          <button type="button" class="btn btn-secondary" data-del-buddy="${idx}" style="padding:5px 10px;">Remove</button>
        </div>
        <div class="field"><label>Name</label><input data-f="name" value="${escapeHtml(b.name)}" /></div>
        <div class="field"><label>Role (EN)</label><input data-f="roleEn" value="${escapeHtml(b.roleEn || b.role || "")}" /></div>
        <div class="field"><label>Role (HI)</label><input data-f="roleHi" value="${escapeHtml(b.roleHi || "")}" /></div>
        <div class="field"><label>Areas (EN)</label><input data-f="cityEn" value="${escapeHtml(b.cityEn || b.city || "")}" /></div>
        <div class="field"><label>Verification</label><input data-f="verificationEn" value="${escapeHtml(b.verificationEn || b.verification || "")}" /></div>
        <div class="field"><label>Bio (EN)</label><textarea data-f="bioEn" rows="2">${escapeHtml(b.bioEn || b.bio || "")}</textarea></div>
      </div>`
    )
    .join("");

  wrap.querySelectorAll("[data-del-buddy]").forEach((btn) => {
    btn.onclick = () => {
      siteConfig.buddies.splice(Number(btn.dataset.delBuddy), 1);
      renderBuddyEditors();
    };
  });
}

function renderFaqEditors() {
  document.getElementById("disclaimerEnInput").value = siteConfig.disclaimerEn || "";
  document.getElementById("disclaimerHiInput").value = siteConfig.disclaimerHi || "";
  const wrap = document.getElementById("faqEditors");
  wrap.innerHTML = (siteConfig.faqs || [])
    .map(
      (f, idx) => `
      <div class="card" data-faq-idx="${idx}">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
          <strong>FAQ #${idx + 1}</strong>
          <button type="button" class="btn btn-secondary" data-del-faq="${idx}" style="padding:5px 10px;">Remove</button>
        </div>
        <div class="field"><label>Question (EN)</label><input data-f="qEn" value="${escapeHtml(f.qEn || f.q || "")}" /></div>
        <div class="field"><label>Answer (EN)</label><textarea data-f="aEn" rows="2">${escapeHtml(f.aEn || f.a || "")}</textarea></div>
        <div class="field"><label>Question (HI)</label><input data-f="qHi" value="${escapeHtml(f.qHi || "")}" /></div>
        <div class="field"><label>Answer (HI)</label><textarea data-f="aHi" rows="2">${escapeHtml(f.aHi || "")}</textarea></div>
      </div>`
    )
    .join("");

  wrap.querySelectorAll("[data-del-faq]").forEach((btn) => {
    btn.onclick = () => {
      siteConfig.faqs.splice(Number(btn.dataset.delFaq), 1);
      renderFaqEditors();
    };
  });
}

async function saveSiteConfig() {
  if (staticMode) {
    try {
      localStorage.setItem(PREVIEW_STORAGE_KEY, JSON.stringify(siteConfig));
    } catch (_) {}
    showBanner("Saved locally in this browser for instant preview! Connect Cloudflare D1 (worker.js) to publish edits to all visitors worldwide.", true);
    return;
  }
  const res = await api("/api/admin/site", {
    method: "PUT",
    body: JSON.stringify({ config: siteConfig }),
  });
  siteConfig = res.config;
  showBanner("All changes saved live to database!");
}

document.getElementById("saveBrandsBtn").onclick = async () => {
  if (!siteConfig.navLabels) siteConfig.navLabels = JSON.parse(JSON.stringify(window.EKPAL_DEFAULT_CONFIG.navLabels));
  document.querySelectorAll("[data-nav-lang]").forEach((card) => {
    const lang = card.dataset.navLang;
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.navLabels[lang][input.dataset.f] = input.value;
    });
  });
  document.querySelectorAll("[data-brand-key]").forEach((card) => {
    const key = card.dataset.brandKey;
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.brands[key][input.dataset.f] = input.value;
    });
  });
  await saveSiteConfig();
};

document.getElementById("addCategoryBtn").onclick = () => {
  siteConfig.categories.push({
    id: `cat-${Date.now()}`,
    icon: "✨",
    prop: "phone",
    tagEn: "SERVICE · 0:30",
    tagHi: "सेवा · 0:30",
    titleEn: "New Companion Category",
    titleHi: "नई कंपैनियन सेवा",
    descEn: "Describe this emotional or physical companion service.",
    descHi: "इस सेवा का विवरण यहाँ लिखें।",
    scenes: JSON.parse(JSON.stringify(window.EKPAL_DEFAULT_CONFIG.categories[0].scenes)),
  });
  renderCategoryEditors();
};

document.getElementById("saveCategoriesBtn").onclick = async () => {
  document.querySelectorAll("[data-cat-idx]").forEach((card) => {
    const idx = Number(card.dataset.catIdx);
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.categories[idx][input.dataset.f] = input.value;
    });
    const s0En = card.querySelector('[data-scene="0-en"]');
    const s0Hi = card.querySelector('[data-scene="0-hi"]');
    if (siteConfig.categories[idx].scenes?.[0]) {
      if (s0En) siteConfig.categories[idx].scenes[0].lineEn = s0En.value;
      if (s0Hi) siteConfig.categories[idx].scenes[0].lineHi = s0Hi.value;
    }
  });
  await saveSiteConfig();
};

document.getElementById("addPlanBtn").onclick = () => {
  siteConfig.plans.push({
    id: `plan-${Date.now()}`,
    badgeEn: "New Plan",
    badgeHi: "नया प्लान",
    titleEn: "Custom Plan",
    titleHi: "कस्टम प्लान",
    subtitleEn: "Details here",
    subtitleHi: "विवरण यहाँ लिखें",
    priceInr: "₹999",
    priceUsd: "$15",
    featuresEn: ["Feature 1"],
    featuresHi: ["सुविधा 1"],
    active: true,
  });
  renderPlanEditors();
};

document.getElementById("savePlansBtn").onclick = async () => {
  document.querySelectorAll("[data-plan-idx]").forEach((card) => {
    const idx = Number(card.dataset.planIdx);
    card.querySelectorAll("[data-f]").forEach((input) => {
      if (input.dataset.f === "featuresEn" || input.dataset.f === "featuresHi") {
        siteConfig.plans[idx][input.dataset.f] = input.value.split("\n").map((s) => s.trim()).filter(Boolean);
      } else {
        siteConfig.plans[idx][input.dataset.f] = input.value;
      }
    });
  });
  if (!siteConfig.payments) siteConfig.payments = { ...window.EKPAL_DEFAULT_CONFIG.payments };
  document.querySelectorAll("[data-pay-f]").forEach((input) => {
    siteConfig.payments[input.dataset.payF] = input.value;
  });
  await saveSiteConfig();
};

document.getElementById("addBuddyBtn").onclick = () => {
  siteConfig.buddies.push({
    id: `buddy-${Date.now()}`,
    name: "New Companion",
    initials: "NC",
    roleEn: "Personal Companion",
    roleHi: "पर्सनल साथी",
    cityEn: "Delhi-NCR & Virtual",
    cityHi: "दिल्ली-एनसीआर और वर्चुअल",
    languagesEn: "English, Hindi",
    languagesHi: "अंग्रेज़ी, हिंदी",
    specialtiesEn: "Listening, outings",
    specialtiesHi: "संवाद और आउटिंग",
    verificationEn: "Aadhaar KYC + Police Verified • Non-Clinical",
    verificationHi: "आधार KYC + पुलिस वेरिफाइड • नॉन-क्लिनिकल",
    bioEn: "Short introduction here.",
    bioHi: "संक्षिप्त परिचय।",
    active: true,
  });
  renderBuddyEditors();
};

document.getElementById("saveBuddiesBtn").onclick = async () => {
  document.querySelectorAll("[data-buddy-idx]").forEach((card) => {
    const idx = Number(card.dataset.buddyIdx);
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.buddies[idx][input.dataset.f] = input.value;
    });
  });
  await saveSiteConfig();
};

document.getElementById("addFaqBtn").onclick = () => {
  siteConfig.faqs.push({
    id: `faq-${Date.now()}`,
    qEn: "New question?",
    qHi: "नया प्रश्न?",
    aEn: "Answer here.",
    aHi: "उत्तर यहाँ लिखें।",
  });
  renderFaqEditors();
};

document.getElementById("saveFaqsBtn").onclick = async () => {
  siteConfig.disclaimerEn = document.getElementById("disclaimerEnInput").value;
  siteConfig.disclaimerHi = document.getElementById("disclaimerHiInput").value;
  document.querySelectorAll("[data-faq-idx]").forEach((card) => {
    const idx = Number(card.dataset.faqIdx);
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.faqs[idx][input.dataset.f] = input.value;
    });
  });
  await saveSiteConfig();
};

function renderTemplateEditors() {
  const wrap = document.getElementById("templateEditors");
  if (!wrap) return;
  const templates = siteConfig.templates || window.EKPAL_DEFAULT_CONFIG.templates;
  const labels = {
    inquiry: "1. New Service Query / Booking",
    trial: "2. Familiarization / Trial Request",
    newsletter: "3. Newsletter Subscription Welcome",
  };
  wrap.innerHTML = ["inquiry", "trial", "newsletter"]
    .map((key) => {
      const t = templates[key] || window.EKPAL_DEFAULT_CONFIG.templates[key];
      return `
        <div class="card" data-tpl-key="${key}">
          <strong>${escapeHtml(labels[key])}</strong>
          <div class="field" style="margin-top:10px;"><label>Email Subject</label><input data-f="emailSubject" value="${escapeHtml(t.emailSubject)}" /></div>
          <div class="field"><label>Email Material / Body</label><textarea data-f="emailBody" rows="4">${escapeHtml(t.emailBody)}</textarea></div>
          <div class="field"><label>WhatsApp / SMS Message</label><textarea data-f="smsWhatsappBody" rows="3">${escapeHtml(t.smsWhatsappBody)}</textarea></div>
        </div>`;
    })
    .join("");
}

function renderSubscribersAndLogs() {
  const subCount = document.getElementById("subscriberCount");
  const subBody = document.getElementById("subscribersBody");
  if (subCount && subBody) {
    subCount.textContent = subscribers.length;
    subBody.innerHTML = subscribers.length
      ? subscribers
          .map(
            (s) => `
          <tr>
            <td>${escapeHtml(new Date(s.created_at * 1000).toLocaleString())}</td>
            <td>${escapeHtml(s.brand)}</td>
            <td>${escapeHtml(s.name)}</td>
            <td>${escapeHtml(s.email)}</td>
            <td>${escapeHtml(s.phone || "—")}</td>
            <td>${escapeHtml(s.preferred_language)}</td>
          </tr>`
          )
          .join("")
      : `<tr><td colspan="6" class="muted">No newsletter subscribers yet.</td></tr>`;
  }

  const logCount = document.getElementById("logCount");
  const logsBody = document.getElementById("logsBody");
  if (logCount && logsBody) {
    logCount.textContent = dispatchLogs.length;
    logsBody.innerHTML = dispatchLogs.length
      ? dispatchLogs
          .map(
            (l) => `
          <tr>
            <td>${escapeHtml(new Date(l.created_at * 1000).toLocaleString())}</td>
            <td>${escapeHtml(l.event_type)}</td>
            <td><strong>${escapeHtml(l.channel)}</strong></td>
            <td>${escapeHtml(l.recipient)}</td>
            <td><strong>${escapeHtml(l.subject || "—")}</strong><br/><span class="muted">${escapeHtml(String(l.body || "").slice(0, 110))}</span></td>
            <td>${escapeHtml(l.delivery_status)}</td>
          </tr>`
          )
          .join("")
      : `<tr><td colspan="6" class="muted">No messages logged yet. Trigger a booking or newsletter signup once backend/D1 is active.</td></tr>`;
  }
}

document.getElementById("saveTemplatesBtn")?.addEventListener("click", async () => {
  if (!siteConfig.templates) siteConfig.templates = JSON.parse(JSON.stringify(window.EKPAL_DEFAULT_CONFIG.templates));
  document.querySelectorAll("[data-tpl-key]").forEach((card) => {
    const key = card.dataset.tplKey;
    if (!siteConfig.templates[key]) siteConfig.templates[key] = {};
    card.querySelectorAll("[data-f]").forEach((input) => {
      siteConfig.templates[key][input.dataset.f] = input.value;
    });
  });
  await saveSiteConfig();
});

document.getElementById("exportSubCsvBtn")?.addEventListener("click", () => {
  const cols = ["id", "brand", "name", "email", "phone", "preferred_language", "created_at"];
  const lines = [cols.join(",")].concat(
    subscribers.map((s) => cols.map((c) => `"${String(s[c] ?? "").replaceAll('"', '""')}"`).join(","))
  );
  const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8;" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "ekpal-kinlypal-subscribers.csv";
  a.click();
});

document.getElementById("exportCsvBtn").onclick = () => {
  const cols = ["id", "brand", "full_name", "contact", "city_country", "age_group", "service_mode", "plan_id", "preferred_language", "status", "notes"];
  const lines = [cols.join(",")].concat(
    bookings.map((b) => cols.map((c) => `"${String(b[c] ?? "").replaceAll('"', '""')}"`).join(","))
  );
  const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8;" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "ekpal-kinlypal-bookings.csv";
  a.click();
};

document.getElementById("refreshBookingsBtn").onclick = loadAllAdminData;

document.querySelectorAll("[data-admin-tab]").forEach((btn) => {
  btn.onclick = () => {
    const tab = btn.dataset.adminTab;
    document.querySelectorAll("[data-admin-tab]").forEach((b) => b.classList.toggle("active", b === btn));
    document.querySelectorAll("[data-panel]").forEach((p) => {
      p.style.display = p.dataset.panel === tab ? "block" : "none";
    });
  };
});

document.getElementById("loginForm").onsubmit = async (e) => {
  e.preventDefault();
  const statusEl = document.getElementById("loginStatus");
  const pin = document.getElementById("pinInput").value.trim();
  try {
    const data = await api("/api/admin/login", { method: "POST", body: JSON.stringify({ pin }) });
    localStorage.setItem(TOKEN_KEY, data.token);
    await enterDashboard();
  } catch (err) {
    if (err.message === "STATIC_MODE" || err.status === 404 || err.status === 503) {
      if (pin === "1234") {
        localStorage.setItem(TOKEN_KEY, "static-preview");
        await enterDashboard();
        return;
      }
      statusEl.className = "status-msg err";
      statusEl.textContent = "Static mode default PIN is 1234";
      return;
    }
    statusEl.className = "status-msg err";
    statusEl.textContent = err.message;
  }
};

document.getElementById("pinForm").onsubmit = async (e) => {
  e.preventDefault();
  try {
    await api("/api/admin/pin", {
      method: "POST",
      body: JSON.stringify({ newPin: document.getElementById("newPinInput").value }),
    });
    document.getElementById("newPinInput").value = "";
    showBanner("Admin PIN updated.");
  } catch (err) {
    showBanner(err.message, false);
  }
};

document.getElementById("logoutBtn").onclick = async () => {
  try {
    await api("/api/admin/logout", { method: "POST", body: "{}" });
  } catch (_) {}
  localStorage.removeItem(TOKEN_KEY);
  document.getElementById("dashboard").style.display = "none";
  document.getElementById("logoutBtn").style.display = "none";
  document.getElementById("loginCard").style.display = "block";
};

async function enterDashboard() {
  try {
    await loadAllAdminData();
    document.getElementById("loginCard").style.display = "none";
    document.getElementById("dashboard").style.display = "block";
    document.getElementById("logoutBtn").style.display = "inline-flex";
  } catch (_) {
    localStorage.removeItem(TOKEN_KEY);
  }
}

if (getToken()) enterDashboard();
