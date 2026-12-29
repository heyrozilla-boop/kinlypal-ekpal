"""Server-rendered Buddy SEO pages and brand injection for EkPal.in & KinlyPal.com."""

from __future__ import annotations

from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import json

BASE_DIR = Path(__file__).resolve().parent
SEO_CONTENT = json.loads((BASE_DIR / "seo-content.json").read_text(encoding="utf-8"))
BLOG_CONTENT = json.loads((BASE_DIR / "blog-content.json").read_text(encoding="utf-8"))
PLEDGE = SEO_CONTENT["pledge"]
SEO_PATHS = [page["path"] for page in SEO_CONTENT["pages"]]
INDEXNOW_KEY = "fab074c290f50798a742824f8d1f93ab"
LASTMOD = "2026-12-29"
APEX_HOSTS = {"ekpal.in", "kinlypal.com"}
GOOGLE_SITE_VERIFICATION = {
    "ekpal": "6ZXcphE8Y1KohIeParTqA7YEw5qQYOYkL_BZVeRTQwg",
    "kinlypal": "Cn0Sw-k3O_SxYaEy9PGARA4-QDZsLStSGuQlk3AAgDE",
}
FONT_CSS = (
    "https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;500;600;700;800"
    "&family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap"
)
KINLYPAL_HINDI_BLOG_REDIRECT = "/blog/arrange-companion-for-elderly-parent-delhi-ncr-while-living-abroad"


def resolve_brand(hostname: str) -> dict:
    host = (hostname or "").lower().split(":")[0]
    if "ekpal" in host:
        return {
            "key": "ekpal",
            "name": "EkPal",
            "word": "EKPAL",
            "domain": "ekpal.in",
            "origin": "https://ekpal.in",
            "email": "hello@ekpal.in",
            "hindi": True,
        }
    return {
        "key": "kinlypal",
        "name": "KinlyPal",
        "word": "KINLYPAL",
        "domain": "kinlypal.com",
        "origin": "https://kinlypal.com",
        "email": "hello@kinlypal.com",
        "hindi": False,
    }


def normalize_path(pathname: str) -> str:
    path = pathname or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path[:-1]
    return path or "/"


def _page_by_path(path: str):
    for page in SEO_CONTENT["pages"]:
        if page["path"] == path:
            return page
    return None


def _locale_copy(page: dict, brand: dict, lang: str) -> dict:
    pack = page["ekpal"] if brand["key"] == "ekpal" else page["kinlypal"]
    if brand["hindi"] and lang == "hi" and "hi" in pack:
        return pack["hi"]
    return pack["en"]


def _home_copy(brand: dict, lang: str) -> dict:
    pack = SEO_CONTENT["home"]["ekpal"] if brand["key"] == "ekpal" else SEO_CONTENT["home"]["kinlypal"]
    if brand["hindi"] and lang == "hi" and "hi" in pack:
        return pack["hi"]
    return pack["en"]


def _stories_copy(brand: dict, lang: str) -> dict:
    pack = SEO_CONTENT["stories"]["ekpal"] if brand["key"] == "ekpal" else SEO_CONTENT["stories"]["kinlypal"]
    if brand["hindi"] and lang == "hi" and "hi" in pack:
        return pack["hi"]
    return pack["en"]


