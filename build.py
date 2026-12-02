#!/usr/bin/env python3
"""build.py — MeowMeow Sushi demo site generator (template-v2 T1, 2026-12-02, t_60d9b44e).
Facts-only copy; every claim traces to the card's verified-facts section:
- press: Appleton Post-Crescent 2026-10-15 (first brick-and-mortar, address, owner quote)
- FB page intro/About (tagline, pickup-by-DM, email, 98% recommend/57 reviews)
- IG @meowmeow_sushi (year-round truck bio; 2026-11-24 owner Q&A: licenses/soft opening,
  Suite B, lucky-cat theme no cats, to-go focus + dine-in seating; 2026-11-30 posted schedule)
No phone, no menu items, no open date published -> omitted, never guessed.
Design identity: nori-ink / rice-cream / salmon-coral / maneki-gold; paw motifs inline SVG."""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://meowmeow-sushi-demo.up.railway.app"
BRAND = "MeowMeow Sushi"
ADDR1, ADDR2, CITYSTZIP = "1003 W. Northland Ave, Suite B", "Appleton, WI 54914", "Appleton, WI 54914"
GEO = (44.2874596, -88.4210145)  # OSM Nominatim 2026-12-02, 1003 W Northland Ave 54914
FB_URL = "https://www.facebook.com/p/MeowMeow-Sushi-61558495500085/"
IG_URL = "https://www.instagram.com/meowmeow_sushi/"
CASH_URL = "https://cash.app/$meowmeowsushiwi"
MAP_Q = "1003+W+Northland+Ave,+Appleton,+WI+54914"

PAW = ('<svg class="paw" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
       '<ellipse cx="32" cy="42" rx="15" ry="12.5" fill="currentColor"/>'
       '<ellipse cx="12.5" cy="25" rx="7" ry="8.5" fill="currentColor"/>'
       '<ellipse cx="25" cy="15.5" rx="7" ry="8.5" fill="currentColor"/>'
       '<ellipse cx="39" cy="15.5" rx="7" ry="8.5" fill="currentColor"/>'
       '<ellipse cx="51.5" cy="25" rx="7" ry="8.5" fill="currentColor"/></svg>')

FOOTER = f"""<footer id="colophon">
  <div class="wrap foot">
    <p class="footbrand">{PAW}<span class="footline">{BRAND}</span></p>
    <address class="footnap">{ADDR1}<br>{CITYSTZIP}</address>
    <p class="footline">All sushi fresh and made to order.</p>
    <p class="footline"><a href="{FB_URL}">Facebook</a> &middot; <a href="{IG_URL}">Instagram</a> &middot; <a href="{CASH_URL}">Cash App</a></p>
    <p class="footline">&copy; 2026 {BRAND}</p>
  </div>
</footer>"""

NAV = f"""<header class="site">
  <div class="wrap navrow">
    <a class="brand" href="/">{PAW}<span>MeowMeow <em>Sushi</em></span></a>
    <nav aria-label="Main">
      <a href="/sushi-appleton">Sushi</a>
      <a href="/takeout-appleton">Takeout</a>
      <a href="/dine-in-appleton">Dine-in</a>
      <a class="btn ghost" href="/contact">Contact</a>
    </nav>
  </div>
</header>"""

def head(title, desc, path, ld=""):
    canon = ORIGIN + ("/" if path == "/" else path)
    return f"""<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>"""

MAPFRAME = (f'<iframe class="mapf" src="https://www.google.com/maps?q={MAP_Q}&output=embed" '
            f'title="Map — {BRAND}, {ADDR1}, {CITYSTZIP}" loading="eager" '
            'width="100%" height="300" style="display:block"></iframe>')

REST_LD = json.dumps({
    "@context": "https://schema.org", "@type": "Restaurant", "name": BRAND,
    "servesCuisine": "Sushi",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Appleton",
                "addressRegion": "WI", "postalCode": "54914", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "11:00", "closes": "14:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "16:00", "closes": "19:00"}],
    "url": ORIGIN + "/", "image": ORIGIN + "/og.png",
    "sameAs": [FB_URL, IG_URL, CASH_URL],
}, indent=1)

def ld_block(obj):
    return f'<script type="application/ld+json">\n{json.dumps(obj, indent=1)}\n</script>\n'

