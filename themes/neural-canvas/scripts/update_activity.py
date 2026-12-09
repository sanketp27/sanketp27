"""Render Neural Canvas themed profile cards (with neural motifs) and daily-refreshed GitHub visuals."""
import datetime
import json
import os
import textwrap
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BG_CARD = "#0c1220"
BG_SUBTLE = "#070b14"
BG_FOOTER = "#11192b"
BORDER_COLOR = "#243554"
BORDER_SOFT = "#19253d"

ACCENT_1 = "#818cf8"
ACCENT_2 = "#2dd4bf"

TEXT_PRIMARY = "#f8fafc"
TEXT_SECONDARY = "#cbd5e1"
TEXT_MUTED = "#94a3b8"

QUERY = """{ user(login: "sanketp27") { contributionsCollection {
  contributionCalendar { totalContributions weeks {
    contributionDays { date contributionCount }
  } }
} }
nischay: repository(owner: "vyavahareyash", name: "nischay") {
  stargazerCount pushedAt primaryLanguage { name }
}
aiden: repository(owner: "sanketp27", name: "AIDEN") {
  stargazerCount pushedAt primaryLanguage { name }
}
quality: repository(owner: "sanketp27", name: "data_quality_monitor") {
  stargazerCount pushedAt primaryLanguage { name }
}
}"""


def font(size, bold=False):
    candidates = (
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf")
        if bold
        else ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf")
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def make_card(width, height, radius=34, border_width=2, footer_y=None):
    scale = 4
    sw, sh = width * scale, height * scale
    sr = radius * scale

    surface = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(surface)
    sdraw.rounded_rectangle((0, 0, sw - 1, sh - 1), radius=sr, fill=BG_CARD)
    if footer_y is not None:
        fy = footer_y * scale
        sdraw.rectangle((0, fy, sw, sh), fill=BG_FOOTER)
        sdraw.line((0, fy, sw, fy), fill=BORDER_SOFT, width=scale)
    sdraw.rounded_rectangle(
        (0, 0, sw - 1, sh - 1),
        radius=sr,
        outline=BORDER_COLOR,
        width=border_width * scale,
    )

    mask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, sw - 1, sh - 1), radius=sr, fill=255)

    card = surface.resize((width, height), Image.Resampling.LANCZOS)
    card.putalpha(mask.resize((width, height), Image.Resampling.LANCZOS))
    return card, ImageDraw.Draw(card)


def hex_rgba(hex_color, alpha):
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(alpha * 255))


def draw_synaptic_node(draw, x, y, r, accent):
    draw.ellipse((x - r, y - r, x + r, y + r), fill=BG_CARD, outline=accent, width=2)
    ir = max(2, r * 0.4)
    draw.ellipse((x - ir, y - ir, x + ir, y + ir), fill=accent)


def draw_neural_cluster(base_img, origin_x, origin_y, scale=1.0, alpha=0.32):
    overlay = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    layers = [
        [(0, 18), (0, 66)],
        [(56, 0), (56, 42), (56, 84)],
        [(112, 18), (112, 66)],
        [(162, 42)],
    ]
    pts = [[(origin_x + px * scale, origin_y + py * scale) for px, py in layer] for layer in layers]
    for li in range(len(pts) - 1):
        col = hex_rgba(ACCENT_1 if li % 2 == 0 else ACCENT_2, alpha * 0.72)
        for p1 in pts[li]:
            for p2 in pts[li + 1]:
                odraw.line((p1[0], p1[1], p2[0], p2[1]), fill=col, width=1)
    for li, layer in enumerate(pts):
        hx = ACCENT_1 if li % 2 == 0 else ACCENT_2
        r = 5.2 * scale
        for x, y in layer:
            odraw.ellipse((x - r, y - r, x + r, y + r), fill=BG_CARD, outline=hex_rgba(hx, min(1.0, alpha * 1.45)), width=2)
            ir = r * 0.4
            odraw.ellipse((x - ir, y - ir, x + ir, y + ir), fill=hex_rgba(hx, min(1.0, alpha * 1.65)))
    base_img.alpha_composite(overlay)


