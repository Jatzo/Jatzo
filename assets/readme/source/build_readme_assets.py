"""Writes every image on the profile README as SVG: the hero, the project cards, the link tiles and the lower panels.

The look is a dark sky with a globe of points that a sweep lifts toward white; lime marks what was found.
It is dark in both modes, so each image is written twice, under the -dark and -light names the README asks for.
Every figure on the cards lives in PROJECTS, and every panel's words in PANELS.
The README is kept by hand: its alt text repeats the images' words, so a change here must be made there too.
The tests check the card readings, the hero values and every panel paragraph there.

GitHub shows these through an <img> tag, so they use system fonts only, no scripts, no remote images,
and CSS animation that stops under prefers-reduced-motion.
Colours are OKLCH tokens, converted to hex here.
Run from anywhere: python build_readme_assets.py. The SVGs land in assets/readme/.
"""

import math
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUTPUT_FOLDER = Path(__file__).resolve().parent.parent

HERO_HEADLINE = ["AI security tools", "that show their evidence."]
HERO_LINES = ["Open to cybersecurity and AI security roles."]
# Each card: the question the project asks, one measured reading and the limit that goes with it.
# Cards appear in the README in this order, security work first.
PROJECTS = [
    {
        "slug": "prompt-gauntlet", "name": "Prompt Gauntlet",
        "question": "Do published prompt-injection attacks still work on current models?",
        "reading": "2,331", "reading_lines": ["attacks on 4 targets,", "0 got through"],
        "limit": "Positive control got through in only 19 of 400.",
        "tags": ["Python", "Prompt injection", "LLM security"],
    },
    {
        "slug": "otis", "name": "Otis",
        "question": "Can a bot answer questions about real vulnerabilities without making things up?",
        "reading": "3", "reading_lines": ["sources: NVD, GitHub", "advisories, CISA KEV"],
        "limit": "Checks every claim and says when it does not know.",
        "tags": ["Python", "RAG", "AI security"],
    },
    {
        "slug": "jatzo", "name": "Jatzo",
        "question": "Is this email phishing or invoice fraud?",
        "reading": "172", "reading_lines": ["detection rules for", "phishing and fraud"],
        "limit": "5 free checks a month, results in plain English.",
        "tags": ["Phishing", "Invoice fraud", "SPF, DKIM, DMARC"],
    },
    {
        "slug": "3d-threatmap", "name": "3D ThreatMap",
        "question": "What does an attack look like on a globe?",
        "reading": "173", "reading_lines": ["tests, live feed", "over WebSockets"],
        "limit": "Synthetic by default, or replayed honeypot data.",
        "tags": ["Python", "MITRE ATT&CK", "Threat intel"],
    },
    {
        "slug": "fogline", "name": "Fogline",
        "question": "What do LLM agents do when they can only act through code that checks them?",
        "reading": "1,404", "reading_lines": ["model calls over", "400 ticks, 5 rulers"],
        "limit": "Every reply is stored, so any run replays exactly.",
        "tags": ["Python", "Agent guardrails", "Multi-agent"],
    },
    {
        "slug": "lawtriage", "name": "LawTriage",
        "question": "Can a solicitor trust a letter someone wrote with an AI chatbot?",
        "reading": "391", "reading_lines": ["of 403 errors flagged", "on 23 documents"],
        "limit": "86% exact, short of my 95% bar. Code private.",
        "tags": ["Python", "AI assurance", "LLM evaluation"],
    },
]

# Each row: label, value and its colour role (the role is unused in this look, which colours them by place).
HERO_TRAIL = [
    ("Based in", "North East England", "ink"),
    ("Open to", "Cyber and AI security", "amber"),
]

# Contact sits in two tiles under the hero rather than in it: a picture on GitHub carries one link at most.
LINKS = [
    {"slug": "email", "label": "Email", "value": "joe@jatzo.co.uk", "href": "mailto:joe@jatzo.co.uk"},
    {"slug": "website", "label": "Website", "value": "jatzo.co.uk", "href": "https://jatzo.co.uk"},
]