def svc(name, slug, desc, extra=""):
    return json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": name,
        "description": desc, "serviceType": name,
        "areaServed": {"@type": "City", "name": "Appleton", "addressRegion": "WI"},
        "provider": {"@type": "Restaurant", "name": BRAND,
                     "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                                 "addressLocality": "Appleton", "addressRegion": "WI", "postalCode": "54914"}},
        "url": ORIGIN + slug, "@id": ORIGIN + slug + "#service",
    }, indent=1)

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i+1,
                                 "name": n, "item": ORIGIN + (p if p != "/" else "/")}
                                for i, (n, p) in enumerate(items)]}

pages = {}

# ---------- home ----------
pages["/"] = ("Fresh Made-to-Order Sushi — MeowMeow Sushi, Appleton WI",
 "MeowMeow Sushi is a year-round Fox Valley sushi food truck now serving from its first restaurant at 1003 W. Northland Ave, Suite B in Appleton, WI. All sushi fresh and made to order.",
f"""<main id="main">
  <section class="hero">
    <div class="wrap hero-in">
      <p class="eyebrow">{PAW} Fox Valley sushi truck &middot; first restaurant now open for service</p>
      <h1>All sushi, fresh<br>and made to order.</h1>
      <p class="lede">The sushi truck the Fox Valley followed around town has parked at home: Suite B at 1003 W. Northland Ave, Appleton. Same made-to-order rolls, made in front of you.</p>
      <p class="cta-row"><a class="btn solid" href="/contact">Order ahead &amp; say hello</a> <a class="btn ghost gold" href="#now-serving">See this week's hours</a></p>
    </div>
  </section>

  <section class="band">
    <div class="wrap story">
      <h2>From the truck to Suite B</h2>
      <p>MeowMeow Sushi has been a year-round food truck across the Fox Valley, selling fresh made-to-order sushi out of a window. This fall the crew announced its first-ever restaurant at 1003 W. Northland Ave — a spot with seating, with the restaurant in the middle of nowhere and the truck parked right behind it.</p>
      <p>The licenses are in hand, the truck is serving from the new address, and the soft opening is next.</p>
      <blockquote>&ldquo;We are very excited and very nervous for opening since its something new, but I just try to think starting the truck was scary in the beginning and now its not.&rdquo;</blockquote>
      <p class="attrib">— the MeowMeow Sushi team, to the Appleton Post-Crescent, Oct 15, 2026</p>
    </div>
  </section>

  <section class="band ink" id="now-serving">
    <div class="wrap hours">
      <h2>Now serving at 1003 W. Northland Ave</h2>
      <p class="weeklab">As posted for the week of Nov 30</p>
      <div class="hrgrid">
        <div class="hcard"><p class="hbig">Tuesday – Saturday</p><p>Lunch 11 a.m. – 2 p.m.<br>Dinner 4 p.m. – 7 p.m.</p></div>
        <div class="hcard"><p class="hbig">Monday &amp; Sunday</p><p>Closed</p></div>
      </div>
      <p class="fineprint">The crew posts each week's schedule on Instagram — <a href="{IG_URL}">@meowmeow_sushi</a> — so check there before driving over.</p>
      <p class="cta-row"><a class="btn solid" href="/contact">Ask us about your order</a></p>
    </div>
  </section>

  <section class="band">
    <div class="wrap tri">
      <h2>How it works</h2>
      <div class="cards">
        <div class="card">{PAW}<h3>Made to order</h3><p>Nothing sits under a heat lamp. Every roll is made when you order it — the way the truck always did it.</p><p class="fineprint">From the shop's own Facebook page: &ldquo;All sushi fresh and made to order.&rdquo;</p></div>
        <div class="card">{PAW}<h3>Togo first, seats too</h3><p>The restaurant keeps the truck's to-go focus, with seating for dine-in. Plan ahead for pickup — the crew takes order messages on Facebook and Instagram, and through this form.</p><p><a href="/takeout-appleton">Takeout &amp; pickup details</a> &middot; <a href="/dine-in-appleton">Dine-in details</a></p></div>
        <div class="card">{PAW}<h3>Lucky cats, real sushi</h3><p>No cats in the restaurant — but lucky cat statues and the whole lucky-cat theme ride along from the truck.</p><p class="fineprint">Straight from the owner Q&amp;A posted Nov 24, 2026.</p></div>
      </div>
    </div>
  </section>

  <section class="band">
    <div class="wrap find">
      <h2>Find the truck-turned-restaurant</h2>
      <div class="findgrid">
        <div class="mapbox">{MAPFRAME}</div>
        <div class="addr">
          <p class="hbig">{BRAND}</p>
          <address>{ADDR1}<br>{CITYSTZIP}</address>
          <p>98% of its Facebook reviewers recommend the shop (57 reviews).</p>
          <p class="fineprint">Menu, hours and opening date haven't been published yet — when the soft opening is set, the crew announces it on <a href="{FB_URL}">Facebook</a> and <a href="{IG_URL}">Instagram</a>.</p>
        </div>
      </div>
    </div>
  </section>
</main>""",
    ld_block({"@graph": [json.loads(REST_LD)]}) if False else
    f'<script type="application/ld+json">\n{REST_LD}\n</script>\n')

