/**
 * Server-rendered Buddy SEO pages, brand injection, and crawl files
 * for EkPal.in and KinlyPal.com.
 */

import SEO_CONTENT from "./seo-content.json" with { type: "json" };
import BLOG_CONTENT from "./blog-content.json" with { type: "json" };

export const PLEDGE = SEO_CONTENT.pledge;
export const SEO_PATHS = SEO_CONTENT.pages.map((page) => page.path);
export const INDEXNOW_KEY = "fab074c290f50798a742824f8d1f93ab";
const LASTMOD = "2026-12-29";
const APEX_HOSTS = new Set(["ekpal.in", "kinlypal.com"]);
const GOOGLE_SITE_VERIFICATION = {
  ekpal: "6ZXcphE8Y1KohIeParTqA7YEw5qQYOYkL_BZVeRTQwg",
  kinlypal: "Cn0Sw-k3O_SxYaEy9PGARA4-QDZsLStSGuQlk3AAgDE",
};
const FONT_CSS =
  "https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;500;600;700;800&family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap";

const BUDDY_LINKS = SEO_CONTENT.pages.map((page) => ({
  path: page.path,
  labelEn: page.labelEn,
  labelHi: page.labelHi,
}));

export function resolveBrand(hostname) {
  const host = String(hostname || "").toLowerCase().split(":")[0];
  if (host.includes("ekpal")) {
    return {
      key: "ekpal",
      name: "EkPal",
      word: "EKPAL",
      domain: "ekpal.in",
      origin: "https://ekpal.in",
      email: "hello@ekpal.in",
      hindi: true,
      audience: "Delhi NCR in person and virtual companionship across India",
    };
  }
  return {
    key: "kinlypal",
    name: "KinlyPal",
    word: "KINLYPAL",
    domain: "kinlypal.com",
    origin: "https://kinlypal.com",
    email: "hello@kinlypal.com",
    hindi: false,
    audience: "People abroad, with Delhi NCR bookings for visitors and loved ones",
  };
}

export function normalizePath(pathname) {
  let path = String(pathname || "/");
  if (path.length > 1 && path.endsWith("/")) path = path.slice(0, -1);
  return path || "/";
}