def _json_ld(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")


def _buddy_nav(brand: dict, lang: str, current_path: str) -> str:
    links = []
    for page in SEO_CONTENT["pages"]:
        label = page["labelHi"] if brand["hindi"] and lang == "hi" else page["labelEn"]
        current = ' aria-current="page"' if page["path"] == current_path else ""
        links.append(f'<a href="{page["path"]}"{current}>{escape(label)}</a>')
    return "".join(links)


def _lang_toggle(brand: dict, path: str, lang: str) -> str:
    if not brand["hindi"]:
        return ""
    return (
        '<div class="sw">'
        f'<a href="{path}" class="{"active" if lang == "en" else ""}">EN</a>'
        f'<a href="{path}?lang=hi" class="{"active" if lang == "hi" else ""}">हिन्दी</a>'
        "</div>"
    )


def _shared_css() -> str:
    return """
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
  .sw a { text-decoration: none; color: var(--muted); font-size: 11px; font-weight: 700; padding: 5px 11px; border-radius: 999px; }
  .sw a.active { background: var(--fox-navy); color: #fff; }
  .btn-studio, .btn-gold { text-decoration: none; display: inline-block; border-radius: 999px; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; }
  .btn-studio { background: var(--fox-cobalt); color: #fff; padding: 10px 20px; font-size: 12px; }
  .btn-gold { background: linear-gradient(135deg, #ffb703, #fb8500); color: #06112b; padding: 14px 28px; font-size: 13.5px; box-shadow: 0 12px 30px rgba(251, 133, 0, 0.36); }
  .banner { background: radial-gradient(circle at 80% 20%, #0d2b76 0%, #06112b 65%); color: #fff; padding: 64px 0 52px; border-bottom: 4px solid var(--sun-gold); }
  .kicker { display: inline-block; color: var(--sun-gold); font-size: 11.5px; font-weight: 800; letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 10px; }
  .banner h1 { font-family: "Bebas Neue", "Noto Sans Devanagari", sans-serif; font-size: clamp(40px, 6vw, 72px); line-height: 0.98; margin-bottom: 14px; }
  .banner p { max-width: 760px; color: #dbeafe; font-size: 16px; }
  .pledge { display: inline-block; margin-top: 18px; background: rgba(255,183,3,0.18); border: 1px solid rgba(255,183,3,0.8); color: #ffe082; font-size: 12px; font-weight: 800; letter-spacing: 0.04em; padding: 8px 16px; border-radius: 999px; }
  .section { padding: 48px 0; }
  .section h2 { font-family: "Bebas Neue", "Noto Sans Devanagari", sans-serif; font-size: clamp(32px, 4vw, 48px); color: var(--fox-navy); margin-bottom: 14px; }
  .section ul, .section ol { padding-left: 20px; display: grid; gap: 8px; color: #374151; }
  .faq-item { background: var(--gallery); border: 1px solid var(--border); border-radius: 16px; padding: 16px 18px; margin-bottom: 12px; }
  .faq-item h3 { font-size: 16px; color: var(--fox-navy); margin-bottom: 6px; }
  .cta-row { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 18px; }
  .buddy-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; }
  .buddy-links a { text-decoration: none; background: #fff; border: 1.5px solid var(--border); color: var(--fox-navy); padding: 9px 16px; border-radius: 999px; font-size: 12.5px; font-weight: 800; }
  .buddy-links a:hover, .buddy-links a[aria-current="page"] { background: var(--fox-navy); color: #fff; border-color: var(--fox-navy); }
  footer { background: var(--fox-navy); color: #cbd5e1; padding: 36px 0 48px; border-top: 4px solid var(--sun-gold); }
  .ft-links { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px 16px; margin-bottom: 16px; }
  .ft-links a { color: #dbeafe; text-decoration: none; font-size: 12px; font-weight: 700; }
  .ft-note { text-align: center; font-size: 13px; }
  @media (max-width: 860px) { nav { display: none; } .banner { padding: 48px 0 40px; } }
  .blog-wrap { max-width: 820px; margin: 0 auto; }
  .post-list { display: grid; gap: 18px; }
  .post-card { background: #fff; border: 1px solid var(--border); border-radius: 18px; padding: 22px 24px; box-shadow: 0 6px 20px rgba(6,17,43,0.05); }
  .post-card h2 { font-family: "Montserrat", "Noto Sans Devanagari", sans-serif; font-size: 21px; line-height: 1.35; margin-bottom: 6px; }
  .post-card h2 a { color: var(--fox-navy); text-decoration: none; }
  .post-card h2 a:hover { color: var(--fox-cobalt); }
  .post-meta { color: var(--muted); font-size: 12.5px; font-weight: 700; letter-spacing: 0.04em; margin-bottom: 10px; }
  .post-card p { color: #374151; }
  .read-link { display: inline-block; margin-top: 12px; color: var(--fox-cobalt); font-weight: 800; font-size: 13px; text-decoration: none; }
  .article h2 { font-family: "Montserrat", "Noto Sans Devanagari", sans-serif; font-size: clamp(22px, 3vw, 28px); line-height: 1.3; margin: 34px 0 12px; color: var(--fox-navy); }
  .article p { margin: 0 0 14px; color: #1f2937; font-size: 16px; }
  .article ul, .article ol { padding-left: 22px; display: grid; gap: 8px; margin: 0 0 16px; color: #1f2937; }
  .article a { color: var(--fox-cobalt); }
  .article-pledge { background: var(--gallery); border-left: 4px solid var(--sun-gold); border-radius: 10px; padding: 12px 16px; font-weight: 700; color: var(--fox-navy); margin-bottom: 22px; }
  .crumb { font-size: 12.5px; font-weight: 700; margin-bottom: 12px; }
  .crumb a { color: #dbeafe; text-decoration: none; }
  .lang-option { display: inline-block; margin-top: 16px; padding: 8px 18px; border-radius: 999px; border: 1.5px solid var(--sun-gold); color: #ffe082; font-weight: 800; font-size: 13px; text-decoration: none; }
  .post-links { display: flex; gap: 18px; flex-wrap: wrap; align-items: center; margin-top: 12px; }
  .post-links .read-link { margin-top: 0; }
  .post-links .hi-link { color: var(--fox-navy); font-weight: 800; font-size: 13px; text-decoration: none; border: 1.5px solid var(--border); border-radius: 999px; padding: 5px 14px; }
"""


def render_seo_page(pathname: str, hostname: str, lang: str = "en") -> str | None:
    path = normalize_path(pathname)
    page = _page_by_path(path)
    if not page:
        return None
    brand = resolve_brand(hostname)
    use_lang = "hi" if brand["hindi"] and lang == "hi" else "en"
    copy = _locale_copy(page, brand, use_lang)
    canonical = page_url(brand, path, use_lang)
    who_title = "यह सेवा किसके लिए है" if use_lang == "hi" else "Who it's for"
    where_title = "कहाँ और कैसे" if use_lang == "hi" else "Where & how"
    how_title = "यह कैसे काम करता है" if use_lang == "hi" else "How it works"
    links_title = "सभी बडी सेवाएँ" if use_lang == "hi" else "All Buddy Services"
    book_label = "मुफ़्त कॉल बुक करें" if use_lang == "hi" else "Book a Free Call"
    wa_label = "व्हाट्सऐप करें" if use_lang == "hi" else "WhatsApp Now"
    area_served = (
        ["Delhi", "Noida", "Greater Noida", "Gurugram", "Faridabad", "Ghaziabad", "India"]
        if brand["key"] == "ekpal"
        else ["United States", "United Kingdom", "Canada", "Europe", "Australia", "United Arab Emirates", "Singapore", "Delhi NCR"]
    )
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": f"{canonical}#service",
                "name": copy["h1"],
                "serviceType": page["labelEn"],
                "description": copy["description"],
                "provider": {
                    "@type": "Organization",
                    "name": brand["name"],
                    "url": brand["origin"],
                    "email": brand["email"],
                },
                "areaServed": area_served,
                "url": canonical,
            },
            {
                "@type": "FAQPage",
                "@id": f"{canonical}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in copy["faqs"]
                ],
            },
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": copy["title"],
                "description": copy["description"],
                "inLanguage": use_lang,
                "speakable": {
                    "@type": "SpeakableSpecification",
                    "cssSelector": ["h1", ".pledge", ".faq-item"],
                },
            },
        ],
    }
    locale = "hi_IN" if use_lang == "hi" else "en_US"
    who = "".join(f"<li>{escape(item)}</li>" for item in copy["who"])
    where = "".join(f"<li>{escape(item)}</li>" for item in copy["where"])
    how = "".join(f"<li>{escape(item)}</li>" for item in copy["how"])
    faqs = "".join(
        f'<article class="faq-item"><h3>{escape(q)}</h3><p>{escape(a)}</p></article>'
        for q, a in copy["faqs"]
    )
    return f"""<!DOCTYPE html>
<html lang="{use_lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(copy["title"])}</title>
  <meta name="description" content="{escape(copy["description"])}" />
  <link rel="canonical" href="{escape(canonical)}" />
  {hreflang_links(brand, path)}
  {verification_tag(brand)}
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{escape(brand["name"])}" />
  <meta property="og:title" content="{escape(copy["title"])}" />
  <meta property="og:description" content="{escape(copy["description"])}" />
  <meta property="og:url" content="{escape(canonical)}" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:image" content="{escape(og_image(brand))}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{escape(copy["title"])}" />
  <meta name="twitter:description" content="{escape(copy["description"])}" />
  <meta name="twitter:image" content="{escape(og_image(brand))}" />
  <script type="application/ld+json">{_json_ld(graph)}</script>
  {font_links()}
  <style>{_shared_css()}</style>
</head>
<body>
<header>
  <div class="hdr">
    <a href="/" class="brand">
      <svg class="brand-emblem" viewBox="0 0 64 64" fill="none" aria-hidden="true">
        <circle cx="32" cy="32" r="29" fill="#0047CC"/>
        <path d="M18 39C21 28 28 22 39 22C34 29 33 36 37 45C29 45 22 43 18 39Z" fill="#FFF"/>
        <circle cx="43" cy="21" r="7" fill="#FFB703"/>
      </svg>
      <span class="brand-word">{brand["word"]}</span>
    </a>
    <nav>
      <a href="/">Home</a>
      <a href="/#buddy-services">Buddy Services</a>
      <a href="/stories.html">Stories</a>
      <a href="/blog">{"ब्लॉग" if use_lang == "hi" else "Blog"}</a>
      <a href="/#book">Book Call</a>
    </nav>
    <div class="hdr-right">
      {_lang_toggle(brand, path, use_lang)}
      <a href="/#book" class="btn-studio">{escape(book_label)}</a>
    </div>
  </div>
</header>
<section class="banner">
  <div class="shell">
    <span class="kicker">{escape(copy["kicker"])}</span>
    <h1>{escape(copy["h1"])}</h1>
    <p>{escape(copy["intro"])}</p>
    <div class="pledge">{escape(PLEDGE)}</div>
  </div>
</section>
<main>
  <section class="section"><div class="shell"><h2>{who_title}</h2><ul>{who}</ul></div></section>
  <section class="section" style="background:var(--gallery);"><div class="shell"><h2>{where_title}</h2><ul>{where}</ul></div></section>
  <section class="section"><div class="shell"><h2>{how_title}</h2><ol>{how}</ol>
    <div class="cta-row">
      <a href="/#book" class="btn-gold">{escape(book_label)}</a>
      <a href="{SEO_CONTENT["whatsappLink"]}" class="btn-studio" style="background:var(--wa);">{escape(wa_label)}</a>
    </div>
  </div></section>
  <section class="section" style="background:var(--gallery);"><div class="shell"><h2>FAQ</h2>{faqs}</div></section>
  <section class="section"><div class="shell"><h2 style="text-align:center;">{links_title}</h2><div class="buddy-links">{_buddy_nav(brand, use_lang, path)}</div></div></section>
</main>
<footer>
  <div class="shell">
    <div class="ft-links">{_buddy_nav(brand, use_lang, path)}</div>
    <div class="ft-note">© 2026 {escape(brand["name"])} · {escape(PLEDGE)} · {escape(brand["email"])} · {escape(SEO_CONTENT["whatsapp"])}</div>
  </div>
</footer>
</body>
</html>"""


