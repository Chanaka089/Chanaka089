#!/usr/bin/env python3
"""
Generates every SVG in /assets for the GitHub profile README.

Edit the DATA section below (stats, projects, experience, clients...)
and run:   python3 scripts/build_svgs.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------- palette
BG = "#050607"
PANEL = "#0A0E0B"
LINE = "#1B241D"
GREEN = "#95BF47"
GREEN_D = "#5E8E3E"
LIME = "#D4F28B"
TEXT = "#F2F5EF"
MUTED = "#8C978E"
DIM = "#5A665D"

SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"

# ---------------------------------------------------------------- data
STATS = [
    ("8+", "YEARS", "Building on Shopify"),
    ("179+", "PROJECTS", "Shopify stores delivered"),
    ("91+", "SHOPIFY PLUS", "Enterprise builds"),
    ("98%", "CLIENTS", "Satisfaction rate"),
]

# Service cards (no client or employer names). Order = order in README.
# "platform" is shown bottom-right (typical timeline); "anchor" is the link on chanakalahiru.com/services
PROJECTS = [
    dict(slug="development", anchor="shopify-development", name="Shopify Store Builds",
         url="Online Store 2.0 · Metafields · Markets", cat="DEVELOPMENT", platform="4–10 weeks", accent=GREEN,
         desc=["End-to-end builds from UX to launch, with editable",
               "sections so your team runs the store without a dev."],
         pills=["Custom OS 2.0 theme", "30-day support"]),
    dict(slug="architecture", anchor="solutions-architecture", name="Solutions Architecture",
         url="ERP · PIM · OMS · 3PL · Metaobjects", cat="CONSULTING", platform="1–3 weeks", accent="#C9A0F2",
         desc=["Platform fit, system design and integration plans",
               "before a line of code is written."],
         pills=["Architecture doc", "Roadmap & estimates"]),
    dict(slug="plus", anchor="shopify-plus", name="Shopify Plus & Enterprise",
         url="Checkout · Flow · Launchpad · Markets", cat="ENTERPRISE", platform="3–8 weeks", accent="#D4F28B",
         desc=["High-volume architecture, expansion stores, checkout",
               "control and peak-event readiness."],
         pills=["91+ Plus builds", "Peak-event runbook"]),
    dict(slug="migration", anchor="store-migration", name="Store Migration",
         url="WooCommerce · Magento · BigCommerce · Wix", cat="REPLATFORM", platform="3–8 weeks", accent="#6FA8FF",
         desc=["Products, customers, orders and reviews moved over,",
               "with URL mapping and 301s to protect rankings."],
         pills=["Redirect map", "Delta sync cut-over"]),
    dict(slug="functions", anchor="custom-functions", name="Functions & Checkout",
         url="Rust · JavaScript · Checkout UI", cat="EXTENSIBILITY", platform="1–4 weeks", accent="#C9A0F2",
         desc=["Custom discount, validation, delivery and payment",
               "logic plus branded checkout extensions."],
         pills=["Discounts & bundles", "Scripts → Functions"]),
    dict(slug="apps", anchor="app-integration", name="Custom Apps & Integrations",
         url="Remix · Node.js · GraphQL · Webhooks", cat="APPS", platform="3–12 weeks", accent="#6FA8FF",
         desc=["Embedded public and private apps that connect",
               "Shopify to ERPs, 3PLs, CRMs and marketing tools."],
         pills=["200+ custom features", "49+ integrations"]),
    dict(slug="headless", anchor="headless-commerce", name="Headless & Hydrogen",
         url="Hydrogen · Next.js · Storefront API", cat="HEADLESS", platform="6–14 weeks", accent="#E86A5D",
         desc=["Fast, content-rich storefronts on the Storefront API",
               "with Sanity or Contentful, when a theme isn't enough."],
         pills=["Hydrogen", "Headless CMS"]),
    dict(slug="b2b", anchor="b2b-commerce", name="B2B & Wholesale",
         url="Companies · Price lists · Net terms", cat="B2B", platform="4–10 weeks", accent="#F4A259",
         desc=["Trade storefronts with catalogues, volume pricing,",
               "quick order and ERP inventory sync."],
         pills=["Price lists", "Quick order"]),
    dict(slug="speed", anchor="performance-optimization", name="Speed & Core Web Vitals",
         url="LCP · CLS · INP · Liquid profiling", cat="PERFORMANCE", platform="1–3 weeks", accent="#7FD1C7",
         desc=["Lean Liquid, script and app clean-up and image",
               "pipelines, measured against real field data."],
         pills=["97/100 PageSpeed", "65% faster pages"]),
    dict(slug="cro", anchor="conversion-optimization", name="Conversion Optimisation",
         url="UX audits · A/B tests · GA4", cat="CRO", platform="2–6 weeks", accent="#F4A259",
         desc=["Data-led product page, cart and checkout work that",
               "turns existing traffic into more revenue."],
         pills=["+42% avg conversion", "+38% repeat buyers"]),
]

EXPERIENCE = [
    ("2026 — NOW", True, "Senior Shopify Plus Full-Stack Developer", "Enterprise retailer · Australia",
     "Custom apps, Plus solutions for high-traffic sale events, checkout & Flow automations"),
    ("2026 — NOW", True, "Senior Shopify Plus Developer", "Product & app studio",
     "Node.js & React apps and headless commerce on Shopify Plus APIs"),
    ("2025 — NOW", True, "Senior Shopify Development Consultant", "E-commerce consultancy",
     "Multi-currency & multi-language stores, Storefront API integrations, modular app architecture"),
    ("2023 — NOW", True, "Shopify Developer & Team Lead", "Multi-brand e-commerce group · Australia",
     "Builds and rebuilds across a portfolio of stores; mentoring and leading the dev team"),
    ("2016 — 2023", False, "Senior Shopify Developer (Freelance)", "International clients",
     "Shopify builds, fixes and integrations for brands worldwide"),
]

SERVICES = [
    ("layout", "Theme Development", ["OS 2.0 themes, modular sections,", "merchant-friendly customiser"]),
    ("diamond", "Shopify Plus", ["Enterprise, B2B & Markets builds,", "Launchpad and Flow automations"]),
    ("grid", "Custom Apps", ["Remix / Node apps, Admin GraphQL", "and third-party integrations"]),
    ("braces", "Functions & Checkout", ["Discount, delivery & payment", "Functions, Checkout UI extensions"]),
    ("hex", "Headless Commerce", ["Hydrogen, Next.js and the", "Storefront API"]),
    ("bolt", "Speed & CRO", ["Core Web Vitals tuning and", "conversion-focused UX"]),
    ("swap", "Store Migration", ["Replatform to Shopify with", "SEO and data preserved"]),
    ("search", "E-commerce SEO", ["Technical SEO, structured data,", "GA4 and paid-search growth"]),
]

STACK = [
    ("SHOPIFY", GREEN, ["Liquid", "Online Store 2.0", "Shopify Plus", "Shopify Functions",
                        "Checkout UI Extensions", "Hydrogen", "Polaris", "Metafields & Metaobjects",
                        "Shopify Flow", "Shopify CLI"]),
    ("FRONTEND", "#6FA8FF", ["JavaScript", "TypeScript", "React", "Remix", "Next.js",
                             "Tailwind CSS", "SCSS", "Vite"]),
    ("BACKEND & APIS", "#7FD1C7", ["Node.js", "GraphQL Admin API", "Storefront API",
                                   "REST APIs", "Webhooks"]),
    ("TOOLING", "#C9A0F2", ["Git", "GitHub", "Theme Check", "Jest", "Webpack", "Storybook", "Vercel"]),
    ("GROWTH", "#F4A259", ["Klaviyo", "GA4", "Meta Pixel & CAPI", "Google Ads", "SEO", "CRO"]),
]

# Marquee: platforms integrated (tools, not clients)
CLIENTS = ["Shopify Flow", "Klaviyo", "Omnisend", "Attentive", "Gorgias", "Zendesk", "NetSuite",
           "ShipStation", "Shop Pay", "PayPal", "Klarna", "Google Analytics 4", "Meta CAPI",
           "TikTok", "Triple Whale", "Algolia", "Bloomreach", "Sanity", "Contentful"]

# ---------------------------------------------------------------- helpers
# Entrance animations hide content until they play, so they are used only in the
# header (always on screen first). Every other card is fully visible without animation.
ENTRANCE = (".up{opacity:0;animation:up .7s cubic-bezier(.2,.7,.2,1) forwards}"
            "@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}"
            ".fade{opacity:0;animation:fade .6s ease forwards}@keyframes fade{to{opacity:1}}")
REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important;transform:none!important}}"


def e(s):
    return escape(s, quote=True)


def svg(w, h, body, style="", defs="", title="", entrance=False):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{e(title)}">
<title>{e(title)}</title>
<defs>{defs}</defs>
<style>
text{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
{ENTRANCE if entrance else ""}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-out infinite}}
@keyframes pulse{{0%{{transform:scale(1);opacity:.75}}100%{{transform:scale(3.2);opacity:0}}}}
{style}
{REDUCED}
</style>
{body}
</svg>
'''


def frame(w, h, r=22, glow=None, gid="g"):
    """Rounded dark panel with optional corner glow."""
    out = f'<clipPath id="clip{gid}"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'
    g = ""
    if glow:
        cx, cy, rad, col, op = glow
        out += (f'<radialGradient id="glow{gid}" cx="50%" cy="50%" r="50%">'
                f'<stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
                f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
        g = f'<circle class="drift" cx="{cx}" cy="{cy}" r="{rad}" fill="url(#glow{gid})"/>'
    body = (f'<g clip-path="url(#clip{gid})"><rect width="{w}" height="{h}" fill="{BG}"/>{g}</g>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" stroke="{LINE}"/>')
    return out, body


def chip_w(label, size=14, pad=30):
    return round(len(label) * size * 0.59 + pad)


DRIFT = ".drift{animation:drift 14s ease-in-out infinite alternate}@keyframes drift{from{transform:translate(0,0)}to{transform:translate(70px,26px)}}"

# ---------------------------------------------------------------- header


def header():
    W, H = 1200, 440
    defs, frame_body = frame(W, H, 26, (230, 60, 420, GREEN, .30), "h")
    defs += (f'<radialGradient id="glow2" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GREEN_D}" stop-opacity=".35"/>'
             f'<stop offset="1" stop-color="{GREEN_D}" stop-opacity="0"/></radialGradient>'
             f'<pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" stroke="#FFFFFF" stroke-opacity=".045"/></pattern>'
             f'<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{LIME}"/></linearGradient>'
             f'<linearGradient id="fadeR" x1="0" x2="1"><stop offset=".45" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".9"/></linearGradient>')
    body = frame_body
    body += (f'<g clip-path="url(#cliph)"><rect width="{W}" height="{H}" fill="url(#grid)"/>'
             f'<circle class="drift2" cx="1080" cy="470" r="360" fill="url(#glow2)"/></g>')

    # pill
    body += (f'<g class="up" style="animation-delay:.05s"><rect x="64" y="62" width="284" height="34" rx="17" fill="{GREEN}" fill-opacity=".09" stroke="{GREEN}" stroke-opacity=".45"/>'
             f'<circle class="pulse" cx="86" cy="79" r="5" fill="{GREEN}"/><circle cx="86" cy="79" r="5" fill="{GREEN}"/>'
             f'<text x="102" y="84" font-size="13" font-weight="700" letter-spacing="2" fill="{GREEN}">OPEN FOR NEW PROJECTS</text></g>')
    body += f'<text class="up" style="animation-delay:.15s" x="62" y="176" font-size="68" font-weight="800" letter-spacing="-1.5" fill="url(#name)">Chanaka Lahiru</text>'
    body += f'<text class="up" style="animation-delay:.25s" x="64" y="222" font-size="25" font-weight="650" fill="{GREEN}">Senior Shopify Plus Developer</text>'
    body += f'<text class="up" style="animation-delay:.32s" x="64" y="256" font-size="17.5" fill="{MUTED}">Shopify Partner  ·  8+ years  ·  179+ stores shipped worldwide</text>'

    chips = [["Liquid & OS 2.0", "Shopify Functions"], ["Checkout Extensibility", "Hydrogen / Headless"]]
    y = 290
    for r, row in enumerate(chips):
        x = 64
        for c in row:
            w = chip_w(c, 14, 30)
            body += (f'<g class="up" style="animation-delay:{.42 + r*.08:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="32" rx="9" fill="#FFFFFF" fill-opacity=".04" stroke="#FFFFFF" stroke-opacity=".10"/>'
                     f'<text x="{x+15}" y="{y+21}" font-size="14" font-weight="500" fill="{TEXT}">{e(c)}</text></g>')
            x += w + 10
        y += 42
    # location
    body += (f'<g transform="translate(64 386)"><g class="up" style="animation-delay:.6s">'
             f'<path d="M7 0C3.1 0 0 3.1 0 7c0 5.2 7 12 7 12s7-6.8 7-12c0-3.9-3.1-7-7-7Zm0 9.6A2.6 2.6 0 1 1 7 4.4a2.6 2.6 0 0 1 0 5.2Z" fill="{DIM}"/>'
             f'<text x="24" y="14" font-size="15" fill="{MUTED}">Colombo, Sri Lanka  ·  Remote, worldwide (GMT+5:30)</text></g></g>')

    # code window
    X, Y, CW, CH = 668, 58, 470, 326
    body += (f'<g class="up" style="animation-delay:.2s">'
             f'<rect x="{X}" y="{Y}" width="{CW}" height="{CH}" rx="16" fill="#080C09" stroke="#22302A"/>'
             f'<path d="M{X} {Y+44}H{X+CW}" stroke="#1A231E"/>'
             f'<circle cx="{X+24}" cy="{Y+22}" r="6" fill="#FF5F57"/><circle cx="{X+44}" cy="{Y+22}" r="6" fill="#FEBC2E"/><circle cx="{X+64}" cy="{Y+22}" r="6" fill="#28C840"/>'
             f'<text class="mono" x="{X+CW/2}" y="{Y+27}" font-size="12.5" fill="{DIM}" text-anchor="middle">sections/about-me.liquid</text></g>')
    D, K, S, F, V, C = "#5F7266", GREEN, "#E9C46A", "#7FD1C7", TEXT, "#55625A"
    lines = [
        [(C, "{% # Hi, I'm Chanaka 👋 %}")],
        [],
        [(D, "{%- "), (K, "assign"), (V, " stack = "), (S, "'liquid,remix,graphql'"), (D, " -%}")],
        [(D, "{%- "), (K, "for"), (V, " store "), (K, "in"), (V, " clients"), (D, " -%}")],
        [(D, "  {{ "), (V, "store"), (D, " | "), (F, "speed"), (V, ": "), (S, "97"), (D, " | "), (F, "convert"), (D, " }}")],
        [(D, "{%- "), (K, "endfor"), (D, " -%}")],
        [],
        [(D, "{% "), (K, "render"), (S, " 'free-shop-analysis'"), (D, " %}")],
    ]
    ly = Y + 82
    for i, ln in enumerate(lines):
        if ln:
            spans = "".join(f'<tspan fill="{c}">{e(t)}</tspan>' for c, t in ln)
            body += (f'<text class="mono fade" style="animation-delay:{.6 + i*.22:.2f}s" x="{X+50}" y="{ly}" font-size="14.5" xml:space="preserve">{spans}</text>')
        body += f'<text class="mono fade" style="animation-delay:{.6 + i*.22:.2f}s" x="{X+22}" y="{ly}" font-size="12" fill="#344038">{i+1}</text>'
        ly += 28
    body += (f'<rect class="caret" x="{X+50}" y="{ly-17}" width="9" height="19" fill="{GREEN}"/>')
    style = (DRIFT + ".drift2{animation:drift 18s ease-in-out infinite alternate-reverse}"
             ".caret{opacity:0;animation:blink 1s steps(1) 2.6s infinite}@keyframes blink{0%{opacity:1}50%{opacity:0}}")
    return svg(W, H, body, style, defs, "Chanaka Lahiru — Senior Shopify Plus Developer", entrance=True)

# ---------------------------------------------------------------- stats


def stats():
    W, H = 1200, 176
    tw, gap = 285, 20
    defs = (f'<linearGradient id="num" x1="0" x2="1"><stop offset="0" stop-color="{TEXT}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>'
            f'<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{GREEN_D}"/><stop offset="1" stop-color="{LIME}"/></linearGradient>')
    body = ""
    for i, (num, lab, sub) in enumerate(STATS):
        x = i * (tw + gap)
        d = f"{.1 + i*.12:.2f}s"
        body += (f'<g class="up" style="animation-delay:{d}">'
                 f'<rect x="{x+.5}" y=".5" width="{tw-1}" height="{H-1}" rx="20" fill="{BG}" stroke="{LINE}"/>'
                 f'<text x="{x+26}" y="40" font-size="12" font-weight="700" letter-spacing="2.2" fill="{DIM}">{e(lab)}</text>'
                 f'<text x="{x+24}" y="104" font-size="58" font-weight="800" letter-spacing="-1.5" fill="url(#num)">{e(num)}</text>'
                 f'<text x="{x+26}" y="136" font-size="15.5" fill="{MUTED}">{e(sub)}</text>'
                 f'<rect x="{x+26}" y="152" width="{tw-52}" height="3" rx="1.5" fill="#FFFFFF" fill-opacity=".06"/>'
                 f'<rect class="grow" style="animation-delay:{.5 + i*.15:.2f}s" x="{x+26}" y="152" width="{tw-52}" height="3" rx="1.5" fill="url(#bar)"/></g>')
    style = ".grow{animation:glowbar 3.2s ease-in-out infinite}@keyframes glowbar{0%,100%{opacity:1}50%{opacity:.45}}"
    return svg(W, H, body, style, defs, "8+ years, 179+ Shopify projects, 91+ Shopify Plus builds, 98% client satisfaction")

# ---------------------------------------------------------------- project cards


def project(p, idx):
    W, H = 600, 300
    defs, body = frame(W, H, 22, (560, 20, 300, p["accent"], .26), "p")
    a = p["accent"]
    body += f'<text class="up" style="animation-delay:.05s" x="34" y="52" font-size="12" font-weight="700" letter-spacing="2" fill="{a}">{e(p["cat"])}</text>'
    # arrow
    body += (f'<g class="up" style="animation-delay:.1s"><circle cx="554" cy="48" r="20" fill="#FFFFFF" fill-opacity=".05" stroke="#FFFFFF" stroke-opacity=".12"/>'
             f'<path d="M548 54l12-12M550 42h10v10" stroke="{TEXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>')
    body += f'<text class="up" style="animation-delay:.15s" x="32" y="100" font-size="32" font-weight="800" letter-spacing="-.7" fill="{TEXT}">{e(p["name"])}</text>'
    body += f'<text class="mono up" style="animation-delay:.2s" x="34" y="128" font-size="14" fill="{DIM}">{e(p["url"])}</text>'
    for i, l in enumerate(p["desc"]):
        body += f'<text class="up" style="animation-delay:.25s" x="34" y="{170 + i*24}" font-size="16" fill="{MUTED}">{e(l)}</text>'
    x = 34
    for i, pill in enumerate(p["pills"]):
        w = chip_w(pill, 14, 28)
        body += (f'<g class="up" style="animation-delay:{.35 + i*.08:.2f}s"><rect x="{x}" y="232" width="{w}" height="34" rx="17" fill="{GREEN}" fill-opacity=".10" stroke="{GREEN}" stroke-opacity=".40"/>'
                 f'<text x="{x+w/2}" y="254" font-size="14" font-weight="650" fill="{LIME}" text-anchor="middle">{e(pill)}</text></g>')
        x += w + 10
    body += f'<text class="up" style="animation-delay:.45s" x="566" y="254" font-size="13.5" font-weight="600" fill="{DIM}" text-anchor="end">⏱ {e(p["platform"])}</text>'
    return svg(W, H, body, DRIFT, defs, f'{p["name"]} — {p["platform"]} — {p["url"]}')

# ---------------------------------------------------------------- experience


def experience():
    step = 92
    W, H = 1200, 70 + step * len(EXPERIENCE)
    defs, body = frame(W, H, 24, (1150, 0, 380, GREEN, .16), "x")
    lx = 232
    body += f'<path class="draw" d="M{lx} 56V{H-56}" stroke="{LINE}" stroke-width="2"/>'
    for i, (period, now, role, co, desc) in enumerate(EXPERIENCE):
        y = 70 + i * step
        d = f"{.1 + i*.12:.2f}s"
        col = GREEN if now else DIM
        body += f'<g class="up" style="animation-delay:{d}">'
        body += f'<text class="mono" x="{lx-30}" y="{y+6}" font-size="13" font-weight="600" letter-spacing="1" fill="{col}" text-anchor="end">{e(period)}</text>'
        if now:
            body += f'<circle class="pulse" cx="{lx}" cy="{y+1}" r="6" fill="{GREEN}"/>'
        body += f'<circle cx="{lx}" cy="{y+1}" r="6" fill="{BG}" stroke="{col}" stroke-width="3"/>'
        body += f'<text x="{lx+34}" y="{y+8}" font-size="21" font-weight="700" fill="{TEXT}">{e(role)}</text>'
        body += f'<text x="{lx+34}" y="{y+34}" font-size="15.5" font-weight="600" fill="{GREEN if now else MUTED}">{e(co)}</text>'
        body += f'<text x="{lx+34}" y="{y+58}" font-size="15" fill="{MUTED}">{e(desc)}</text></g>'
    return svg(W, H, body, DRIFT, defs, "Experience timeline")

# ---------------------------------------------------------------- services

ICONS = {
    "layout": '<rect x="3" y="4" width="22" height="20" rx="3"/><path d="M3 10h22M11 10v14"/>',
    "diamond": '<path d="M7 4h14l5 7-12 13L2 11z"/><path d="M2 11h24M11 4l3 20 3-20"/>',
    "grid": '<rect x="3" y="3" width="9" height="9" rx="2"/><rect x="16" y="3" width="9" height="9" rx="2"/><rect x="3" y="16" width="9" height="9" rx="2"/><rect x="16" y="16" width="9" height="9" rx="2"/>',
    "braces": '<path d="M10 4c-3 0-4 1-4 4v3c0 2-1 3-3 3 2 0 3 1 3 3v3c0 3 1 4 4 4M18 4c3 0 4 1 4 4v3c0 2 1 3 3 3-2 0-3 1-3 3v3c0 3-1 4-4 4"/>',
    "hex": '<path d="M14 2l11 6v12l-11 6-11-6V8z"/><path d="M14 14l11-6M14 14v12M14 14L3 8"/>',
    "bolt": '<path d="M16 2L5 16h8l-2 10 11-14h-8z"/>',
    "swap": '<path d="M4 9h18l-5-5M24 19H6l5 5"/>',
    "search": '<circle cx="12" cy="12" r="8"/><path d="M18 18l7 7"/>',
}


def services():
    cols, tw, th, gap = 4, 285, 176, 20
    rows = (len(SERVICES) + cols - 1) // cols
    W, H = 1200, rows * th + (rows - 1) * gap
    body = ""
    for i, (icon, title, desc) in enumerate(SERVICES):
        x = (i % cols) * (tw + gap)
        y = (i // cols) * (th + gap)
        d = f"{.05 + i*.07:.2f}s"
        body += (f'<g class="up" style="animation-delay:{d}">'
                 f'<rect x="{x+.5}" y="{y+.5}" width="{tw-1}" height="{th-1}" rx="20" fill="{BG}" stroke="{LINE}"/>'
                 f'<rect x="{x+24}" y="{y+24}" width="46" height="46" rx="13" fill="{GREEN}" fill-opacity=".10" stroke="{GREEN}" stroke-opacity=".35"/>'
                 f'<g transform="translate({x+33} {y+33})" stroke="{GREEN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none">{ICONS[icon]}</g>'
                 f'<text x="{x+24}" y="{y+102}" font-size="18.5" font-weight="700" fill="{TEXT}">{e(title)}</text>')
        for j, l in enumerate(desc):
            body += f'<text x="{x+24}" y="{y+128 + j*20}" font-size="13.5" fill="{MUTED}">{e(l)}</text>'
        body += '</g>'
    return svg(W, H, body, "", "", "Services: " + ", ".join(s[1] for s in SERVICES))

# ---------------------------------------------------------------- stack


def stack():
    W = 1200
    x0, maxx, rowh = 214, 1170, 46
    rows_out, y = "", 34
    for gi, (label, col, items) in enumerate(STACK):
        rows_out += f'<text class="up" style="animation-delay:{.05 + gi*.08:.2f}s" x="36" y="{y+21}" font-size="12" font-weight="700" letter-spacing="2" fill="{col}">{e(label)}</text>'
        x = x0
        for it in items:
            w = chip_w(it, 14, 40)
            if x + w > maxx:
                x, y = x0, y + rowh
            rows_out += (f'<g class="up" style="animation-delay:{.05 + gi*.08:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="32" rx="9" fill="#FFFFFF" fill-opacity=".035" stroke="#FFFFFF" stroke-opacity=".09"/>'
                         f'<circle cx="{x+16}" cy="{y+16}" r="4" fill="{col}"/>'
                         f'<text x="{x+28}" y="{y+21}" font-size="14" font-weight="500" fill="{TEXT}">{e(it)}</text></g>')
            x += w + 10
        y += rowh + 14
        if gi < len(STACK) - 1:
            rows_out += f'<path d="M36 {y-14}H1164" stroke="#FFFFFF" stroke-opacity=".05"/>'
    H = y + 14
    defs, frame_body = frame(W, H, 24, (80, H, 360, GREEN, .14), "s")
    return svg(W, H, frame_body + rows_out, DRIFT, defs, "Tech stack")

# ---------------------------------------------------------------- clients marquee


def clients():
    W, H, size, gap = 1200, 124, 21, 84
    # lay names out on estimated slots (centre-anchored, so font differences only shift spacing)
    slots, x = [], 0
    for n in CLIENTS:
        w = len(n) * size * 0.56
        slots.append((x + w / 2, n))
        x += w + gap
    L = round(x)
    defs = (f'<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".12" stop-color="{BG}" stop-opacity="0"/>'
            f'<stop offset=".88" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
            f'<clipPath id="cc"><rect width="{W}" height="{H}" rx="22"/></clipPath>')
    row = ""
    for off in (0, L):
        for cx, n in slots:
            row += f'<text x="{cx+off:.0f}" y="88" font-size="{size}" font-weight="650" fill="{TEXT}" fill-opacity=".85" text-anchor="middle">{e(n)}</text>'
    body = (f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{BG}"/>'
            f'<text x="600" y="38" font-size="12" font-weight="700" letter-spacing="3" fill="{DIM}" text-anchor="middle">49+ APPS &amp; PLATFORMS INTEGRATED</text>'
            f'<g class="marq">{row}</g>'
            f'<rect width="{W}" height="{H}" fill="url(#edge)"/></g>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" stroke="{LINE}"/>')
    style = f".marq{{animation:marq 60s linear infinite}}@keyframes marq{{from{{transform:translateX(0)}}to{{transform:translateX(-{L}px)}}}}"
    return svg(W, H, body, style, defs, "Integrations: " + ", ".join(CLIENTS))

# ---------------------------------------------------------------- CTA


def cta():
    W, H = 1200, 250
    defs, body = frame(W, H, 26, (600, 250, 520, GREEN, .28), "c")
    defs += f'<linearGradient id="btn" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{LIME}"/></linearGradient>'
    body += f'<text class="up" style="animation-delay:.05s" x="600" y="64" font-size="12.5" font-weight="700" letter-spacing="3" fill="{GREEN}" text-anchor="middle">FREE SHOP ANALYSIS</text>'
    body += f'<text class="up" style="animation-delay:.12s" x="600" y="112" font-size="40" font-weight="800" letter-spacing="-1" fill="{TEXT}" text-anchor="middle">Have a Shopify project in mind?</text>'
    body += f'<text class="up" style="animation-delay:.2s" x="600" y="146" font-size="17" fill="{MUTED}" text-anchor="middle">Send me your store — you get a Loom walkthrough of quick wins within 48 hours. No strings attached.</text>'
    bw = 300
    body += (f'<g class="up" style="animation-delay:.3s"><rect class="shine" x="{600-bw/2}" y="172" width="{bw}" height="50" rx="25" fill="url(#btn)"/>'
             f'<text x="600" y="203" font-size="16.5" font-weight="750" fill="{BG}" text-anchor="middle">hello@chanakalahiru.com  →</text></g>')
    style = DRIFT + ".shine{animation:shine 2.8s ease-in-out 1.2s infinite}@keyframes shine{0%,100%{opacity:1}50%{opacity:.82}}"
    return svg(W, H, body, style, defs, "Have a Shopify project in mind? Free shop analysis — hello@chanakalahiru.com")


# ---------------------------------------------------------------- how I work

PROCESS = [
    ("Discovery", "Goals, audit & KPIs", ["Store & code audit", "Goals and KPIs agreed", "Free Loom walkthrough"]),
    ("Planning", "Roadmap & estimate", ["Architecture plan", "Fixed scope, time, price", "Clear milestones"]),
    ("Design", "UX built to convert", ["Wireframes & UI", "Mobile-first flows", "Brand-matched sections"]),
    ("Development", "Clean, versioned build", ["Git-based workflow", "Preview themes to review", "QA & Core Web Vitals"]),
    ("Launch & Care", "Go live, then grow", ["Cut-over checklist", "Training & docs", "30-day launch support"]),
]

PROMISES = ["Reply within 24 hours", "Weekly progress updates", "Preview before publish",
            "Git-versioned code", "Docs & handover"]

ENGAGE = [
    ("Fixed-scope project", "Scope, timeline and price", "New stores · migrations · apps", GREEN,
     "agreed upfront."),
    ("Monthly care plan", "Senior dev hours each month for fixes,", "Ongoing improvements", "#7FD1C7",
     "features and monitoring."),
    ("Dedicated developer", "Part- or full-time, inside your tools", "Agencies · in-house teams", "#6FA8FF",
     "and stand-ups."),
    ("Architecture & consulting", "Audits, solution design, code reviews", "Enterprise · re-platforms", "#C9A0F2",
     "and technical leadership."),
]


def process():
    W, H = 1200, 470
    defs, body = frame(W, H, 26, (600, 0, 520, GREEN, .16), "w")
    defs += (f'<linearGradient id="track" gradientUnits="userSpaceOnUse" x1="136" x2="1064" y1="0" y2="0"><stop offset="0" stop-color="{GREEN_D}"/>'
             f'<stop offset="1" stop-color="{LIME}"/></linearGradient>')
    body += f'<text x="48" y="58" font-size="12.5" font-weight="700" letter-spacing="3" fill="{GREEN}">THE PROCESS</text>'
    body += f'<text x="48" y="94" font-size="28" font-weight="800" letter-spacing="-.6" fill="{TEXT}">From first call to a store that keeps growing</text>'
    n, x0, x1, ly = len(PROCESS), 136, 1064, 150
    step = (x1 - x0) / (n - 1)
    body += f'<path d="M{x0} {ly}H{x1}" stroke="#FFFFFF" stroke-opacity=".08" stroke-width="3" stroke-linecap="round"/>'
    body += f'<path class="track" d="M{x0} {ly}H{x1}" stroke="url(#track)" stroke-width="3" stroke-linecap="round"/>'
    body += f'<circle class="runner" cx="{x0}" cy="{ly}" r="6" fill="{LIME}"/>'
    for i, (title, sub, items) in enumerate(PROCESS):
        cx = x0 + i * step
        body += (f'<circle cx="{cx}" cy="{ly}" r="24" fill="{BG}" stroke="{GREEN}" stroke-width="2"/>'
                 f'<text class="mono" x="{cx}" y="{ly+5}" font-size="14" font-weight="700" fill="{LIME}" text-anchor="middle">0{i+1}</text>')
        cw = 218
        bx = cx - cw / 2
        body += (f'<rect x="{bx}" y="{ly+46}" width="{cw}" height="170" rx="16" fill="#FFFFFF" fill-opacity=".03" stroke="#FFFFFF" stroke-opacity=".08"/>'
                 f'<text x="{cx}" y="{ly+80}" font-size="18" font-weight="750" fill="{TEXT}" text-anchor="middle">{e(title)}</text>'
                 f'<text x="{cx}" y="{ly+102}" font-size="13" fill="{GREEN}" text-anchor="middle">{e(sub)}</text>')
        for j, it in enumerate(items):
            yy = ly + 136 + j * 26
            body += (f'<path d="M{bx+20} {yy-4}l4 4 8-8" stroke="{GREEN}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<text x="{bx+40}" y="{yy}" font-size="13" fill="{MUTED}">{e(it)}</text>')
    # promises row
    y = 412
    total = sum(chip_w(t, 13.5, 40) for t in PROMISES) + 10 * (len(PROMISES) - 1)
    x = (W - total) / 2
    for t in PROMISES:
        w = chip_w(t, 13.5, 40)
        body += (f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="16" fill="{GREEN}" fill-opacity=".07" stroke="{GREEN}" stroke-opacity=".3"/>'
                 f'<circle cx="{x+17}" cy="{y+16}" r="3.5" fill="{GREEN}"/>'
                 f'<text x="{x+28}" y="{y+21}" font-size="13.5" font-weight="550" fill="{TEXT}">{e(t)}</text>')
        x += w + 10
    style = (DRIFT +
             f".track{{stroke-dasharray:{x1-x0};stroke-dashoffset:{x1-x0};animation:draw 2.4s cubic-bezier(.4,0,.2,1) .3s forwards}}"
             "@keyframes draw{to{stroke-dashoffset:0}}"
             f".runner{{animation:run 4.5s cubic-bezier(.45,0,.55,1) infinite}}"
             f"@keyframes run{{0%{{transform:translateX(0);opacity:0}}8%{{opacity:1}}92%{{opacity:1}}100%{{transform:translateX({x1-x0}px);opacity:0}}}}")
    return svg(W, H, body, style, defs, "Process: " + " → ".join(p[0] for p in PROCESS))


def engagement():
    W, H, gap = 1200, 196, 20
    tw = (W - 3 * gap) / 4
    body = ""
    for i, item in enumerate(ENGAGE):
        title, l1, best, col = item[:4]
        l2 = item[4] if len(item) > 4 else ""
        x = i * (tw + gap)
        body += (f'<rect x="{x+.5}" y=".5" width="{tw-1}" height="{H-1}" rx="20" fill="{BG}" stroke="{LINE}"/>'
                 f'<rect x="{x+54}" y="37" width="28" height="3" rx="1.5" fill="{col}"/>'
                 f'<text class="mono" x="{x+24}" y="44" font-size="12" font-weight="700" fill="{col}">0{i+1}</text>'
                 f'<text x="{x+24}" y="76" font-size="18" font-weight="750" fill="{TEXT}">{e(title)}</text>'
                 f'<text x="{x+24}" y="104" font-size="13.5" fill="{MUTED}">{e(l1)}</text>'
                 f'<text x="{x+24}" y="124" font-size="13.5" fill="{MUTED}">{e(l2)}</text>'
                 f'<text x="{x+24}" y="160" font-size="11" font-weight="700" letter-spacing="1.8" fill="{DIM}">BEST FOR</text>'
                 f'<text x="{x+24}" y="180" font-size="13.5" font-weight="600" fill="{col}">{e(best)}</text>')
    return svg(W, H, body, "", "", "Engagement models: " + ", ".join(e_[0] for e_ in ENGAGE))


# ---------------------------------------------------------------- write
files = {
    "header.svg": header(),
    "stats.svg": stats(),
    "experience.svg": experience(),
    "stack.svg": stack(),
    "integrations.svg": clients(),
    "cta.svg": cta(),
    "process.svg": process(),
    "engagement.svg": engagement(),
}
for i, p in enumerate(PROJECTS):
    files[f"card-{p['slug']}.svg"] = project(p, i)

for name, content in files.items():
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)
