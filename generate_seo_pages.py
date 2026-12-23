import os, re, html
from datetime import date

SITE_URL = "https://regen2zero.com"
PHONE_DISPLAY = "(346) 337-6294"
PHONE_TEL = "3463376294"
EMAIL = "regen2zero@gmail.com"
TODAY = date.today().isoformat()

# Organized by corridor so each city gets accurate local highway/region context
CORRIDORS = {
    "Greater Houston & Harris County": {
        "highway": "I-10, I-45, I-69/US-59, Loop 610 & Beltway 8",
        "cities": [
            "Houston", "Pasadena", "Baytown", "La Porte", "Deer Park", "Channelview",
            "Galena Park", "Jacinto City", "South Houston", "Bellaire", "West University Place",
            "Humble", "Kingwood", "Atascocita", "Spring", "Cypress", "Tomball", "Katy",
            "Aldine", "Sheldon", "Highlands", "Crosby", "Huffman", "Webster", "Seabrook",
            "Clear Lake", "El Lago", "Taylor Lake Village", "Nassau Bay", "Morgan's Point",
            "Shoreacres", "Piney Point Village", "Hunters Creek Village", "Bunker Hill Village",
            "Memorial", "Jersey Village"
        ]
    },
    "North Corridor (I-45 North to Huntsville)": {
        "highway": "I-45 North, Hardy Toll Rd, Hwy 105 & Hwy 59",
        "cities": [
            "The Woodlands", "Conroe", "Shenandoah", "Oak Ridge North", "Montgomery",
            "Magnolia", "Willis", "New Waverly", "Huntsville", "Panorama Village",
            "Cut and Shoot", "Splendora", "Cleveland", "New Caney", "Porter", "Kingwood Park",
            "Madisonville", "Navasota", "Plantersville", "Coldspring", "Shepherd"
        ]
    },
    "West Corridor (I-10 / US-290 to Austin)": {
        "highway": "I-10 West, US-290, Hwy 71 & Hwy 21",
        "cities": [
            "Austin", "Round Rock", "Cedar Park", "Pflugerville", "Buda", "Kyle",
            "Bastrop", "Elgin", "Manor", "Smithville", "La Grange", "Giddings",
            "Brenham", "Hempstead", "Waller", "Prairie View", "Brookshire", "Fulshear",
            "Sealy", "Bellville", "Columbus", "Weimar", "Schulenburg", "Flatonia",
            "Luling", "Lockhart", "San Marcos"
        ]
    },
    "East & Gulf Coast (I-10 East to Baytown & Liberty)": {
        "highway": "I-10 East, Hwy 146, Hwy 90 & Grand Parkway (SH 99)",
        "cities": [
            "Mont Belvieu", "Dayton", "Liberty", "Anahuac", "Beach City", "Cove",
            "Winnie", "Devers", "Ames", "Hardin", "Old River-Winfree", "Chambers County"
        ]
    },
    "South Corridor (US-59 / Hwy 288 / Hwy 77 to Corpus Christi)": {
        "highway": "I-69/US-59, Hwy 288, Hwy 35, US-77 & I-37",
        "cities": [
            "Corpus Christi", "Portland", "Robstown", "Sinton", "Aransas Pass", "Rockport",
            "Port Aransas", "Ingleside", "Odem", "Mathis", "Beeville", "Refugio",
            "Victoria", "Port Lavaca", "Edna", "El Campo", "Wharton", "Rosenberg",
            "Richmond", "Sugar Land", "Missouri City", "Stafford", "Pearland", "Friendswood",
            "Alvin", "Manvel", "Iowa Colony", "Rosharon", "Angleton", "Lake Jackson",
            "Freeport", "Clute", "Brazoria", "Sweeny", "Bay City", "Palacios",
            "League City", "Dickinson", "Texas City", "La Marque", "Santa Fe", "Hitchcock",
            "Galveston", "Needville", "Beasley", "Kendleton", "Ganado", "Taft", "Gregory"
        ]
    }
}

def slugify(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')

out_dir = os.path.expanduser("~/Desktop/regen2zero-site/locations")
os.makedirs(out_dir, exist_ok=True)

all_entries = []
seen_slugs = set()

for region, data in CORRIDORS.items():
    highway = data["highway"]
    for city in data["cities"]:
        slug = f"{slugify(city)}-tx-mobile-dpf-cleaning"
        if slug in seen_slugs:
            continue
        seen_slugs.add(slug)
        filename = f"{slug}.html"
        url = f"{SITE_URL}/locations/{filename}"
        all_entries.append((region, city, filename, url))

        page_html = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Mobile DPF Cleaning &amp; Forced Regen in {html.escape(city)}, TX | Regen2Zero</title>
  <meta name="description" content="On-site mobile DPF cleaning, forced regens, EGR &amp; 5 mph derate resets in {html.escape(city)}, TX ({html.escape(highway)}). No tow needed. Call {PHONE_DISPLAY}." />
  <link rel="canonical" href="{url}" />
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{ asphalt: '#0b0b0c', steel: '#141416', plate: '#1c1c1f', safety: '#f5b700' }},
          fontFamily: {{ display: ['"Barlow Condensed"', 'sans-serif'], sans: ['Inter', 'sans-serif'] }}
        }}
      }}
    }}
  </script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "AutoRepair",
    "name": "Regen2Zero Mobile Diesel DPF Cleaning — {city}, TX",
    "url": "{url}",
    "telephone": "+1{PHONE_TEL}",
    "email": "{EMAIL}",
    "areaServed": {{ "@type": "City", "name": "{city}", "addressRegion": "TX", "addressCountry": "US" }},
    "description": "Mobile diesel DPF cleaning, forced regens, EGR cleaning, and 5 mph derate resets in {city}, TX and along {highway}.",
    "sameAs": ["{SITE_URL}"]
  }}
  </script>