# The lower sections are drawn as panels; the README carries the same words as alt text.
INTRO = "I am Joe. Jatzo is the name I build under. I work on AI security, cyber defence and detection engineering."
OPEN_TO = (
    "AI security and cybersecurity, such as LLM evaluation, detection engineering or security automation, in North East "
    "England or remote. I am also open to AI engineering, AI automation, quality assurance, test automation and "
    "software development."
)
SECTIONS = {"section-selected-work": "Selected work", "section-skills": "Skills and tools"}
PANELS = {
    "about": {"title": None, "paragraphs": [(None, INTRO), ("Open to roles in", OPEN_TO)]},
    "panel-research": {
        "title": "Research", "foot": "github.com/Jatzo/Joes-Personal-Write-Ups",
        "paragraphs": [(None, "My research and write-ups are in Joes-Personal-Write-Ups: what I measured, what went "
                              "wrong, what changed and what I would not trust.")],
    },
    "panel-jatzo": {
        "title": "Jatzo", "foot": "jatzo.co.uk", "figures": [("172", "detection rules"), ("5", "free checks a month")],
        "paragraphs": [(None, "Jatzo catches phishing and invoice fraud, then explains what it found in plain English. "
                              "It has 172 detection rules and 5 free checks a month.")],
    },
    "panel-outside": {
        "title": "Outside work", "foot": "github.com/Jatzo/Maxed-Out",
        "paragraphs": [
            (None, "OSRS, mostly. I built Maxed-Out, a tower defence in the browser where a genetic algorithm learns "
                   "where to build. You can watch it. It is an unofficial fan project and is not affiliated with Jagex."),
            (None, "I got my first laptop at 9. Security and development stayed a hobby for years, until voluntary "
                   "redundancy at the end of 2025 let me do it properly. This account is new. The interest is not."),
        ],
    },
}
LOWER_LINKS = [
    {"slug": "free-check", "label": "Try a free check", "value": "jatzo.co.uk/free-check",
     "href": "https://jatzo.co.uk/free-check"},
    {"slug": "white-label", "label": "Agencies can also hire me for", "value": "white-label development",
     "href": "https://jatzo.co.uk/white-label-developer"},
]
# Each panel opens one address, shown in its foot line.
PANEL_LINKS = {
    "panel-research": "https://github.com/Jatzo/Joes-Personal-Write-Ups",
    "panel-jatzo": "https://jatzo.co.uk",
    "panel-outside": "https://github.com/Jatzo/Maxed-Out",
    **{f'link-{link["slug"]}': link["href"] for link in LOWER_LINKS},
}

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Mono', 'SF Mono', Consolas, Menlo, monospace"
LIGHT = "'Segoe UI Light', 'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
TECH = "Bahnschrift, 'DIN Alternate', 'DIN Condensed', 'Roboto Condensed', 'Arial Narrow', sans-serif"
DISPLAY = "'Segoe UI Variable Display', 'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
FONTS = (
    f".sans{{font-family:{SANS};}}.light{{font-family:{LIGHT};}}.tech{{font-family:{TECH};}}"
    f".display{{font-family:{DISPLAY};}}.mono{{font-family:{MONO};font-variant-numeric:tabular-nums;}}"
    ".caps{text-transform:uppercase;letter-spacing:0.02em;}"
)
STILL = "@media (prefers-reduced-motion: reduce){*{animation:none !important;}}"
CARD_W, CARD_H, LINK_H = 600, 340, 120
THEMES = ("dark", "light")