def render_robots(hostname: str) -> str:
    brand = resolve_brand(hostname)
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin\n"
        "Disallow: /api/\n"
        f"Sitemap: {brand['origin']}/sitemap.xml\n"
    )


def sitemap_entries(hostname: str) -> list[dict]:
    brand = resolve_brand(hostname)
    entries = []
    paths = ["/", "/stories.html", *SEO_PATHS, "/blog"]
    for path in paths:
        entries.append({"path": path, "lang": "en", "loc": page_url(brand, path, "en")})
        if brand["hindi"]:
            entries.append({"path": path, "lang": "hi", "loc": page_url(brand, path, "hi")})
    blog = BLOG_CONTENT[brand["key"]]
    for post in blog["posts"]:
        loc = f"{brand['origin']}/blog/{post['slug']}"
        entries.append({"path": f"/blog/{post['slug']}", "lang": post["lang"], "loc": loc, "post": post})
    return entries


def render_sitemap(hostname: str) -> str:
    brand = resolve_brand(hostname)
    chunks = []
    for entry in sitemap_entries(hostname):
        links = []
        post = entry.get("post")
        if post:
            en_slug = post["slug"] if post["lang"] == "en" else post.get("altSlug")
            hi_slug = post["slug"] if post["lang"] == "hi" else post.get("altSlug")
            en_url = f"{brand['origin']}/blog/{en_slug}" if en_slug else entry["loc"]
            links.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{en_url}" />')
            if brand["hindi"] and hi_slug:
                links.append(
                    f'    <xhtml:link rel="alternate" hreflang="hi" href="{brand["origin"]}/blog/{hi_slug}" />'
                )
            links.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{en_url}" />')
        else:
            links.append(
                f'    <xhtml:link rel="alternate" hreflang="en" href="{page_url(brand, entry["path"], "en")}" />'
            )
            if brand["hindi"]:
                links.append(
                    f'    <xhtml:link rel="alternate" hreflang="hi" href="{page_url(brand, entry["path"], "hi")}" />'
                )
            links.append(
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url(brand, entry["path"], "en")}" />'
            )
        chunks.append(
            "  <url>\n"
            f"    <loc>{entry['loc']}</loc>\n"
            f"    <lastmod>{LASTMOD}</lastmod>\n"
            "    <changefreq>weekly</changefreq>\n"
            + "\n".join(links)
            + "\n  </url>"
        )
    body = "\n".join(chunks)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        f"{body}\n</urlset>\n"
    )