function escapeHtml(value) {
  return String(value || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function jsonLd(data) {
  return JSON.stringify(data).replaceAll("<", "\\u003c");
}

function pageByPath(path) {
  return SEO_CONTENT.pages.find((page) => page.path === path) || null;
}

function localeCopy(page, brand, lang) {
  const pack = brand.key === "ekpal" ? page.ekpal : page.kinlypal;
  if (brand.hindi && lang === "hi" && pack.hi) return pack.hi;
  return pack.en;
}

function homeCopy(brand, lang) {
  const pack = brand.key === "ekpal" ? SEO_CONTENT.home.ekpal : SEO_CONTENT.home.kinlypal;
  if (brand.hindi && lang === "hi" && pack.hi) return pack.hi;
  return pack.en;
}

function storiesCopy(brand, lang) {
  const pack = brand.key === "ekpal" ? SEO_CONTENT.stories.ekpal : SEO_CONTENT.stories.kinlypal;
  if (brand.hindi && lang === "hi" && pack.hi) return pack.hi;
  return pack.en;
}

function pageUrl(brand, path, lang = "en") {
  const base = path === "/" ? `${brand.origin}/` : `${brand.origin}${path}`;
  if (brand.hindi && lang === "hi") return path === "/" ? `${brand.origin}/?lang=hi` : `${base}?lang=hi`;
  return base;
}

function hreflangLinks(brand, path, enUrl, hiUrl) {
  const english = enUrl || pageUrl(brand, path, "en");
  const links = [`<link rel="alternate" hreflang="en" href="${escapeHtml(english)}" />`];
  if (brand.hindi) {
    const hindi = hiUrl || pageUrl(brand, path, "hi");
    links.push(`<link rel="alternate" hreflang="hi" href="${escapeHtml(hindi)}" />`);
  }
  links.push(`<link rel="alternate" hreflang="x-default" href="${escapeHtml(english)}" />`);
  return links.join("\n  ");
}

function fontLinks() {
  return `<link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preload" as="style" href="${FONT_CSS}" />
  <link href="${FONT_CSS}" rel="stylesheet" media="print" onload="this.media='all'" />
  <noscript><link href="${FONT_CSS}" rel="stylesheet" /></noscript>`;
}

function ogImage(brand) {
  return `${brand.origin}/images/${brand.key === "ekpal" ? "og-ekpal.png" : "og-kinlypal.png"}`;
}

export function wwwRedirectLocation(hostname, pathWithQuery) {
  const host = String(hostname || "").toLowerCase().split(":")[0];
  if (host.startsWith("www.") && APEX_HOSTS.has(host.slice(4))) {
    const suffix = String(pathWithQuery || "/").startsWith("/") ? pathWithQuery : `/${pathWithQuery}`;
    return `https://${host.slice(4)}${suffix}`;
  }
  return null;
}

function seoHead({ brand, title, description, canonical, lang, graph, path }) {
  const locale = lang === "hi" ? "hi_IN" : "en_US";
  return `
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>${escapeHtml(title)}</title>
  <meta name="description" content="${escapeHtml(description)}" />
  <link rel="canonical" href="${escapeHtml(canonical)}" />
  ${hreflangLinks(brand, path || "/", null, null)}
  <meta name="google-site-verification" content="${GOOGLE_SITE_VERIFICATION[brand.key]}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="${escapeHtml(brand.name)}" />
  <meta property="og:title" content="${escapeHtml(title)}" />
  <meta property="og:description" content="${escapeHtml(description)}" />
  <meta property="og:url" content="${escapeHtml(canonical)}" />
  <meta property="og:locale" content="${locale}" />
  <meta property="og:image" content="${escapeHtml(ogImage(brand))}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${escapeHtml(title)}" />
  <meta name="twitter:description" content="${escapeHtml(description)}" />
  <meta name="twitter:image" content="${escapeHtml(ogImage(brand))}" />
  <script type="application/ld+json">${jsonLd(graph)}</script>`;
}

function sharedCss() {
  return `
  :root {
    --white: #ffffff; --gallery: #f7f8fc; --ink: #111827; --muted: #5a6578;
    --fox-navy: #06112b; --fox-cobalt: #0047cc; --sun-gold: #ffb703; --sun-warm: #fb8500;
    --border: #e5e9f2; --wa: #16a34a;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { max-width: 100%; overflow-x: hidden; }
  body {
    background: var(--white); color: var(--ink);
    font-family: "Montserrat", "Noto Sans Devanagari", system-ui, sans-serif;
    line-height: 1.65; -webkit-font-smoothing: antialiased;
  }
  .shell { max-width: 1120px; margin: 0 auto; padding: 0 24px; }
  header {
    position: sticky; top: 0; z-index: 80;
    background: rgba(255,255,255,0.96); backdrop-filter: blur(14px);
    border-bottom: 1px solid var(--border);
  }
  .hdr {
    max-width: 1120px; margin: 0 auto; padding: 16px 24px;
    display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
  }
  .brand { text-decoration: none; display: inline-flex; align-items: center; gap: 12px; color: var(--fox-navy); }
  .brand-emblem { width: 38px; height: 38px; flex-shrink: 0; }
  .brand-word { font-size: 23px; font-weight: 800; letter-spacing: -0.02em; text-transform: uppercase; color: var(--fox-navy); }
  nav { display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }
  nav a { text-decoration: none; color: var(--ink); font-size: 12px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; }
  nav a:hover { color: var(--fox-cobalt); }
  .hdr-right { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .sw { display: inline-flex; background: var(--gallery); border: 1px solid var(--border); border-radius: 999px; padding: 3px; }
  .sw a {
    text-decoration: none; color: var(--muted); font-size: 11px; font-weight: 700;
    padding: 5px 11px; border-radius: 999px;
  }
  .sw a.active { background: var(--fox-navy); color: #fff; }
  .btn-studio, .btn-gold {
    text-decoration: none; display: inline-block; border-radius: 999px; font-weight: 800;
    letter-spacing: 0.04em; text-transform: uppercase;
  }
  .btn-studio { background: var(--fox-cobalt); color: #fff; padding: 10px 20px; font-size: 12px; }
  .btn-gold {
    background: linear-gradient(135deg, #ffb703, #fb8500); color: #06112b;
    padding: 14px 28px; font-size: 13.5px; box-shadow: 0 12px 30px rgba(251, 133, 0, 0.36);
  }
  .banner {
    background: radial-gradient(circle at 80% 20%, #0d2b76 0%, #06112b 65%);
    color: #fff; padding: 64px 0 52px; border-bottom: 4px solid var(--sun-gold);
  }
  .kicker { display: inline-block; color: var(--sun-gold); font-size: 11.5px; font-weight: 800; letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 10px; }
  .banner h1 {
    font-family: "Bebas Neue", "Noto Sans Devanagari", sans-serif;
    font-size: clamp(40px, 6vw, 72px); line-height: 0.98; margin-bottom: 14px;
  }
  .banner p { max-width: 760px; color: #dbeafe; font-size: 16px; }
  .pledge {
    display: inline-block; margin-top: 18px; background: rgba(255,183,3,0.18);
    border: 1px solid rgba(255,183,3,0.8); color: #ffe082; font-size: 12px; font-weight: 800;
    letter-spacing: 0.04em; padding: 8px 16px; border-radius: 999px;
  }
  .section { padding: 48px 0; }
  .section h2 {
    font-family: "Bebas Neue", "Noto Sans Devanagari", sans-serif;
    font-size: clamp(32px, 4vw, 48px); color: var(--fox-navy); margin-bottom: 14px;
  }
  .section ul, .section ol { padding-left: 20px; display: grid; gap: 8px; color: #374151; }
  .faq-item { background: var(--gallery); border: 1px solid var(--border); border-radius: 16px; padding: 16px 18px; margin-bottom: 12px; }
  .faq-item h3 { font-size: 16px; color: var(--fox-navy); margin-bottom: 6px; }
  .cta-row { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 18px; }
  .buddy-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; }
  .buddy-links a {
    text-decoration: none; background: #fff; border: 1.5px solid var(--border); color: var(--fox-navy);
    padding: 9px 16px; border-radius: 999px; font-size: 12.5px; font-weight: 800;
  }
  .buddy-links a:hover, .buddy-links a[aria-current="page"] { background: var(--fox-navy); color: #fff; border-color: var(--fox-navy); }
  footer { background: var(--fox-navy); color: #cbd5e1; padding: 36px 0 48px; border-top: 4px solid var(--sun-gold); }
  .ft-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px 16px; margin-bottom: 16px; }
  .ft-links a { color: #dbeafe; text-decoration: none; font-size: 12px; font-weight: 700; }
  .ft-note { text-align: center; font-size: 13px; }
  @media (max-width: 860px) { nav { display: none; } .banner { padding: 48px 0 40px; } }
  `;
}

function brandMark() {
  return `<svg class="brand-emblem" viewBox="0 0 64 64" fill="none" aria-hidden="true">
    <circle cx="32" cy="32" r="29" fill="#0047CC"/>
    <path d="M18 39C21 28 28 22 39 22C34 29 33 36 37 45C29 45 22 43 18 39Z" fill="#FFF"/>
    <circle cx="43" cy="21" r="7" fill="#FFB703"/>
  </svg>`;
}

function langToggle(brand, path, lang) {
  if (!brand.hindi) return "";
  const enHref = path;
  const hiHref = `${path}?lang=hi`;
  return `<div class="sw">
    <a href="${enHref}" class="${lang === "en" ? "active" : ""}">EN</a>
    <a href="${hiHref}" class="${lang === "hi" ? "active" : ""}">हिन्दी</a>
  </div>`;
}

function buddyNav(brand, lang, currentPath) {
  return BUDDY_LINKS.map((item) => {
    const label = brand.hindi && lang === "hi" ? item.labelHi : item.labelEn;
    const current = item.path === currentPath ? ' aria-current="page"' : "";
    return `<a href="${item.path}"${current}>${escapeHtml(label)}</a>`;
  }).join("");
}

function pageGraph(brand, page, copy, canonical, lang) {
  const areaServed =
    brand.key === "ekpal"
      ? ["Delhi", "Noida", "Greater Noida", "Gurugram", "Faridabad", "Ghaziabad", "India"]
      : ["United States", "United Kingdom", "Canada", "Europe", "Australia", "United Arab Emirates", "Singapore", "Delhi NCR"];
  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Service",
        "@id": `${canonical}#service`,
        name: copy.h1,
        serviceType: page.labelEn,
        description: copy.description,
        provider: {
          "@type": "Organization",
          name: brand.name,
          url: brand.origin,
          email: brand.email,
        },
        areaServed,
        url: canonical,
        termsOfService: `${brand.origin}/`,
      },
      {
        "@type": "FAQPage",
        "@id": `${canonical}#faq`,
        mainEntity: copy.faqs.map(([q, a]) => ({
          "@type": "Question",
          name: q,
          acceptedAnswer: { "@type": "Answer", text: a },
        })),
      },
      {
        "@type": "WebPage",
        "@id": `${canonical}#webpage`,
        url: canonical,
        name: copy.title,
        description: copy.description,
        inLanguage: lang === "hi" ? "hi" : "en",
        speakable: {
          "@type": "SpeakableSpecification",
          cssSelector: ["h1", ".pledge", ".faq-item"],
        },
      },
    ],
  };
}