def draw_synapse_lead(draw, x1, x2, y, accent, nodes=3):
    draw.line((x1, y, x2, y), fill=BORDER_COLOR, width=2)
    step = (x2 - x1) / (nodes + 1)
    for i in range(1, nodes + 1):
        nx = x1 + step * i
        draw_synaptic_node(draw, nx, y, 5, accent if i % 2 == 1 else ACCENT_2)


def draw_pill(draw, x, y, text, text_font, accent, pad_x=18, height=36):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = (bbox[2] - bbox[0]) + pad_x * 2
    draw.rounded_rectangle(
        (x, y, x + width, y + height),
        radius=height // 2,
        fill=BG_SUBTLE,
        outline=accent,
        width=2,
    )
    draw.text((x + width / 2, y + height / 2), text, anchor="mm", font=text_font, fill=TEXT_PRIMARY)
    return width


def draw_right_pill(draw, right_x, y, text, text_font, accent, pad_x=18, height=36):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = (bbox[2] - bbox[0]) + pad_x * 2
    return draw_pill(draw, right_x - width, y, text, text_font, accent, pad_x=pad_x, height=height)


def rgba_to_gif_frame(rgba_image):
    alpha = rgba_image.getchannel("A")
    rgb = Image.new("RGB", rgba_image.size, BG_CARD)
    rgb.paste(rgba_image, mask=alpha)
    paletted = rgb.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    transparent_mask = alpha.point(lambda a: 255 if a < 128 else 0)
    paletted.paste(255, mask=transparent_mask)
    return paletted


def render(calendar):
    weeks = calendar["weeks"]
    days = [day for week in weeks for day in week["contributionDays"]]
    active = sum(day["contributionCount"] > 0 for day in days)

    canvas, draw = make_card(1200, 420, radius=34)
    draw.text((38, 26), "CONTRIBUTIONS", font=font(17, bold=True), fill=ACCENT_1)
    draw.text((38, 56), f'{calendar["totalContributions"]:,} contributions', font=font(32, bold=True), fill=TEXT_PRIMARY)
    draw_synapse_lead(draw, 560, 965, 69, ACCENT_2, nodes=5)
    draw_right_pill(draw, 1162, 48, f"{active} active days", font(18, bold=True), ACCENT_2, pad_x=20, height=42)

    draw.rounded_rectangle((26, 114, 1174, 362), radius=22, fill=BG_SUBTLE, outline=BORDER_SOFT, width=2)
    cells = []
    heat = ['#162038', '#5eead4', '#14b8a6', '#818cf8', '#4f46e5']
    previous_month = None
    for column, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            x, y = 62 + column * 20, 156 + row * 22
            count = day["contributionCount"]
            color = heat[0]
            if count:
                level = sum(count >= threshold for threshold in (4, 10, 20)) + 1
                color = heat[level]
                cells.append((x, y))
            draw.rounded_rectangle((x, y, x + 15, y + 16), radius=4, fill=color)
            if row == 0 and date.month != previous_month:
                draw.text((x, 127), date.strftime("%b"), font=font(13), fill=TEXT_MUTED)
                previous_month = date.month

    for row, label in ((1, "M"), (3, "W"), (5, "F")):
        draw.text((38, 155 + row * 22), label, font=font(13), fill=TEXT_MUTED)
    draw.text((44, 326), "Contributions per day", font=font(14), fill=TEXT_MUTED)
    for index, (color, label) in enumerate(zip(heat, ["0", "1–3", "4–9", "10–19", "20+"])):
        x = 710 + index * 86
        draw.rounded_rectangle((x, 328, x + 15, 343), radius=4, fill=color)
        draw.text((x + 21, 326), label, font=font(13), fill=TEXT_MUTED)
    draw.text(
        (38, 378),
        f'{days[0]["date"]} — {days[-1]["date"]}  ·  Refreshed daily from GitHub',
        font=font(15),
        fill=TEXT_MUTED,
    )
    draw_synaptic_node(draw, 1152, 388, 5, ACCENT_1)

    ASSETS.mkdir(exist_ok=True)
    canvas.save(ASSETS / "contributions.png")

    frames = []
    for column in range(len(weeks)):
        frame = canvas.copy()
        pen = ImageDraw.Draw(frame)
        for x, y in cells:
            if (x - 62) // 20 == column:
                pen.rounded_rectangle((x - 2, y - 2, x + 17, y + 18), radius=5, outline=TEXT_PRIMARY, width=2)
        frames.append(rgba_to_gif_frame(frame))

    frames[0].save(
        ASSETS / "contributions.gif",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        transparency=255,
        disposal=2,
        optimize=True,
    )