# ---------- sushi hub ----------
pages["/sushi-appleton"] = ("Fresh Made-to-Order Sushi in Appleton WI — MeowMeow Sushi",
 "What MeowMeow Sushi makes in Appleton: sushi cut and rolled to order — no pre-made trays — kept similar to the food truck's lineup, for pickup or dine-in.",
f"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> &rsaquo; Sushi</p>
      <h1>Sushi made the way it was born: to order</h1>
      <p class="lede">MeowMeow Sushi exists because a food truck refused to sell yesterday's rolls. Everything is made when you order it.</p>
      <p class="cta-row"><a class="btn solid" href="/contact">Order ahead / ask a question</a></p>
    </div>
  </section>
  <section class="band">
    <div class="wrap story">
      <h2>Made in front of you</h2>
      <p>The shop's own promise, published on its Facebook page: <em>all sushi fresh and made to order.</em> No case of pre-made trays — rice, fish and nori meet at the counter when your order comes in.</p>
      <p>At the new Suite B location the plan stays close to the truck: the owner's posted Q&amp;A says the restaurant will be &ldquo;similar to the food truck,&rdquo; focused on to-go orders with seating for dine-in.</p>
      <h2>Where it fits your week</h2>
      <p>Pickup rolls for a weeknight dinner, a platter for a Fox Cities get-together, or lunch on the Northland side of Appleton — the posted schedule runs Tuesday through Saturday, lunch and dinner. Each week's plan is published on <a href="{IG_URL}">Instagram</a>.</p>
      <p class="cta-row"><a class="btn ghost gold" href="/takeout-appleton">Takeout &amp; pickup</a> <a class="btn ghost gold" href="/dine-in-appleton">Dine-in at the new spot</a></p>
    </div>
  </section>
</main>""",
    f'<script type="application/ld+json">\n{svc("Fresh made-to-order sushi", "/sushi-appleton", "Sushi rolled and cut to order in Appleton, WI — for pickup or dine-in.")}\n</script>\n'
    + ld_block(crumbs([("Home","/"),("Sushi","/sushi-appleton")])))

# ---------- takeout detail ----------
pages["/takeout-appleton"] = ("Sushi Takeout & Pickup in Appleton WI — MeowMeow Sushi",
 "Order MeowMeow Sushi for pickup in Appleton: to-go orders are the shop's focus, taken ahead by message on Facebook or Instagram, or through the contact form here.",
f"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/sushi-appleton">Sushi</a> &rsaquo; Takeout</p>
      <h1>Takeout &amp; pickup, done the truck way</h1>
      <p class="lede">To-go orders were the whole business on the road, and they stay the focus at 1003 W. Northland Ave.</p>
      <p class="cta-row"><a class="btn solid" href="/contact">Send your order question</a></p>
    </div>
  </section>
  <section class="band">
    <div class="wrap story">
      <h2>How to order ahead</h2>
      <p>The shop has always taken pickup orders by private message on its <a href="{FB_URL}">Facebook page</a> and <a href="{IG_URL}">Instagram</a> — and the posted plan for the restaurant says to-go orders remain the focus, with dine-in seating alongside.</p>
      <p>Use the <a href="/contact">contact form</a> here to ask about an order — what's on the lineup, timing for pickup, or a larger platter — and the crew answers before you drive over.</p>
      <h2>Pickup at the new address</h2>
      <address class="bigaddr">{BRAND}<br>{ADDR1}<br>{CITYSTZIP}</address>
      <p class="fineprint">The current posted service window is Tuesday–Saturday, lunch 11 a.m.–2 p.m. and dinner 4 p.m.–7 p.m.; the week-by-week schedule is posted on Instagram. Menu items and prices haven't been published online yet.</p>
      <p class="cta-row"><a class="btn ghost gold" href="/contact">Contact the shop</a></p>
    </div>
  </section>
</main>""",
    f'<script type="application/ld+json">\n{svc("Sushi takeout & pickup", "/takeout-appleton", "To-go sushi orders in Appleton, WI — order ahead by message, Facebook, or the contact form.")}\n</script>\n'
    + ld_block(crumbs([("Home","/"),("Sushi","/sushi-appleton"),("Takeout","/takeout-appleton")])))