export function renderSeoPage(pathname, hostname, lang = "en") {
  const path = normalizePath(pathname);
  const page = pageByPath(path);
  if (!page) return null;
  const brand = resolveBrand(hostname);
  const useLang = brand.hindi && lang === "hi" ? "hi" : "en";
  const copy = localeCopy(page, brand, useLang);
  const canonical = pageUrl(brand, path, useLang);
  const whoTitle = useLang === "hi" ? "यह सेवा किसके लिए है" : "Who it's for";
  const whereTitle = useLang === "hi" ? "कहाँ और कैसे" : "Where & how";
  const howTitle = useLang === "hi" ? "यह कैसे काम करता है" : "How it works";
  const faqTitle = "FAQ";
  const linksTitle = useLang === "hi" ? "सभी बडी सेवाएँ" : "All Buddy Services";
  const bookLabel = useLang === "hi" ? "मुफ़्त कॉल बुक करें" : "Book a Free Call";
  const waLabel = useLang === "hi" ? "व्हाट्सऐप करें" : "WhatsApp Now";
  const htmlLang = useLang === "hi" ? "hi" : "en";

  return `<!DOCTYPE html>
<html lang="${htmlLang}">
<head>
  ${seoHead({
    brand,
    title: copy.title,
    description: copy.description,
    canonical,
    lang: useLang,
        graph: pageGraph(brand, page, copy, canonical, useLang),
    path,
  })}
  ${fontLinks()}
  <style>${sharedCss()}</style>
</head>
<body>
<header>
  <div class="hdr">
    <a href="/" class="brand">${brandMark()}<span class="brand-word">${brand.word}</span></a>
    <nav>
      <a href="/">Home</a>
      <a href="/#buddy-services">Buddy Services</a>
      <a href="/stories.html">Stories</a>
      <a href="/blog">${useLang === "hi" ? "ब्लॉग" : "Blog"}</a>
      <a href="/#book">Book Call</a>
    </nav>
    <div class="hdr-right">
      ${langToggle(brand, path, useLang)}
      <a href="/#book" class="btn-studio">${escapeHtml(bookLabel)}</a>
    </div>
  </div>
</header>
<section class="banner">
  <div class="shell">
    <span class="kicker">${escapeHtml(copy.kicker)}</span>
    <h1>${escapeHtml(copy.h1)}</h1>
    <p>${escapeHtml(copy.intro)}</p>
    <div class="pledge">${escapeHtml(PLEDGE)}</div>
  </div>
</section>
<main>
  <section class="section">
    <div class="shell">
      <h2>${whoTitle}</h2>
      <ul>${copy.who.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
    </div>
  </section>
  <section class="section" style="background:var(--gallery);">
    <div class="shell">
      <h2>${whereTitle}</h2>
      <ul>${copy.where.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
    </div>
  </section>
  <section class="section">
    <div class="shell">
      <h2>${howTitle}</h2>
      <ol>${copy.how.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ol>
      <div class="cta-row">
        <a href="/#book" class="btn-gold">${escapeHtml(bookLabel)}</a>
        <a href="${SEO_CONTENT.whatsappLink}" class="btn-studio" style="background:var(--wa);">${escapeHtml(waLabel)}</a>
      </div>
    </div>
  </section>
  <section class="section" style="background:var(--gallery);">
    <div class="shell">
      <h2>${faqTitle}</h2>
      ${copy.faqs
        .map(
          ([q, a]) => `<article class="faq-item"><h3>${escapeHtml(q)}</h3><p>${escapeHtml(a)}</p></article>`
        )
        .join("")}
    </div>
  </section>
  <section class="section">
    <div class="shell">
      <h2 style="text-align:center;">${linksTitle}</h2>
      <div class="buddy-links">${buddyNav(brand, useLang, path)}</div>
    </div>
  </section>
</main>
<footer>
  <div class="shell">
    <div class="ft-links">${buddyNav(brand, useLang, path)}</div>
    <div class="ft-note">© 2026 ${escapeHtml(brand.name)} · ${escapeHtml(PLEDGE)} · ${escapeHtml(brand.email)} · ${escapeHtml(SEO_CONTENT.whatsapp)}</div>
  </div>
</footer>
</body>
</html>`;
}