PROJECTS = [
    ("nischay", "Nischay", "VOICE · APPLIED AI",
     "Explain coding solutions in your own language. Practise the interview-English version and get feedback.",
     ["Speak", "Clarify", "Practise"], "Gemini / Sarvam",
     "Reasoning  ·  Pseudocode  ·  Spoken feedback", True),
    ("fillwise", "Fillwise", "RETRIEVAL · GROUNDING",
     "Draft job application answers from your resume and documents. Review, edit, and reuse your answers.",
     ["Retrieve", "Draft", "Review"], "TypeScript / IndexedDB",
     "Semantic cache  ·  Local storage  ·  User review", False),
    ("aiden", "AIDEN", "AGENTS · LLM OPS",
     "Coordinate tasks, calendars, notes, and files with agents. Stream tool calls and trace each handoff.",
     ["Route", "Execute", "Observe"], "ADK / Vertex AI / MCP",
     "Cloud Run  ·  CI/CD  ·  Traces  ·  Metrics", True),
    ("quality", "Data Quality Monitor", "DATA · WORKFLOWS",
     "A multi-agent data quality pipeline built with LangGraph and Claude.",
     ["Data", "Agents", "Quality"], "LangGraph / Claude",
     "Agent orchestration  ·  Data pipelines", False),
]


def render_projects(data):
    for key, title, category, description, stages, stack, detail, is_first in PROJECTS:
        accent = ACCENT_1 if is_first else ACCENT_2
        card, pen = make_card(720, 520, radius=32, footer_y=444)
        draw_neural_cluster(card, 540, 332, scale=0.92, alpha=0.24)
        pen = ImageDraw.Draw(card)

        pen.text((36, 34), title, font=font(32, bold=True), fill=TEXT_PRIMARY)
        draw_right_pill(pen, 684, 36, category, font(13, bold=True), accent, pad_x=16, height=32)

        for line, text in enumerate(textwrap.wrap(description, width=48)):
            pen.text((36, 102 + line * 30), text, font=font(21), fill=TEXT_SECONDARY)

        for index, stage in enumerate(stages):
            x = 36 + index * 226
            pen.rounded_rectangle((x, 248, x + 195, 302), radius=16, fill=BG_SUBTLE, outline=accent, width=2)
            pen.text((x + 97, 275), stage, anchor="mm", font=font(20, bold=True), fill=TEXT_PRIMARY)
            if index > 0:
                draw_synaptic_node(pen, x, 275, 4.5, accent)
            if index < 2:
                draw_synaptic_node(pen, x + 195, 275, 4.5, accent)
                pen.line((x + 200, 275, x + 221, 275), fill=accent, width=2)
                pen.ellipse((x + 208, 272, x + 214, 278), fill=accent)

        pen.text((36, 338), stack, font=font(20, bold=True), fill=accent)
        pen.text((36, 378), detail, font=font(19), fill=TEXT_SECONDARY)

        metadata = None if key == "fillwise" else data[key]
        status = "Private project"
        if metadata:
            stars = metadata["stargazerCount"]
            star_label = "star" if stars == 1 else "stars"
            language = (metadata["primaryLanguage"] or {}).get("name", "Mixed")
            date = (metadata["pushedAt"] or "")[:10] or "unavailable"
            status = f"{stars} {star_label}  ·  {language}  ·  Pushed {date}"
        pen.text((36, 470), status, font=font(18, bold=True), fill=TEXT_MUTED)
        draw_synaptic_node(pen, 682, 482, 5, accent)
        card.save(ASSETS / f"project-{key}.png")


BADGES = [
    ("mslearn", "MICROSOFT CERTIFIED", "Azure AI & Data", "AI-103  ·  AI-900  ·  DP-900",
     ["AI Apps & Agents Associate", "121 Badges  ·  35 Trophies"],
     "Microsoft Learn  ·  View profile  →", True),
    ("nvidia-oracle", "NVIDIA & ORACLE", "Agentic & Gen AI", "NVIDIA  ·  OCI  ·  Vector DB",
     ["Certified Prof. – Agentic AI", "OCI Gen AI & AI Vector Search"],
     "Credly  ·  View credential  →", False),
    ("google", "GOOGLE CLOUD & DEV", "Google Skills & Dev", "23 Skill  ·  23 Dev Badges",
     ["Diamond League  ·  Cloud Innovator", "Gemini Agent Ready  ·  NIM on GKE"],
     "Google Skills  ·  View profile  →", True),
]