def render_indexnow_key() -> str:
    return INDEXNOW_KEY + "\n"


def public_urls(hostname: str) -> list[str]:
    return [entry["loc"] for entry in sitemap_entries(hostname)]


def render_llms(hostname: str) -> str:
    brand = resolve_brand(hostname)
    links = "\n".join(
        f"- [{page['labelEn']}]({brand['origin']}{page['path']})" for page in SEO_CONTENT["pages"]
    )
    if brand["key"] == "ekpal":
        return (
            f"# EkPal\n\n> {PLEDGE}\n\n"
            "EkPal (ekpal.in) provides police-verified, strictly platonic companionship for India. "
            "In-person visits are Delhi NCR only: Delhi, Noida, Greater Noida, Gurugram, Faridabad, and Ghaziabad. "
            "Virtual companionship is available across India. Contact: hello@ekpal.in\n\n"
            f"## Buddy services\n{links}\n"
        )
    return (
        f"# KinlyPal\n\n> {PLEDGE}\n\n"
        "KinlyPal (kinlypal.com) is 100% English and serves people abroad only, not India residents. "
        "Virtual companionship is available across the US, UK, Canada, Europe, Australia, UAE, and Singapore. "
        "In-person Delhi NCR companion bookings are available for people abroad who are visiting, or booking for "
        "parents, family, friends, or loved ones living in Delhi NCR. Contact: hello@kinlypal.com\n\n"
        f"## Buddy services\n{links}\n"
    )