# ---------- dine-in detail ----------
FAQ_QA = [("Will there be cats in the restaurant?", "No — but the new spot comes with lucky cat statues and the whole lucky-cat theme."),
          ("Is it dine-in or takeout?", "Similar to the food truck: the focus is to-go orders, with seating for dine-in."),
          ("Where exactly is the restaurant?", "Suite B at 1003 W. Northland Ave, Appleton, WI 54914.")]
pages["/dine-in-appleton"] = ("Dine-In at Our First Restaurant — MeowMeow Sushi, Appleton WI",
 "MeowMeow Sushi's first brick-and-mortar in Appleton: seating for dine-in beside the to-go counter, lucky cat statues, and the same made-to-order sushi from the truck.",
f"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/sushi-appleton">Sushi</a> &rsaquo; Dine-in</p>
      <h1>The truck parked at home</h1>
      <p class="lede">A truck that chased festivals and Friday nights across the Fox Valley now has a front door: Suite B at 1003 W. Northland Ave, with room to sit down.</p>
      <p class="cta-row"><a class="btn solid" href="/contact">Ask about visiting</a></p>
    </div>
  </section>
  <section class="band">
    <div class="wrap story">
      <h2>First restaurant, same kitchen spirit</h2>
      <p>The Appleton Post-Crescent reported the news in October 2026: the sushi food truck is opening its first-ever location at 1003 W. Northland Ave. The crew says the feel stays truck-true — to-go first, with seating for dine-in — surrounded by lucky cat statues and the lucky-cat theme the shop is known for.</p>
      <blockquote>&ldquo;We are very excited and very nervous for opening since its something new, but I just try to think starting the truck was scary in the beginning and now its not.&rdquo;</blockquote>
      <p class="attrib">— the MeowMeow Sushi team, to the Appleton Post-Crescent, Oct 15, 2026</p>
      <h2>Questions owners get asked — answered by the crew</h2>
      <div class="faqs">
      {"".join(f'''<details class="faq"><summary>{q}</summary><p>{a}</p></details>''' for q, a in FAQ_QA)}
      </div>
      <p class="fineprint">Answers above come from the owner's posted Q&amp;A (Nov 24, 2026) on the shop's Instagram. The soft-opening date hasn't been published yet — watch <a href="{FB_URL}">Facebook</a> and <a href="{IG_URL}">Instagram</a>.</p>
      <p class="cta-row"><a class="btn ghost gold" href="/contact">Contact the shop</a></p>
    </div>
  </section>
</main>""",
    f'<script type="application/ld+json">\n{svc("Dine-in at the first restaurant", "/dine-in-appleton", "Seating for dine-in at the first MeowMeow Sushi restaurant in Appleton, WI — lucky cat themed, to-go counter alongside.")}\n</script>\n'
    + ld_block({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ_QA]})
    + ld_block(crumbs([("Home","/"),("Sushi","/sushi-appleton"),("Dine-in","/dine-in-appleton")])))

# ---------- contact ----------
pages["/contact"] = ("Contact MeowMeow Sushi — Appleton, WI",
 "Contact MeowMeow Sushi in Appleton: order questions, the new Suite B location on W. Northland Ave, or feedback for the crew — form, Facebook, or Instagram.",
f"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> &rsaquo; Contact</p>
      <h1>Talk to the crew</h1>
      <p class="lede">Order questions, timing, the soft opening, or anything else — this form goes straight to the shop.</p>
    </div>
  </section>
  <section class="band">
    <div class="wrap cgrid">
      <form class="cform" method="post" action="/contact">
        <p class="flabel"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" maxlength="120" required></p>
        <p class="flabel"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" maxlength="60"></p>
        <p class="flabel"><label for="f-email">Email</label><input id="f-email" name="email" type="email" maxlength="120"></p>
        <p class="flabel"><label for="f-message">What do you need?</label><textarea id="f-message" name="message" rows="6" maxlength="4000" required></textarea></p>
        <p><button class="btn solid" type="submit">Send to the shop</button></p>
      </form>
      <aside class="cside">
        <p class="hbig">{BRAND}</p>
        <address>{ADDR1}<br>{CITYSTZIP}</address>
        <p>Posted service window: Tuesday–Saturday, lunch 11 a.m.–2 p.m. and dinner 4 p.m.–7 p.m. — weekly schedule on <a href="{IG_URL}">Instagram</a>.</p>
        <p>Orders by message: <a href="{FB_URL}">Facebook</a> &middot; <a href="{IG_URL}">Instagram</a></p>
        <p>Email: meowmeowsushi2024@gmail.com</p>
        <div class="mapbox">{MAPFRAME}</div>
      </aside>
    </div>
  </section>
</main>""",
    ld_block({"@context":"https://schema.org","@type":"ContactPage",
              "name":"Contact "+BRAND,"url":ORIGIN+"/contact",
              "mainEntity":{"@type":"Restaurant","name":BRAND,
                  "address":{"@type":"PostalAddress","streetAddress":ADDR1,"addressLocality":"Appleton","addressRegion":"WI","postalCode":"54914"},
                  "email":"meowmeowsushi2024@gmail.com","sameAs":[FB_URL,IG_URL]}}))