def oklch(lightness: float, chroma: float, hue: float, alpha: float | None = None) -> str:
    """Converts an OKLCH colour (lightness in percent) to sRGB hex, clipped to the gamut."""
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    lightness /= 100
    l_ = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    linear = (
        4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
        -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
        -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_,
    )

    def encode(channel: float) -> int:
        channel = min(max(channel, 0.0), 1.0)
        value = 12.92 * channel if channel <= 0.0031308 else 1.055 * channel ** (1 / 2.4) - 0.055
        return round(value * 255)

    hex_colour = "#" + "".join(f"{encode(channel):02x}" for channel in linear)
    return hex_colour if alpha is None else hex_colour + f"{round(alpha * 255):02x}"


PALETTE = {
    "paper": oklch(13.5, 0.012, 235), "paper2": oklch(17, 0.014, 235), "ink": oklch(95, 0.006, 230),
    "ink2": oklch(82, 0.012, 230), "muted": oklch(66, 0.016, 230), "rule": oklch(27, 0.014, 235),
    "rule2": oklch(34, 0.016, 235), "accent": oklch(89, 0.19, 126),
}
# The globe's points run from deep blue at the bottom to pale at the top, as OKLCH lightness, chroma and hue.
POINT_COLOURS = ((42, 0.04, 245), (70, 0.04, 232), (96, 0.02, 215))
# The sweep runs six times, then the globe keeps still.
HERO_CSS = (
    ".pt{fill:var(--c);animation:lift 7s ease-in-out 6;}"
    "@keyframes lift{0%,9%,100%{fill:var(--c);}3%{fill:#f4f8fb;}}"
    ".plane{opacity:0;animation:plane 7s linear 1s 6;}"
    "@keyframes plane{0%{opacity:0;transform:translateX(0);}2%,18%{opacity:0.5;}"
    "20%{opacity:0;transform:translateX(300px);}100%{opacity:0;transform:translateX(300px);}}"
)


def css(extra: str = "") -> str:
    tokens = "".join(f"--{name}:{value};" for name, value in PALETTE.items())
    fills = "".join(f".f-{name}{{fill:var(--{name});}}" for name in PALETTE)
    return f"svg{{{tokens}}}{fills}{FONTS}{extra}{STILL}"


def svg(width: int, height: int, title: str, description: str, style: str, body: list[str]) -> str:
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
        f'height="{height}" role="img" aria-labelledby="t d">',
        f"<title id=\"t\">{escape(title)}</title>",
        f"<desc id=\"d\">{escape(description)}</desc>",
        f"<style>{style}</style>",
        *body,
        "</svg>",
    ])


def t(x: float, y: float, size: float, classes: str, content: str, weight: int = 400) -> str:
    return (
        f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}" text-anchor="start" '
        f'class="{classes}">{escape(content)}</text>'
    )


def rich(x: float, y: float, size: float, classes: str, line_text: str, lead: str | None, lead_weight: int,
         weight: int = 400) -> str:
    """A text line whose first words may be a bold lead, as in the README's "Open to roles in"."""
    if lead and line_text.startswith(lead):
        content = f'<tspan font-weight="{lead_weight}" class="f-ink">{escape(lead)}</tspan>{escape(line_text[len(lead):])}'
    else:
        content = escape(line_text)
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}" class="{classes}">{content}</text>'


def frame(w: float, h: float, inset: float, tick: float) -> list[str]:
    """The paper, then an L-shaped tick at each corner, inset from the edge."""
    parts = [f'<rect x="0" y="0" width="{w:g}" height="{h:g}" rx="8" fill="var(--paper)" stroke="none" stroke-width="1"/>']
    for cx, dx in ((inset, 1), (w - inset, -1)):
        for cy, dy in ((inset, 1), (h - inset, -1)):
            parts.append(line(cx, cy, cx + dx * tick, cy, "var(--rule2)"))
            parts.append(line(cx, cy, cx, cy + dy * tick, "var(--rule2)"))
    return parts


def line(x1: float, y1: float, x2: float, y2: float, stroke: str, extra: str = "") -> str:
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="1"{extra}/>'


def mix(first: tuple, second: tuple, share: float) -> str:
    return oklch(*(a + (b - a) * share for a, b in zip(first, second)))