export function renderRobots(hostname) {
  const brand = resolveBrand(hostname);
  return `User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\nSitemap: ${brand.origin}/sitemap.xml\n`;
}

export function sitemapEntries(hostname) {
  const brand = resolveBrand(hostname);
  const entries = [];
  for (const path of ["/", "/stories.html", ...SEO_PATHS, "/blog"]) {
    entries.push({ path, lang: "en", loc: pageUrl(brand, path, "en") });
    if (brand.hindi) entries.push({ path, lang: "hi", loc: pageUrl(brand, path, "hi") });
  }
  for (const post of BLOG_CONTENT[brand.key].posts) {
    entries.push({ path: `/blog/${post.slug}`, lang: post.lang, loc: `${brand.origin}/blog/${post.slug}`, post });
  }
  return entries;
}

export function publicUrls(hostname) {
  return sitemapEntries(hostname).map((entry) => entry.loc);
}

export function renderSitemap(hostname) {
  const brand = resolveBrand(hostname);
  const body = sitemapEntries(hostname)
    .map((entry) => {
      const links = [];
      if (entry.post) {
        const enSlug = entry.post.lang === "en" ? entry.post.slug : entry.post.altSlug;
        const hiSlug = entry.post.lang === "hi" ? entry.post.slug : entry.post.altSlug;
        const enUrl = enSlug ? `${brand.origin}/blog/${enSlug}` : entry.loc;
        links.push(`    <xhtml:link rel="alternate" hreflang="en" href="${enUrl}" />`);
        if (brand.hindi && hiSlug) {
          links.push(`    <xhtml:link rel="alternate" hreflang="hi" href="${brand.origin}/blog/${hiSlug}" />`);
        }
        links.push(`    <xhtml:link rel="alternate" hreflang="x-default" href="${enUrl}" />`);
      } else {
        links.push(`    <xhtml:link rel="alternate" hreflang="en" href="${pageUrl(brand, entry.path, "en")}" />`);
        if (brand.hindi) {
          links.push(`    <xhtml:link rel="alternate" hreflang="hi" href="${pageUrl(brand, entry.path, "hi")}" />`);
        }
        links.push(`    <xhtml:link rel="alternate" hreflang="x-default" href="${pageUrl(brand, entry.path, "en")}" />`);
      }
      return `  <url>\n    <loc>${entry.loc}</loc>\n    <lastmod>${LASTMOD}</lastmod>\n    <changefreq>weekly</changefreq>\n${links.join("\n")}\n  </url>`;
    })
    .join("\n");
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${body}\n</urlset>\n`;
}

export function renderLlms(hostname) {
  const brand = resolveBrand(hostname);
  const links = SEO_CONTENT.pages
    .map((page) => `- [${page.labelEn}](${brand.origin}${page.path})`)
    .join("\n");
  if (brand.key === "ekpal") {
    return `# EkPal\n\n> ${PLEDGE}\n\nEkPal (ekpal.in) provides police-verified, strictly platonic companionship for India. In-person visits are Delhi NCR only: Delhi, Noida, Greater Noida, Gurugram, Faridabad, and Ghaziabad. Virtual companionship is available across India. Contact: hello@ekpal.in\n\n## Buddy services\n${links}\n`;
  }
  return `# KinlyPal\n\n> ${PLEDGE}\n\nKinlyPal (kinlypal.com) is 100% English and serves people abroad only, not India residents. Virtual companionship is available across the US, UK, Canada, Europe, Australia, UAE, and Singapore. In-person Delhi NCR companion bookings are available for people abroad who are visiting, or booking for parents, family, friends, or loved ones living in Delhi NCR. Contact: hello@kinlypal.com\n`;
}