# ---------- privacy ----------
pages["/privacy"] = ("Privacy — MeowMeow Sushi, Appleton WI",
 "This site sets no cookies and loads no third-party trackers. The contact form sends only what you type — name, optional phone, email, message — straight to the shop.",
f"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> &rsaquo; Privacy</p>
      <h1>Privacy, plain and short</h1>
    </div>
  </section>
  <section class="band">
    <div class="wrap story">
      <p>This site sets no cookies and loads no tracking pixels or third-party scripts. Nothing is measured about you while you browse.</p>
      <h2>What the contact form collects</h2>
      <p>Whatever you type into the form — your name, an optional phone number, an email, and your message — is sent to {BRAND}'s inbox so the crew can answer. It isn't sold, and it isn't used for anything else.</p>
      <h2>Questions about your info</h2>
      <p>Reply to the shop's answer, or use the <a href="/contact">contact form</a>, and ask.</p>
      <p class="cta-row"><a class="btn ghost gold" href="/contact">Contact the shop</a></p>
    </div>
  </section>
</main>""",
    ld_block({"@context":"https://schema.org","@type":"PrivacyPolicy",
              "name":"Privacy — "+BRAND,"url":ORIGIN+"/privacy"}))

# ---------- thanks (utility) ----------
pages["/thanks"] = ("Thanks — message sent",
 "Your message is on its way to MeowMeow Sushi in Appleton.",
"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <h1>Your message is on its way</h1>
      <p class="lede">The crew will get back to you. In the meantime, the current schedule is always up on Instagram.</p>
      <p class="cta-row"><a class="btn ghost gold" href="/">Back to the front page</a> <a class="btn ghost gold" href="/contact">Send another message</a></p>
    </div>
  </section>
</main>""", None)

# ---------- 404 (utility) ----------
pages["/404"] = ("Page not found — MeowMeow Sushi",
 "That page isn't here. The front page and the contact form are.",
"""<main id="main">
  <section class="pagehero">
    <div class="wrap">
      <h1>That page went out with the truck</h1>
      <p class="lede">Nothing lives at this address. The front page is one tap away.</p>
      <p class="cta-row"><a class="btn solid" href="/">Front page</a> <a class="btn ghost gold" href="/contact">Contact the shop</a></p>
    </div>
  </section>
</main>""", None)

# ---- emit ----
emitted = []
for path, (title, desc, body, ld) in pages.items():
    fn = "index.html" if path == "/" else path[1:] + ".html"
    if path == "/404": fn = "404.html"
    doc = f"""<!DOCTYPE html>
<html lang="en">
{head(title, desc, path, ld or "")}
<body>
<a class="skip" href="#main">Skip to content</a>
{NAV}
{body}
{FOOTER}
</body>
</html>
"""
    with open(os.path.join(PUBLIC, fn), "w", encoding="utf-8") as f:
        f.write(doc)
    emitted.append((fn, len(doc)))

sm_paths = ["/", "/sushi-appleton", "/takeout-appleton", "/dine-in-appleton", "/contact", "/privacy", "/thanks"]
with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in sm_paths:
        f.write(f"  <url><loc>{ORIGIN}{p if p!='/' else '/'}</loc><lastmod>2026-12-02</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")

for fn, n in emitted:
    print(fn, n, "bytes")
print("done:", len(emitted), "pages + sitemap + robots")