def _inject_common(html: str, brand: dict, copy: dict, canonical: str, lang: str = "en", path: str = "/") -> str:
    import re

    out = _set_html_lang(html, "hi" if brand["hindi"] and lang == "hi" else "en")
    out = _optimize_font_loading(out)
    out = re.sub(r"<title>[\s\S]*?</title>", f"<title>{escape(copy['title'])}</title>", out, count=1, flags=re.I)
    desc_tag = f'<meta name="description" content="{escape(copy["description"])}" />'
    if re.search(r'<meta\s+name=["\']description["\'][^>]*>', out, flags=re.I):
        out = re.sub(r'<meta\s+name=["\']description["\'][^>]*>', desc_tag, out, count=1, flags=re.I)
    else:
        out = out.replace("</head>", desc_tag + "\n</head>", 1)
    extras = f"""
  <link rel="canonical" href="{escape(canonical)}" />
  {hreflang_links(brand, path)}
  {verification_tag(brand)}
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{escape(brand["name"])}" />
  <meta property="og:title" content="{escape(copy["title"])}" />
  <meta property="og:description" content="{escape(copy["description"])}" />
  <meta property="og:url" content="{escape(canonical)}" />
  <meta property="og:image" content="{escape(og_image(brand))}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{escape(copy["title"])}" />
  <meta name="twitter:description" content="{escape(copy["description"])}" />
  <meta name="twitter:image" content="{escape(og_image(brand))}" />
  <script type="application/ld+json">{_json_ld({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "name": brand["name"], "url": brand["origin"], "email": brand["email"],
             "logo": og_image(brand)},
            {"@type": "WebPage", "url": canonical, "name": copy["title"], "description": copy["description"],
             "inLanguage": "hi" if brand["hindi"] and lang == "hi" else "en",
             "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1"]}},
        ],
    })}</script>"""
    if 'rel="canonical"' not in out and "rel='canonical'" not in out:
        out = out.replace("</head>", extras + "\n</head>", 1)
    out = out.replace("hello@kinlypal.com", brand["email"]).replace("hello@ekpal.in", brand["email"])
    if brand["key"] == "kinlypal":
        out = re.sub(r'<button[^>]*id=["\']lang-hi["\'][^>]*>[\s\S]*?</button>', "", out, flags=re.I)
        out = re.sub(r"[\u0900-\u097F]", "", out)
    return out


def _fill_h1(html: str, h1: str) -> str:
    import re

    return re.sub(r"<h1([^>]*)>[\s\S]*?</h1>", rf"<h1\1>{escape(h1)}</h1>", html, count=1, flags=re.I)


def inject_homepage_seo(html: str, hostname: str, lang: str = "en") -> str:
    brand = resolve_brand(hostname)
    use_lang = "hi" if brand["hindi"] and lang == "hi" else "en"
    copy = _home_copy(brand, use_lang)
    html = _fill_h1(_inject_common(html, brand, copy, page_url(brand, "/", use_lang), use_lang, "/"), copy["h1"])
    return html.replace(
        'src="/images/hero-cinema.jpg"',
        'src="/images/real-listening.webp" width="1376" height="768" fetchpriority="high" decoding="async"',
        1,
    )


def inject_stories_seo(html: str, hostname: str, lang: str = "en") -> str:
    brand = resolve_brand(hostname)
    use_lang = "hi" if brand["hindi"] and lang == "hi" else "en"
    copy = _stories_copy(brand, use_lang)
    return _fill_h1(
        _inject_common(html, brand, copy, page_url(brand, "/stories.html", use_lang), use_lang, "/stories.html"),
        copy["h1"],
    )