</head>
<body class="bg-asphalt text-zinc-100 font-sans antialiased">
  <div class="bg-safety text-black text-xs font-bold uppercase tracking-wider">
    <div class="max-w-5xl mx-auto px-4 py-2 flex flex-wrap items-center justify-between gap-2">
      <span>{html.escape(city)}, TX Mobile DPF Dispatch &bull; No Tow Needed</span>
      <a href="tel:{PHONE_TEL}" class="underline decoration-2 underline-offset-2">Call / Text: {PHONE_DISPLAY}</a>
    </div>
  </div>

  <header class="bg-asphalt border-b border-zinc-800">
    <div class="max-w-5xl mx-auto px-4 h-16 flex items-center justify-between">
      <a href="../index.html" class="font-display text-2xl font-extrabold uppercase tracking-wide text-white">Regen<span class="text-safety">2</span>Zero</a>
      <nav class="flex items-center gap-5 text-xs font-semibold uppercase tracking-wider text-zinc-300">
        <a href="../index.html#services" class="hover:text-safety">Services</a>
        <a href="../service-areas.html" class="hover:text-safety">All Areas</a>
        <a href="tel:{PHONE_TEL}" class="bg-safety text-black font-display font-bold px-4 py-2 hover:bg-yellow-400">Call Now</a>
      </nav>
    </div>
  </header>

  <main class="max-w-5xl mx-auto px-4 py-14">
    <div class="border-l-4 border-safety pl-4 mb-6">
      <p class="text-safety text-xs font-bold uppercase tracking-[0.2em]">{html.escape(region)}</p>
      <h1 class="font-display text-4xl sm:text-5xl md:text-6xl font-extrabold uppercase text-white mt-1 leading-tight">
        Mobile DPF Cleaning &amp; Forced Regen in {html.escape(city)}, TX
      </h1>
    </div>

    <p class="text-zinc-300 text-base md:text-lg leading-relaxed max-w-3xl">
      Stuck in 5 mph derate or dealing with a clogged DPF filter in <strong>{html.escape(city)}, TX</strong>? Regen2Zero dispatches directly to truck stops, fleet yards, docks, and roadside corridors along <strong>{html.escape(highway)}</strong>. We perform on-site forced regens, DPF &amp; EGR carbon cleaning, and aftertreatment resets so you skip the tow bill and multi-day shop wait.
    </p>

    <div class="mt-8 flex flex-wrap gap-3">
      <a href="tel:{PHONE_TEL}" class="bg-safety text-black font-display font-extrabold uppercase tracking-wider text-lg px-7 py-3.5 hover:bg-yellow-400">Call {PHONE_DISPLAY}</a>
      <a href="https://wa.me/1{PHONE_TEL}" target="_blank" rel="noopener" class="bg-steel border border-zinc-600 text-white font-display font-bold uppercase tracking-wider text-lg px-7 py-3.5 hover:border-safety hover:text-safety">WhatsApp Dispatch</a>
    </div>

    <div class="mt-12 grid grid-cols-1 md:grid-cols-3 border-t border-l border-zinc-800">
      <div class="bg-steel p-6 border-r border-b border-zinc-800">
        <h2 class="font-display text-2xl font-bold uppercase text-white">5 MPH Derate Resets</h2>
        <p class="text-zinc-400 text-sm mt-2">Active code diagnostics, soot-load resets, and limp-mode recovery on-site in {html.escape(city)}.</p>
      </div>
      <div class="bg-steel p-6 border-r border-b border-zinc-800">
        <h2 class="font-display text-2xl font-bold uppercase text-white">Class 6–8 &amp; Fleets</h2>
        <p class="text-zinc-400 text-sm mt-2">Freightliner One-Box, Peterbilt, Kenworth, Volvo, Mack, Cummins, PACCAR &amp; Powerstroke.</p>
      </div>
      <div class="bg-steel p-6 border-r border-b border-zinc-800">
        <h2 class="font-display text-2xl font-bold uppercase text-white">Heavy &amp; Marine Diesel</h2>
        <p class="text-zinc-400 text-sm mt-2">Scheduled carbon cleanings for dump trucks, excavators, generators, and workboats.</p>
      </div>
    </div>

    <div class="mt-12 bg-steel border border-zinc-800 p-6">
      <h2 class="font-display text-2xl font-bold uppercase text-white">Recent Dispatch Work</h2>
      <div class="mt-4 grid grid-cols-2 md:grid-cols-4 gap-3">
        <img src="../assets/gallery/mobile-dpf-techs-houston.jpg" alt="Mobile diesel technicians working in {html.escape(city)}, TX" loading="lazy" class="w-full h-40 object-cover border border-zinc-800" />
        <img src="../assets/gallery/semi-truck-dpf-regen.jpg" alt="Semi truck forced regen near {html.escape(city)}, TX" loading="lazy" class="w-full h-40 object-cover border border-zinc-800" />
        <img src="../assets/gallery/dump-truck-mobile-regen.jpg" alt="Dump truck DPF service in {html.escape(city)}, TX" loading="lazy" class="w-full h-40 object-cover border border-zinc-800" />
        <img src="../assets/gallery/heavy-duty-engine-service.jpg" alt="Heavy-duty diesel diagnostics serving {html.escape(city)}, TX" loading="lazy" class="w-full h-40 object-cover border border-zinc-800" />
      </div>
    </div>
  </main>

  <footer class="border-t border-zinc-800 bg-black py-8 px-4 mt-10">
    <div class="max-w-5xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-zinc-500">
      <span><strong class="text-zinc-300 uppercase">Regen2Zero</strong> &bull; Serving {html.escape(city)}, TX &amp; Corridor</span>
      <div class="flex gap-5">
        <a href="../service-areas.html" class="hover:text-safety">All Service Areas</a>
        <a href="../privacy.html" class="hover:text-safety underline">Privacy Policy</a>
      </div>
    </div>
  </footer>