def render_sections():
    ASSETS.mkdir(exist_ok=True)

    image, draw = make_card(1200, 320, radius=34)
    draw_neural_cluster(image, 985, 28, scale=1.05, alpha=0.36)
    draw = ImageDraw.Draw(image)
    draw_pill(draw, 38, 26, "ABOUT ME", font(14, bold=True), ACCENT_1, pad_x=16, height=32)
    draw.text((38, 74), "Sanket Patil  ·  AI Engineer at L&T", font=font(30, bold=True), fill=TEXT_PRIMARY)
    paragraphs = [
        "I build applications around language models, retrieval, and agents — from multilingual interview coaching to document-grounded answers and assistants that coordinate tools.",
        "My focus is Applied AI, AI Engineering, and AI/LLM Ops, with an interest in evaluation, deployment, observability, and reliable data pipelines.",
    ]
    y = 128
    for paragraph in paragraphs:
        for line in textwrap.wrap(paragraph, width=92):
            draw.text((38, y), line, font=font(21), fill=TEXT_SECONDARY)
            y += 30
        y += 12
    image.save(ASSETS / "about.png")

    image, draw = make_card(1200, 112, radius=32)
    draw.text((38, 24), "SELECTED PROJECTS", font=font(26, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 64), "Repository stars, primary language, and push dates refresh daily.", font=font(17), fill=TEXT_MUTED)
    draw_synapse_lead(draw, 790, 1005, 56, ACCENT_1, nodes=3)
    draw_right_pill(draw, 1162, 37, "DAILY SYNC", font(14, bold=True), ACCENT_1, pad_x=20, height=38)
    image.save(ASSETS / "projects-heading.png")

    image, draw = make_card(1200, 152, radius=34)
    draw_neural_cluster(image, 980, 32, scale=1.05, alpha=0.42)
    draw = ImageDraw.Draw(image)
    draw_pill(draw, 38, 24, "COMPUTER VISION", font(13, bold=True), ACCENT_2, pad_x=16, height=30)
    draw.text((38, 66), "Image search, super-resolution, and image quality assessment", font=font(25, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 108), "Explore Content-Based Image Retrieval  →", font=font(19, bold=True), fill=ACCENT_1)
    image.save(ASSETS / "vision.png")

    image, draw = make_card(1200, 430, radius=34)
    draw_neural_cluster(image, 990, 332, scale=0.78, alpha=0.34)
    draw = ImageDraw.Draw(image)
    draw_synapse_lead(draw, 245, 960, 42, ACCENT_1, nodes=5)
    draw_pill(draw, 38, 26, "ENGINEERING FOCUS", font(14, bold=True), ACCENT_1, pad_x=16, height=32)
    for bridge_x in (398, 778):
        for by in (165, 235):
            draw.line((bridge_x, by, bridge_x + 20, by), fill=ACCENT_2, width=2)
            draw_synaptic_node(draw, bridge_x + 10, by, 4.5, ACCENT_2)
    columns = [
        ("Applied AI", ["Multilingual voice experiences", "Document-based assistance", "Computer vision and image search"], True),
        ("AI Engineering", ["Retrieval and grounding", "Agents, MCP, and tool integration", "APIs, streaming, semantic caching"], False),
        ("AI / LLM Ops", ["Model and response evaluation", "Deployment and CI/CD", "Traces, metrics, and data quality"], True),
    ]
    for index, (title, lines, is_first) in enumerate(columns):
        x = 38 + index * 380
        draw.rounded_rectangle((x, 74, x + 360, 318), radius=22, fill=BG_SUBTLE, outline=BORDER_SOFT, width=2)
        draw.text((x + 24, 94), title, font=font(24, bold=True), fill=TEXT_PRIMARY)
        draw_synaptic_node(draw, x + 332, 108, 5, ACCENT_1 if is_first else ACCENT_2)
        draw.line((x + 24, 134, x + 336, 134), fill=ACCENT_1 if is_first else ACCENT_2, width=3)
        y = 154
        for line in lines:
            for wrapped in textwrap.wrap(line, width=27):
                draw.text((x + 24, y), wrapped, font=font(18), fill=TEXT_SECONDARY)
                y += 25
            y += 10
    pill_x = 38
    for label, is_first in [
        ("Python", True), ("TypeScript", True), ("FastAPI", True),
        ("Vertex AI", False), ("OpenTelemetry", False), ("Prometheus", False),
    ]:
        w = draw_pill(draw, pill_x, 348, label, font(17, bold=True), ACCENT_1 if is_first else ACCENT_2, pad_x=20, height=42)
        pill_x += w + 14
    image.save(ASSETS / "engineering.png")

    image, draw = make_card(1200, 112, radius=32)
    draw.text((38, 24), "CERTIFICATIONS & BADGES", font=font(26, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 64), "Verified cloud, Agentic AI, and data certifications & learning profiles.", font=font(17), fill=TEXT_MUTED)
    draw_synapse_lead(draw, 740, 915, 56, ACCENT_2, nodes=3)
    draw_right_pill(draw, 1162, 37, "VERIFIED CREDENTIALS", font(14, bold=True), ACCENT_2, pad_x=20, height=38)
    image.save(ASSETS / "certifications-heading.png")

    for key, category, title, pill_text, lines, footer, is_first in BADGES:
        accent = ACCENT_1 if is_first else ACCENT_2
        card, draw = make_card(388, 290, radius=28, footer_y=226)
        draw_neural_cluster(card, 278, 16, scale=0.56, alpha=0.30)
        draw = ImageDraw.Draw(card)
        draw.text((24, 22), category, font=font(13, bold=True), fill=accent)
        draw.text((24, 44), title, font=font(26, bold=True), fill=TEXT_PRIMARY)
        draw_pill(draw, 24, 98, pill_text, font(15, bold=True), accent, pad_x=16, height=34)
        for idx, line in enumerate(lines):
            draw.text((24, 152 + idx * 28), line, font=font(16), fill=TEXT_SECONDARY)
        draw.text((24, 246), footer, font=font(16, bold=True), fill=accent)
        draw_synaptic_node(draw, 356, 258, 4.5, accent)
        card.save(ASSETS / f"badge-{key}.png")

    image, draw = make_card(1200, 148, radius=34)
    draw_neural_cluster(image, 995, 28, scale=0.96, alpha=0.28)
    draw = ImageDraw.Draw(image)
    draw_pill(draw, 38, 20, "HONOR & AWARD", font(13, bold=True), ACCENT_1, pad_x=14, height=28)
    draw.text((38, 58), "Newcomer of the Year  ·  L&T SuFin", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 98), "May 2025  ·  Outstanding contribution & engineering performance", font=font(17), fill=TEXT_SECONDARY)
    draw.line((612, 22, 612, 126), fill=BORDER_SOFT, width=2)
    draw_synaptic_node(draw, 612, 74, 6, ACCENT_1)
    draw_pill(draw, 642, 20, "HACKATHON", font(13, bold=True), ACCENT_2, pad_x=14, height=28)
    draw.text((642, 58), "Agentic AI Day  ·  Hack2skill", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((642, 98), "Jul 2025  ·  Credential ID 2025H2S06AID-F00690", font=font(17), fill=TEXT_SECONDARY)
    image.save(ASSETS / "recognition.png")

    image, draw = make_card(1200, 112, radius=32)
    draw.text((38, 22), "Explore all repositories  →", font=font(25, bold=True), fill=ACCENT_1)
    draw.text((38, 64), "Applied AI · Agents · AI / LLM Ops · Computer vision", font=font(17), fill=TEXT_SECONDARY)
    draw_synapse_lead(draw, 680, 915, 55, ACCENT_1, nodes=3)
    draw_right_pill(draw, 1162, 37, "GITHUB.COM/SANKETP27", font(13, bold=True), ACCENT_1, pad_x=18, height=36)
    image.save(ASSETS / "repositories.png")


def main():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "Content-Type": "application/json",
            "User-Agent": "sanketp27-profile",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    render(result["data"]["user"]["contributionsCollection"]["contributionCalendar"])
    render_projects(result["data"])
    render_sections()


if __name__ == "__main__":
    main()
