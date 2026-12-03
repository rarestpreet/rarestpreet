"""Builds assets/intro.svg and assets/social-*.svg (blue theme). Edit INTRO / SOCIALS and rerun."""
import os
from html import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
BG, BORDER, TITLE, TEXT, MUTED, ACCENT, TRACK = "#f3f7ff", "#d3e0ff", "#4361ee", "#33406b", "#7083b5", "#4361ee", "#e1eaff"
FONT = "'JetBrains Mono','Fira Code',Consolas,ui-monospace,monospace"

INTRO = [
    ("name", "Arpit Goswami (Preet)"),
    ("education", "B.Tech, Information Technology"),
    ("role", "Backend developer"),
    ("languages", "Java, Kotlin, JS/TS, Python"),
    ("stack", "Spring Boot, Redis, React, Docker"),
    ("focus", "Rate limiters, auth, microservices"),
    ("status", "Open to work (backend roles)"),
    ("interests", "Anime, games, live wallpapers"),
]
SOCIALS = [
    ("email", "EMAIL", "arpit.personal.2003@gmail.com"),
    ("linkedin", "LINKEDIN", "arpit-goswami03"),
    ("leetcode", "LEETCODE", "rarestpreet"),
    ("instagram", "INSTAGRAM", "ig.arpit03"),
]


# key, kanji watermark, title, badge, description (2 lines), tags, action label
PROJECTS = [
    ("limitzz", "壱", "LIMITZZ", "LIVE", ("Rate Limiter as a Service.", "8,180+ RPS, sub-2ms P95, zero races."), "JAVA 21 · SPRING BOOT 3 · REDIS LUA", "OPEN"),
    ("shawty", "弐", "SHAWTY", "LIVE", ("URL shortener + link analytics.", "Base62 IDs, aliases, QR, expiry."), "NODE · EXPRESS · MONGODB · REDIS", "OPEN"),
    ("shawty-ext", "参", "SHAWTY EXTENSION", "SOURCE", ("Manifest V3 Chrome extension that", "shortens copied URLs automatically."), "JAVASCRIPT · CHROME MV3", "REPO"),
    ("hearmeout", "肆", "HEARMEOUT", "LIVE", ("Community QnA & discussion platform", "with stateless auth and RBAC."), "SPRING BOOT · REACT · POSTGRES", "OPEN"),
    ("cursor", "伍", "CURSOR PAGINATION", "LIVE", ("Keyset pagination over large datasets,", "stable while data changes."), "SPRING BOOT · POSTGRESQL", "OPEN"),
    ("digipin", "陸", "DIGIPIN SUPPORT", "SOURCE", ("DigiPin support service,", "the newest build."), "BACKEND · SERVICE", "REPO"),
]


def project(kanji, title, badge, desc, tags, action, w=440, h=160):
    live = badge == "LIVE"
    dot = f'<circle cx="{w-82}" cy="31" r="4" fill="{ACCENT}"/>' if live else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3f7ff"/><stop offset="1" stop-color="#e1eaff"/></linearGradient></defs>
<style>text{{font-family:{FONT}}} .t{{fill:{TEXT};font-size:18px;font-weight:700;letter-spacing:2px}} .b{{fill:{ACCENT};font-size:11px;font-weight:700;letter-spacing:2px}}
.d{{fill:{MUTED};font-size:12px}} .g{{fill:{ACCENT};font-size:10px;font-weight:700;letter-spacing:1px}} .k{{fill:#b8c8ff;font-size:96px;opacity:.55;font-family:'Noto Serif CJK JP','Yu Mincho','MS Mincho',serif}}</style>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="url(#g)" stroke="{BORDER}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="4" rx="2" fill="{ACCENT}"/>
<text x="{w-14}" y="{h-14}" class="k" text-anchor="end">{kanji}</text>
<text x="22" y="38" class="t">{escape(title)}</text>
{dot}<text x="{w-22}" y="35" class="b" text-anchor="end">{badge}</text>
<text x="22" y="68" class="d">{escape(desc[0])}</text>
<text x="22" y="86" class="d">{escape(desc[1])}</text>
<line x1="22" y1="{h-44}" x2="{w-22}" y2="{h-44}" stroke="{BORDER}"/>
<text x="22" y="{h-20}" class="g">{escape(tags)}</text>
<text x="{w-22}" y="{h-20}" class="b" text-anchor="end">{action} &#8599;</text>
</svg>"""


def stack_note(w=230, h=52):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>text{{font-family:{FONT}}} .l{{fill:{TITLE};font-size:13px;font-weight:700;letter-spacing:1px}} .m{{fill:{MUTED};font-size:11px}}</style>
<rect x="6" y="6" width="3" height="{h-12}" rx="1.5" fill="{ACCENT}"/>
<text x="20" y="24" class="l">looking to add more</text>
<text x="20" y="40" class="m">still filling up the stack</text>
</svg>"""


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def intro(w=560, h=300):
    rows = "".join(
        f'<text x="24" y="{86 + i * 26}" class="k">{escape(k)}</text>'
        f'<text x="150" y="{86 + i * 26}" class="v">{escape(v)}</text>'
        for i, (k, v) in enumerate(INTRO))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>text{{font-family:{FONT}}} .h{{fill:{TITLE};font-size:16px;font-weight:700}} .k{{fill:{MUTED};font-size:13px}} .v{{fill:{TEXT};font-size:14px}}</style>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="{BG}" stroke="{BORDER}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="44" rx="8" fill="{TRACK}"/>
<rect x="0.5" y="30" width="{w-1}" height="15" fill="{TRACK}"/>
<circle cx="24" cy="23" r="5" fill="{ACCENT}"/><circle cx="42" cy="23" r="5" fill="#8fb0ff"/><circle cx="60" cy="23" r="5" fill="#b8c8ff"/>
<text x="{w-24}" y="28" class="h" text-anchor="end">rarestpreet@github</text>
{rows}
</svg>"""


def social(label, handle, w=560, h=58):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>text{{font-family:{FONT}}} .l{{fill:{TITLE};font-size:15px;font-weight:700;letter-spacing:3px}} .m{{fill:{TEXT};font-size:14px}}</style>
<rect x="0.5" y="4.5" width="{w-1}" height="{h-9}" rx="8" fill="{BG}" stroke="{BORDER}"/>
<rect x="0.5" y="4.5" width="8" height="{h-9}" rx="4" fill="{ACCENT}"/>
<text x="32" y="{h/2+5}" class="l">{label}</text>
<text x="{w-24}" y="{h/2+5}" class="m" text-anchor="end">{escape(handle)}</text>
</svg>"""


if __name__ == "__main__":
    write("intro.svg", intro())
    write("stack-note.svg", stack_note())
    for key, kanji, title, badge, desc, tags, action in PROJECTS:
        write(f"card-{key}.svg", project(kanji, title, badge, desc, tags, action))
    for key, label, handle in SOCIALS:
        write(f"social-{key}.svg", social(label, handle))