def point_colour(share: float) -> str:
    """The globe's colour at a height between 0 (bottom) and 1 (top)."""
    low, middle, high = POINT_COLOURS
    return mix(low, middle, share * 2) if share < 0.5 else mix(middle, high, share * 2 - 1)


def globe_points(cx: float, cy: float, radius: float) -> list[str]:
    """A Fibonacci sphere, tilted, front half only: size by depth, colour by height, a sweep delay by x."""
    count, points, found = 760, [], {131, 377, 512}
    tilt_x, tilt_y = 0.38, 0.55
    for index in range(count):
        y = 1 - 2 * (index + 0.5) / count
        ring = math.sqrt(1 - y * y)
        angle = index * math.pi * (3 - math.sqrt(5))
        x, z = ring * math.cos(angle), ring * math.sin(angle)
        y, z = y * math.cos(tilt_x) - z * math.sin(tilt_x), y * math.sin(tilt_x) + z * math.cos(tilt_x)
        x, z = x * math.cos(tilt_y) + z * math.sin(tilt_y), -x * math.sin(tilt_y) + z * math.cos(tilt_y)
        if z <= 0.02:
            continue
        px, py = cx + radius * x, cy - radius * y
        size = 0.8 + 1.5 * z
        opacity = 0.3 + 0.7 * z
        if index in found:
            points.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{size + 1.2:.1f}" fill="var(--accent)"/>')
            continue
        delay = 1.0 + (px - (cx - radius)) / (2 * radius) * 1.4
        points.append(
            f'<circle class="pt" cx="{px:.1f}" cy="{py:.1f}" r="{size:.1f}" opacity="{opacity:.2f}" '
            f'style="--c:{point_colour((y + 1) / 2)};animation-delay:{delay:.2f}s"/>'
        )
    return points


def hero_description() -> str:
    trail = " ".join(f"{label}: {value}." for label, value, _ in HERO_TRAIL)
    return f'{" ".join(HERO_HEADLINE)} {" ".join(HERO_LINES)} {trail}'


def hero_svg() -> str:
    cx, cy, radius = 1010, 190, 150
    body = frame(1200, 380, 16, 22)
    for index, line_text in enumerate(HERO_HEADLINE):
        body.append(t(64, 132 + index * 70, 58, "light f-ink", line_text, weight=300))
    body.append(t(64, 262, 24, "light f-ink2", HERO_LINES[0], weight=300))
    (label_a, value_a, _), (label_b, value_b, _) = HERO_TRAIL
    body += [
        t(64, 320, 16, "sans f-muted", label_a), t(140, 320, 20, "sans f-ink", value_a),
        t(380, 320, 16, "sans f-muted", label_b), t(448, 320, 20, "sans f-accent", value_b),
        *globe_points(cx, cy, radius),
        line(cx - radius, cy - radius, cx - radius, cy + radius, "#f4f8fb", ' class="plane"'),
    ]
    return svg(1200, 380, "Joe: " + " ".join(HERO_HEADLINE), hero_description(), css(HERO_CSS), body)


def card_alt_text(project: dict) -> str:
    return (
        f'{project["name"]}: {project["question"]} {project["reading"]} {" ".join(project["reading_lines"])}. '
        f'{project["limit"]}'
    )


def question_lines(project: dict) -> list[str]:
    lines = wrap(project["question"], 50)
    if len(lines) > 2:
        raise ValueError(f'{project["slug"]}: the question needs {len(lines)} lines at 50 characters, cards hold 2')
    return lines