function upsertTag(html, pattern, replacement) {
  if (pattern.test(html)) return html.replace(pattern, replacement);
  return html.replace("</head>", `${replacement}\n</head>`);
}

function replaceFirstH1(html, h1) {
  return html.replace(/<h1([^>]*)>[\s\S]*?<\/h1>/i, `<h1$1>${escapeHtml(h1)}</h1>`);
}

function injectCommonSeo(html, brand, copy, canonical, lang) {
  let out = html;
  out = upsertTag(out, /<title>[\s\S]*?<\/title>/i, `<title>${escapeHtml(copy.title)}</title>`);
  out = upsertTag(
    out,
    /<meta\s+name=["']description["'][^>]*>/i,
    `<meta name="description" content="${escapeHtml(copy.description)}" />`
  );
  const extras = `
  <link rel="canonical" href="${escapeHtml(canonical)}" />
  ${hreflangLinks(brand, canonical.endsWith("/stories.html") || canonical.includes("/stories.html") ? "/stories.html" : "/", null, null)}
  <meta name="google-site-verification" content="${GOOGLE_SITE_VERIFICATION[brand.key]}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="${escapeHtml(brand.name)}" />
  <meta property="og:title" content="${escapeHtml(copy.title)}" />
  <meta property="og:description" content="${escapeHtml(copy.description)}" />
  <meta property="og:url" content="${escapeHtml(canonical)}" />
  <meta property="og:image" content="${escapeHtml(ogImage(brand))}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${escapeHtml(copy.title)}" />
  <meta name="twitter:description" content="${escapeHtml(copy.description)}" />
  <meta name="twitter:image" content="${escapeHtml(ogImage(brand))}" />
  <script type="application/ld+json">${jsonLd({
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Organization",
        name: brand.name,
        url: brand.origin,
        email: brand.email,
      },
      {
        "@type": "WebPage",
        url: canonical,
        name: copy.title,
        description: copy.description,
        speakable: { "@type": "SpeakableSpecification", cssSelector: ["h1"] },
      },
    ],
  })}</script>`;
  if (!/rel=["']canonical["']/.test(out)) {
    out = out.replace("</head>", `${extras}\n</head>`);
  }
  out = out.replace(/hello@kinlypal\.com/g, brand.email);
  out = out.replace(/hello@ekpal\.in/g, brand.email);
  if (brand.key === "kinlypal") {
    out = out.replace(/<button[^>]*id=["']lang-hi["'][^>]*>[\s\S]*?<\/button>/gi, "");
    out = out.replace(/[\u0900-\u097F]/g, "");
  }
  return out;
}

export function injectHomepageSeo(html, hostname, lang = "en") {
  const brand = resolveBrand(hostname);
  const useLang = brand.hindi && lang === "hi" ? "hi" : "en";
  const copy = homeCopy(brand, useLang);
  let out = html.replace(/<html\b[^>]*>/i, `<html lang="${useLang}">`);
  out = injectCommonSeo(out, brand, copy, pageUrl(brand, "/", useLang), useLang);
  out = replaceFirstH1(out, copy.h1);
  return out.replace(
    'src="/images/hero-cinema.jpg"',
    'src="/images/real-listening.webp" width="1376" height="768" fetchpriority="high" decoding="async"'
  );
}

export function injectStoriesSeo(html, hostname, lang = "en") {
  const brand = resolveBrand(hostname);
  const useLang = brand.hindi && lang === "hi" ? "hi" : "en";
  const copy = storiesCopy(brand, useLang);
  let out = html.replace(/<html\b[^>]*>/i, `<html lang="${useLang}">`);
  out = injectCommonSeo(out, brand, copy, pageUrl(brand, "/stories.html", useLang), useLang);
  return replaceFirstH1(out, copy.h1);
}

export function htmlResponse(body, status = 200, contentType = "text/html; charset=utf-8") {
  return new Response(body, {
    status,
    headers: {
      "Content-Type": contentType,
      "Cache-Control": "no-store",
    },
  });
}

function renderBlog(pathname, hostname, lang = "en") {
  const path = normalizePath(pathname);
  if (path !== "/blog" && !path.startsWith("/blog/")) return null;
  const brand = resolveBrand(hostname);
  const pack = BLOG_CONTENT[brand.key];
  const useLang = brand.hindi && lang === "hi" ? "hi" : "en";
  const blogLabel = useLang === "hi" ? "ब्लॉग" : "Blog";
  if (path === "/blog") {
    const copy = useLang === "hi" && pack.index.hi ? pack.index.hi : pack.index.en;
    const canonical = pageUrl(brand, "/blog", useLang);
    const cards = pack.posts
      .filter((post) => post.lang === useLang)
      .map((post) => {
        const alt =
          brand.hindi && post.altSlug
            ? post.lang === "en"
              ? `<a class="hi-link" lang="hi" hreflang="hi" href="/blog/${post.altSlug}">हिंदी में पढ़ें</a>`
              : `<a class="hi-link" lang="en" hreflang="en" href="/blog/${post.altSlug}">Read in English</a>`
            : "";
        return `<article class="post-card" lang="${post.lang}"><div class="post-meta">${post.lang === "en" ? "December 29, 2026" : "२९ दिसंबर २०२६"} · ${escapeHtml(brand.name)}</div><h2><a href="/blog/${escapeHtml(post.slug)}">${escapeHtml(post.h1)}</a></h2><p>${escapeHtml(post.description)}</p><div class="post-links"><a class="read-link" href="/blog/${escapeHtml(post.slug)}">${post.lang === "en" ? "Read article →" : "लेख पढ़ें →"}</a>${alt}</div></article>`;
      })
      .join("");
    return `<!DOCTYPE html><html lang="${useLang}"><head>${seoHead({ brand, title: copy.title, description: copy.description, canonical, lang: useLang, path: "/blog", graph: { "@context": "https://schema.org", "@type": "Blog", name: copy.title, url: canonical } })} ${fontLinks()}<style>${sharedCss()}</style></head><body><header><div class="hdr"><a href="/" class="brand">${brandMark()}<span class="brand-word">${brand.word}</span></a><nav><a href="/">Home</a><a href="/blog">${blogLabel}</a></nav></div></header><section class="banner"><div class="shell"><h1>${escapeHtml(copy.h1)}</h1><p>${escapeHtml(copy.intro)}</p><div class="pledge">${escapeHtml(PLEDGE)}</div></div></section><main><section class="section"><div class="shell"><div class="post-list">${cards}</div></div></section></main></body></html>`;
  }
  const slug = path.slice("/blog/".length);
  const post = pack.posts.find((item) => item.slug === slug);
  if (!post) return null;
  const canonical = `${brand.origin}/blog/${post.slug}`;
  const enUrl = post.lang === "en" ? canonical : `${brand.origin}/blog/${post.altSlug}`;
  const hiUrl = post.lang === "hi" ? canonical : post.altSlug ? `${brand.origin}/blog/${post.altSlug}` : null;
  return `<!DOCTYPE html><html lang="${post.lang}"><head>${seoHead({ brand, title: post.title, description: post.description, canonical, lang: post.lang, path, graph: { "@context": "https://schema.org", "@type": "Article", headline: post.h1, url: canonical } }).replace(hreflangLinks(brand, path), hreflangLinks(brand, path, enUrl, hiUrl))} ${fontLinks()}<style>${sharedCss()}</style></head><body><header><div class="hdr"><a href="/" class="brand">${brandMark()}<span class="brand-word">${brand.word}</span></a><nav><a href="/blog">${blogLabel}</a></nav></div></header><section class="banner"><div class="shell"><h1>${escapeHtml(post.h1)}</h1><div class="pledge">${escapeHtml(PLEDGE)}</div></div></section><main><section class="section"><div class="shell"><div class="article">${post.html}</div></div></section></main></body></html>`;
}

export async function handlePublicSeo(request, env) {
  const url = new URL(request.url);
  const forwarded = (request.headers.get("X-Forwarded-Host") || "").split(",")[0].trim();
  const host = forwarded || request.headers.get("Host") || url.hostname;
  const path = normalizePath(url.pathname);
  const lang = url.searchParams.get("lang") === "hi" ? "hi" : "en";

  const wwwTarget = wwwRedirectLocation(host, `${url.pathname}${url.search}`);
  if (wwwTarget) return Response.redirect(wwwTarget, 301);

  if (path === "/vacation-buddy") {
    return Response.redirect(`${url.origin}/tour-and-vacation-buddy`, 301);
  }
  if (resolveBrand(host).key === "kinlypal" && path === "/blog/arrange-companion-elderly-parent-delhi-ncr-hindi") {
    return Response.redirect(`${resolveBrand(host).origin}/blog/arrange-companion-for-elderly-parent-delhi-ncr-while-living-abroad`, 301);
  }

  if (path === "/robots.txt") {
    return htmlResponse(renderRobots(host), 200, "text/plain; charset=utf-8");
  }
  if (path === "/sitemap.xml") {
    return htmlResponse(renderSitemap(host), 200, "application/xml; charset=utf-8");
  }
  if (path === "/llms.txt") {
    return htmlResponse(renderLlms(host), 200, "text/plain; charset=utf-8");
  }
  if (path === `/${INDEXNOW_KEY}.txt`) {
    return htmlResponse(`${INDEXNOW_KEY}\n`, 200, "text/plain; charset=utf-8");
  }

  const seoHtml = renderSeoPage(path, host, lang);
  if (seoHtml) return htmlResponse(seoHtml);

  const blogHtml = renderBlog(path, host, lang);
  if (blogHtml) return htmlResponse(blogHtml);
  if (path === "/blog" || path.startsWith("/blog/")) {
    return htmlResponse("Not Found", 404, "text/plain; charset=utf-8");
  }

  if (path === "/" || path === "/index.html") {
    const assetRes = await env.ASSETS.fetch(request);
    const html = await assetRes.text();
    return htmlResponse(injectHomepageSeo(html, host, lang));
  }
  if (path === "/stories.html" || path === "/stories") {
    const assetUrl = new URL("/stories.html", url.origin);
    const assetRes = await env.ASSETS.fetch(new Request(assetUrl, request));
    const html = await assetRes.text();
    return htmlResponse(injectStoriesSeo(html, host, lang));
  }

  return env.ASSETS.fetch(request);
}