</body>
</html>"""

        with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as f:
            f.write(page_html)

# Build regional hub page: service-areas.html
sections_html = ""
for region in CORRIDORS.keys():
    links = [
        f'<a href="locations/{fn}" class="bg-steel border border-zinc-800 px-3 py-2 text-sm text-zinc-200 hover:border-safety hover:text-safety transition">{html.escape(city)}, TX</a>'
        for r, city, fn, _ in all_entries if r == region
    ]
    sections_html += f"""
    <div class="mb-12">
      <h2 class="font-display text-3xl font-extrabold uppercase text-white border-l-4 border-safety pl-3 mb-4">{html.escape(region)}</h2>
      <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2">
        {"".join(links)}
      </div>
    </div>"""

hub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Service Areas ({len(all_entries)} Texas Cities) | Regen2Zero Mobile DPF Cleaning</title>
  <meta name="description" content="Mobile diesel DPF cleaning, forced regens &amp; derate resets across {len(all_entries)} cities from Greater Houston to Baytown, Huntsville, Austin &amp; Corpus Christi." />
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{ asphalt: '#0b0b0c', steel: '#141416', safety: '#f5b700' }},
          fontFamily: {{ display: ['"Barlow Condensed"', 'sans-serif'], sans: ['Inter', 'sans-serif'] }}
        }}
      }}
    }}
  </script>
</head>
<body class="bg-asphalt text-zinc-100 font-sans antialiased">
  <header class="bg-asphalt border-b border-zinc-800">
    <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
      <a href="index.html" class="font-display text-2xl font-extrabold uppercase text-white">Regen<span class="text-safety">2</span>Zero</a>
      <a href="tel:{PHONE_TEL}" class="bg-safety text-black font-display font-bold uppercase px-4 py-2 text-sm">Call {PHONE_DISPLAY}</a>
    </div>
  </header>
  <main class="max-w-6xl mx-auto px-4 py-14">
    <span class="text-safety text-xs font-bold uppercase tracking-[0.2em]">Full Texas Dispatch Coverage</span>
    <h1 class="font-display text-5xl font-extrabold uppercase text-white mt-1 mb-4">{len(all_entries)} Cities &amp; Towns Covered</h1>
    <p class="text-zinc-400 max-w-2xl mb-12">Select your city below for local corridor dispatch details covering Greater Houston, Baytown, Huntsville, Austin, and Corpus Christi.</p>
    {sections_html}
  </main>
</body>
</html>"""

with open(os.path.expanduser("~/Desktop/regen2zero-site/service-areas.html"), "w", encoding="utf-8") as f:
    f.write(hub_html)

# Rebuild sitemap.xml with homepage + hub + privacy + all city pages
urls = [
    f"{SITE_URL}/",
    f"{SITE_URL}/service-areas.html",
    f"{SITE_URL}/privacy.html",
] + [u for _, _, _, u in all_entries]

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    priority = "1.0" if u == f"{SITE_URL}/" else ("0.8" if "service-areas" in u else "0.7")
    sitemap.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{priority}</priority></url>")
sitemap.append("</urlset>")

with open(os.path.expanduser("~/Desktop/regen2zero-site/sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap))

print(f"SUCCESS: Generated {len(all_entries)} city pages, service-areas.html, and updated sitemap.xml ({len(urls)} total URLs).")