def inject_simple_page_seo(html: str, hostname: str, path: str, title: str, description: str) -> str:
    brand = resolve_brand(hostname)
    copy = {"title": title, "description": description, "h1": title}
    return _inject_common(html, brand, copy, f"{brand['origin']}{path}", "en", path)


def lang_from_query(query: str) -> str:
    values = parse_qs(query or "").get("lang", ["en"])
    return "hi" if values and values[0] == "hi" else "en"


def host_from_headers(headers) -> str:
    forwarded = (headers.get("X-Forwarded-Host") or "").split(",")[0].strip()
    host = forwarded or headers.get("Host", "kinlypal.com")
    return host.split(":")[0]


def www_redirect_location(hostname: str, path_with_query: str) -> str | None:
    host = (hostname or "").lower().split(":")[0]
    if host.startswith("www.") and host[4:] in APEX_HOSTS:
        suffix = path_with_query if path_with_query.startswith("/") else f"/{path_with_query}"
        return f"https://{host[4:]}{suffix}"
    return None


def page_url(brand: dict, path: str, lang: str = "en") -> str:
    origin = brand["origin"]
    if path == "/":
        base = f"{origin}/"
    else:
        base = f"{origin}{path}"
    if brand["hindi"] and lang == "hi":
        return f"{origin}/?lang=hi" if path == "/" else f"{base}?lang=hi"
    return base


def hreflang_links(brand: dict, path: str, en_url: str | None = None, hi_url: str | None = None) -> str:
    english = en_url or page_url(brand, path, "en")
    links = [f'<link rel="alternate" hreflang="en" href="{escape(english)}" />']
    if brand["hindi"]:
        hindi = hi_url or page_url(brand, path, "hi")
        links.append(f'<link rel="alternate" hreflang="hi" href="{escape(hindi)}" />')
    links.append(f'<link rel="alternate" hreflang="x-default" href="{escape(english)}" />')
    return "\n  ".join(links)


def font_links() -> str:
    return (
        '<link rel="preconnect" href="https://fonts.googleapis.com" />\n'
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
        f'  <link rel="preload" as="style" href="{FONT_CSS}" />\n'
        f'  <link href="{FONT_CSS}" rel="stylesheet" media="print" onload="this.media=\'all\'" />\n'
        f'  <noscript><link href="{FONT_CSS}" rel="stylesheet" /></noscript>'
    )


def verification_tag(brand: dict) -> str:
    token = GOOGLE_SITE_VERIFICATION[brand["key"]]
    return f'<meta name="google-site-verification" content="{token}" />'


def og_image(brand: dict) -> str:
    name = "og-ekpal.png" if brand["key"] == "ekpal" else "og-kinlypal.png"
    return f"{brand['origin']}/images/{name}"


def _set_html_lang(html: str, lang: str) -> str:
    import re

    return re.sub(r"<html\b[^>]*>", f'<html lang="{lang}">', html, count=1, flags=re.I)


def _optimize_font_loading(html: str) -> str:
    import re

    pattern = (
        r'<link rel="preconnect" href="https://fonts.googleapis.com" />\s*'
        r'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\s*'
        r'<link href="https://fonts.googleapis.com/css2\?[^"]+" rel="stylesheet" />'
    )
    if re.search(pattern, html):
        return re.sub(pattern, font_links(), html, count=1)
    return html


def _blog_pack(brand: dict) -> dict:
    return BLOG_CONTENT[brand["key"]]


def _blog_post(brand: dict, slug: str):
    for post in _blog_pack(brand)["posts"]:
        if post["slug"] == slug:
            return post
    return None


def blog_redirect(pathname: str, hostname: str) -> str | None:
    path = normalize_path(pathname)
    brand = resolve_brand(hostname)
    if brand["key"] == "kinlypal" and path == "/blog/arrange-companion-elderly-parent-delhi-ncr-hindi":
        return KINLYPAL_HINDI_BLOG_REDIRECT
    return None