def card_svg(project: dict) -> str:
    body = frame(CARD_W, CARD_H, 10, 18)
    body.append(t(36, 62, 30, "light f-ink", project["name"]))
    for index, line_text in enumerate(question_lines(project)):
        body.append(t(36, 100 + index * 28, 20, "light f-ink2", line_text, weight=300))
    body.append(t(36, 228, 76, "light f-accent", project["reading"], weight=200))
    # The reading's light digits are about 40 units wide at this size, so its labels start just past it.
    label_x = 36 + len(project["reading"]) * 40 + 22
    for index, label in enumerate(project["reading_lines"]):
        body.append(t(label_x, 196 + index * 26, 19, "light f-ink2", label, weight=300))
    body.append('<circle cx="40" cy="264" r="3" fill="var(--accent)"/>')
    body.append(t(54, 270, 18, "sans f-ink2", project["limit"]))
    x = 36
    for tag in project["tags"]:
        body.append(t(x, 310, 15, "sans f-muted", tag))
        x += len(tag) * 8 + 26
    return svg(CARD_W, CARD_H, project["name"], card_alt_text(project), css(), body)


def link_svg(link: dict) -> str:
    text = f'{link["label"]}: {link["value"]}'
    body = frame(CARD_W, LINK_H, 10, 16)
    body += [t(36, 50, 17, "sans f-muted", link["label"]), t(36, 92, 30, "light f-ink", link["value"], weight=300)]
    return svg(CARD_W, LINK_H, text, text, css(), body)


def section_svg(title: str) -> str:
    """A section heading: the title, then a trail of points that grows toward a lime one."""
    start = 48 + len(title) * 18 + 28
    body = frame(1200, 96, 10, 16) + [t(48, 62, 36, "light f-ink", title, weight=300),
                                      line(start, 50, 1150, 50, "var(--rule2)")]
    for index in range(32):
        share = index / 31
        x = start + share * (1150 - start)
        body.append(f'<circle cx="{x:.1f}" cy="50" r="{1 + share * 1.6:.1f}" fill="{point_colour(share)}"/>')
    body.append('<circle cx="1150" cy="50" r="3.6" fill="var(--accent)"/>')
    return svg(1200, 96, title, title, css(), body)


def panel_alt(panel: dict) -> str:
    parts = [panel["title"] + "."] if panel["title"] else []
    parts += [f"{lead} {words}" if lead else words for lead, words in panel["paragraphs"]]
    return " ".join(parts)


def panel_svg(panel: dict) -> str:
    """A full-width panel. Its height follows its text; figures, when it has them, sit on the right."""
    figures = panel.get("figures", [])
    body, y = [], 72
    if panel["title"]:
        body.append(t(48, 72, 34, "light f-ink", panel["title"]))
        y = 120
    for lead, words in panel["paragraphs"]:
        for line_text in wrap(f"{lead} {words}" if lead else words, 66 if figures else 96):
            body.append(rich(48, y, 22, "light f-ink2", line_text, lead, 600, weight=300))
            y += 34
        y += 14
    if panel.get("foot"):
        body.append(t(48, y + 8, 18, "sans f-accent", panel["foot"]))
        y += 8
    figure_bottom = 0
    for index, (value, label) in enumerate(figures):
        x = 830 + index * 170
        body.append(t(x, 150, 72, "light f-accent", value, weight=200))
        body.append(t(x, 182, 17, "sans f-ink2", label))
        figure_bottom = 182
    height = round(max(y + 36, figure_bottom + 40))
    return svg(1200, height, panel["title"] or "Joe", panel_alt(panel), css(), frame(1200, height, 10, 18) + body)


def every_file() -> dict[str, str]:
    """Every image the README shows, by file name. The look is dark in both modes, so both names get the same image."""
    images = {"hero": hero_svg()}
    images |= {f'card-{project["slug"]}': card_svg(project) for project in PROJECTS}
    images |= {f'link-{link["slug"]}': link_svg(link) for link in LINKS + LOWER_LINKS}
    images |= {name: section_svg(title) for name, title in SECTIONS.items()}
    images |= {name: panel_svg(panel) for name, panel in PANELS.items()}
    return {f"{name}-{theme}.svg": markup for name, markup in images.items() for theme in THEMES}


def main() -> None:
    for name, markup in every_file().items():
        (OUTPUT_FOLDER / name).write_text(markup, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