def _blog_shell(brand: dict, lang: str, copy: dict, canonical: str, hreflang: str, body: str, graph: dict) -> str:
    locale = "hi_IN" if lang == "hi" else "en_US"
    blog_label = "ब्लॉग" if lang == "hi" else "Blog"
    book_label = "मुफ़्त कॉल बुक करें" if lang == "hi" else "Book a Free Call"
    home_label = "होम" if lang == "hi" else "Home"
    stories_label = "कहानियाँ" if lang == "hi" else "Stories"
    buddy_label = "बडी सेवाएँ" if lang == "hi" else "Buddy Services"
    toggle = ""
    if brand["hindi"]:
        en_href = canonical.split("?")[0].replace(brand["origin"], "") or "/"
        if "/blog/" in canonical:
            toggle = ""
        else:
            toggle = (
                '<div class="sw">'
                f'<a href="/blog" class="{"active" if lang == "en" else ""}">EN</a>'
                f'<a href="/blog?lang=hi" class="{"active" if lang == "hi" else ""}">हिन्दी</a>'
                "</div>"
            )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(copy["title"])}</title>
  <meta name="description" content="{escape(copy["description"])}" />
  <link rel="canonical" href="{escape(canonical)}" />
  {hreflang}
  {verification_tag(brand)}
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{escape(brand["name"])}" />
  <meta property="og:title" content="{escape(copy["title"])}" />
  <meta property="og:description" content="{escape(copy["description"])}" />
  <meta property="og:url" content="{escape(canonical)}" />
  <meta property="og:locale" content="{locale}" />
  <meta property="og:image" content="{escape(og_image(brand))}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{escape(copy["title"])}" />
  <meta name="twitter:description" content="{escape(copy["description"])}" />
  <meta name="twitter:image" content="{escape(og_image(brand))}" />
  <script type="application/ld+json">{_json_ld(graph)}</script>
  {font_links()}
  <style>{_shared_css()}</style>
</head>
<body>
<header>
  <div class="hdr">
    <a href="/" class="brand">
      <svg class="brand-emblem" viewBox="0 0 64 64" fill="none" aria-hidden="true">
        <circle cx="32" cy="32" r="29" fill="#0047CC"/>
        <path d="M18 39C21 28 28 22 39 22C34 29 33 36 37 45C29 45 22 43 18 39Z" fill="#FFF"/>
        <circle cx="43" cy="21" r="7" fill="#FFB703"/>
      </svg>
      <span class="brand-word">{brand["word"]}</span>
    </a>
    <nav>
      <a href="/">{home_label}</a>
      <a href="/#buddy-services">{buddy_label}</a>
      <a href="/stories.html">{stories_label}</a>
      <a href="/blog" aria-current="page">{blog_label}</a>
      <a href="/#book">{"कॉल बुक करें" if lang == "hi" else "Book Call"}</a>
    </nav>
    <div class="hdr-right">
      {toggle}
      <a href="/#book" class="btn-studio">{escape(book_label)}</a>
    </div>
  </div>
</header>
{body}
<footer>
  <div class="shell">
    <div class="ft-links">{_buddy_nav(brand, lang, "")}<a href="/blog">{blog_label}</a></div>
    <div class="ft-note">© 2026 {escape(brand["name"])} · {escape(PLEDGE)} · {escape(brand["email"])} · {escape(SEO_CONTENT["whatsapp"])}</div>
  </div>
</footer>
</body>
</html>"""


def render_blog(pathname: str, hostname: str, lang: str = "en") -> str | None:
    path = normalize_path(pathname)
    if path != "/blog" and not path.startswith("/blog/"):
        return None
    brand = resolve_brand(hostname)
    pack = _blog_pack(brand)
    use_lang = "hi" if brand["hindi"] and lang == "hi" else "en"
    if path == "/blog":
        copy = pack["index"]["hi"] if use_lang == "hi" and "hi" in pack["index"] else pack["index"]["en"]
        canonical = page_url(brand, "/blog", use_lang)
        cards = []
        for post in pack["posts"]:
            if use_lang == "hi" and post["lang"] != "hi":
                continue
            if use_lang == "en" and post["lang"] != "en":
                continue
            alt = ""
            if brand["hindi"] and post.get("altSlug"):
                if post["lang"] == "en":
                    alt = f'<a class="hi-link" lang="hi" hreflang="hi" href="/blog/{post["altSlug"]}">हिंदी में पढ़ें</a>'
                else:
                    alt = f'<a class="hi-link" lang="en" hreflang="en" href="/blog/{post["altSlug"]}">Read in English</a>'
            cards.append(
                '<article class="post-card" lang="{lang}"><div class="post-meta">{date} · {brand} · {lang_label}</div>'
                '<h2><a href="/blog/{slug}">{h1}</a></h2><p>{desc}</p>'
                '<div class="post-links"><a class="read-link" href="/blog/{slug}">{read}</a>{alt}</div></article>'.format(
                    lang=post["lang"],
                    date="December 29, 2026" if post["lang"] == "en" else "२९ दिसंबर २०२६",
                    brand=brand["name"] if post["lang"] == "en" else "एकपाल",
                    lang_label="English" if post["lang"] == "en" else "हिन्दी",
                    slug=escape(post["slug"]),
                    h1=escape(post["h1"]),
                    desc=escape(post["description"]),
                    read="Read article →" if post["lang"] == "en" else "लेख पढ़ें →",
                    alt=alt,
                )
            )
        body = (
            f'<section class="banner"><div class="shell"><span class="kicker">{escape(copy["kicker"])}</span>'
            f'<h1>{escape(copy["h1"])}</h1><p>{escape(copy["intro"])}</p>'
            f'<div class="pledge">{escape(PLEDGE)}</div></div></section>'
            f'<main><section class="section"><div class="shell"><div class="blog-wrap"><div class="post-list">{"".join(cards)}</div></div></div></section></main>'
        )
        graph = {
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "Organization", "name": brand["name"], "url": brand["origin"], "email": brand["email"], "logo": og_image(brand)},
                {
                    "@type": "Blog",
                    "@id": f"{brand['origin']}/blog#blog",
                    "url": canonical,
                    "name": copy["title"],
                    "description": copy["description"],
                    "inLanguage": use_lang,
                },
            ],
        }
        return _blog_shell(brand, use_lang, copy, canonical, hreflang_links(brand, "/blog"), body, graph)

    slug = path.split("/blog/", 1)[-1]
    post = _blog_post(brand, slug)
    if not post:
        return None
    post_lang = post["lang"] if brand["hindi"] else "en"
    canonical = f"{brand['origin']}/blog/{post['slug']}"
    en_url = canonical
    hi_url = None
    if post.get("altSlug"):
        if post["lang"] == "en":
            hi_url = f"{brand['origin']}/blog/{post['altSlug']}"
        else:
            en_url = f"{brand['origin']}/blog/{post['altSlug']}"
            hi_url = canonical
    toggle = ""
    lang_option = ""
    if brand["hindi"] and post.get("altSlug"):
        if post["lang"] == "en":
            toggle = (
                '<div class="sw">'
                f'<a href="/blog/{post["slug"]}" hreflang="en" class="active">EN</a>'
                f'<a href="/blog/{post["altSlug"]}" hreflang="hi" lang="hi">हिन्दी</a>'
                "</div>"
            )
            lang_option = f'<div><a class="lang-option" lang="hi" hreflang="hi" href="/blog/{post["altSlug"]}">हिंदी में पढ़ें</a></div>'
        else:
            toggle = (
                '<div class="sw">'
                f'<a href="/blog/{post["altSlug"]}" hreflang="en">EN</a>'
                f'<a href="/blog/{post["slug"]}" hreflang="hi" lang="hi" class="active">हिन्दी</a>'
                "</div>"
            )
            lang_option = f'<div><a class="lang-option" lang="en" hreflang="en" href="/blog/{post["altSlug"]}">Read in English</a></div>'
    related = "".join(f'<a href="{escape(href)}">{escape(label)}</a>' for href, label in post["related"])
    date_label = "December 29, 2026" if post_lang == "en" else "२९ दिसंबर २०२६"
    body = (
        f'<section class="banner"><div class="shell"><div class="crumb"><a href="/blog">← Blog</a></div>'
        f'<span class="kicker">{escape(post["kicker"])}</span><h1>{escape(post["h1"])}</h1>'
        f'<p>{date_label} · {escape(brand["name"] if post_lang == "en" else "एकपाल")}</p>'
        f'<div class="pledge">{escape(PLEDGE)}</div>{lang_option}</div></section>'
        f'<main><section class="section"><div class="shell"><div class="blog-wrap article">{post["html"]}</div></div></section>'
        f'<section class="section" style="background:var(--gallery);"><div class="shell"><h2 style="text-align:center;">'
        f'{"Related services" if post_lang == "en" else "संबंधित सेवाएँ"}</h2><div class="buddy-links">{related}</div></div></section></main>'
    )
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": f"{canonical}#article",
                "headline": post["h1"],
                "description": post["description"],
                "image": [og_image(brand)],
                "datePublished": post["datePublished"],
                "dateModified": post["dateModified"],
                "inLanguage": post_lang,
                "keywords": post["keywords"],
                "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
                "author": {"@type": "Organization", "name": brand["name"], "url": brand["origin"]},
                "publisher": {
                    "@type": "Organization",
                    "name": brand["name"],
                    "url": brand["origin"],
                    "logo": {"@type": "ImageObject", "url": og_image(brand)},
                },
            }
        ],
    }
    html = _blog_shell(
        brand,
        post_lang,
        post,
        canonical,
        hreflang_links(brand, path, en_url=en_url, hi_url=hi_url),
        body,
        graph,
    )
    if toggle:
        html = html.replace('<div class="hdr-right">', f'<div class="hdr-right">{toggle}', 1)
    return html

