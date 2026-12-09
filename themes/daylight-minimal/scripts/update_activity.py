"""Render Daylight Minimal themed profile cards and daily-refreshed GitHub activity visuals."""
import datetime
import json
import os
import textwrap
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BG_CARD = "#ffffff"
BG_SUBTLE = "#f8fafc"
BG_FOOTER = "#f1f5f9"
BORDER_COLOR = "#cbd5e1"
BORDER_SOFT = "#e2e8f0"

EMERALD = "#059669"
EMERALD_TINT = "#ecfdf5"
EMERALD_BORDER = "#6ee7b7"

INDIGO = "#4f46e5"
INDIGO_TINT = "#eef2ff"
INDIGO_BORDER = "#a5b4fc"

TEXT_PRIMARY = "#0f172a"
TEXT_SECONDARY = "#334155"
TEXT_MUTED = "#64748b"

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
    """Create a transparent RGBA light card with optional shaded footer band and anti-aliased border."""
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


def draw_pill(draw, x, y, text, text_font, fill, stroke, text_col, pad_x=18, height=36):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = (bbox[2] - bbox[0]) + pad_x * 2
    draw.rounded_rectangle(
        (x, y, x + width, y + height),
        radius=height // 2,
        fill=fill,
        outline=stroke,
        width=2,
    )
    draw.text((x + width / 2, y + height / 2), text, anchor="mm", font=text_font, fill=text_col)
    return width


def draw_right_pill(draw, right_x, y, text, text_font, fill, stroke, text_col, pad_x=18, height=36):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = (bbox[2] - bbox[0]) + pad_x * 2
    return draw_pill(draw, right_x - width, y, text, text_font, fill, stroke, text_col, pad_x=pad_x, height=height)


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
    draw.text((38, 26), "CONTRIBUTIONS", font=font(17, bold=True), fill=EMERALD)
    draw.text((38, 56), f'{calendar["totalContributions"]:,} contributions', font=font(32, bold=True), fill=TEXT_PRIMARY)
    draw_right_pill(draw, 1162, 48, f"{active} active days", font(18, bold=True),
                    INDIGO_TINT, INDIGO_BORDER, INDIGO, pad_x=20, height=42)

    draw.rounded_rectangle((26, 114, 1174, 362), radius=22, fill=BG_SUBTLE, outline=BORDER_SOFT, width=2)
    cells = []
    palette = ["#6ee7b7", "#10b981", "#6366f1", "#4338ca"]
    previous_month = None
    for column, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            x, y = 62 + column * 20, 156 + row * 22
            count = day["contributionCount"]
            color = "#e2e8f0"
            if count:
                level = sum(count >= threshold for threshold in (4, 10, 20))
                color = palette[level]
                cells.append((x, y))
            draw.rounded_rectangle((x, y, x + 15, y + 16), radius=4, fill=color)
            if row == 0 and date.month != previous_month:
                draw.text((x, 127), date.strftime("%b"), font=font(13), fill=TEXT_MUTED)
                previous_month = date.month

    for row, label in ((1, "M"), (3, "W"), (5, "F")):
        draw.text((38, 155 + row * 22), label, font=font(13), fill=TEXT_MUTED)
    draw.text((44, 326), "Contributions per day", font=font(14), fill=TEXT_MUTED)
    for index, (color, label) in enumerate(zip(["#e2e8f0"] + palette, ["0", "1–3", "4–9", "10–19", "20+"])):
        x = 710 + index * 86
        draw.rounded_rectangle((x, 328, x + 15, 343), radius=4, fill=color)
        draw.text((x + 21, 326), label, font=font(13), fill=TEXT_MUTED)
    draw.text(
        (38, 378),
        f'{days[0]["date"]} — {days[-1]["date"]}  ·  Refreshed daily from GitHub',
        font=font(15),
        fill=TEXT_MUTED,
    )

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
    for key, title, category, description, stages, stack, detail, is_em in PROJECTS:
        accent = EMERALD if is_em else INDIGO
        tint = EMERALD_TINT if is_em else INDIGO_TINT
        border = EMERALD_BORDER if is_em else INDIGO_BORDER

        card, pen = make_card(720, 520, radius=32, footer_y=444)
        pen.text((36, 34), title, font=font(32, bold=True), fill=TEXT_PRIMARY)
        draw_right_pill(pen, 684, 36, category, font(13, bold=True), tint, border, accent, pad_x=16, height=32)

        for line, text in enumerate(textwrap.wrap(description, width=48)):
            pen.text((36, 102 + line * 30), text, font=font(21), fill=TEXT_SECONDARY)

        for index, stage in enumerate(stages):
            x = 36 + index * 226
            pen.rounded_rectangle((x, 248, x + 195, 302), radius=16, fill=tint, outline=border, width=2)
            pen.text((x + 97, 275), stage, anchor="mm", font=font(20, bold=True), fill=accent)
            if index < 2:
                pen.line((x + 199, 275, x + 220, 275), fill=accent, width=2)
                pen.polygon([(x + 223, 275), (x + 215, 271), (x + 215, 279)], fill=accent)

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
    draw_pill(draw, 38, 26, "ABOUT ME", font(14, bold=True), EMERALD_TINT, EMERALD_BORDER, EMERALD, pad_x=16, height=32)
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
    draw_right_pill(draw, 1162, 37, "DAILY SYNC", font(14, bold=True), EMERALD_TINT, EMERALD_BORDER, EMERALD, pad_x=20, height=38)
    image.save(ASSETS / "projects-heading.png")

    image, draw = make_card(1200, 152, radius=34)
    draw_pill(draw, 38, 24, "COMPUTER VISION", font(13, bold=True), INDIGO_TINT, INDIGO_BORDER, INDIGO, pad_x=16, height=30)
    draw.text((38, 66), "Image search, super-resolution, and image quality assessment", font=font(25, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 108), "Explore Content-Based Image Retrieval  →", font=font(19, bold=True), fill=EMERALD)
    image.save(ASSETS / "vision.png")

    image, draw = make_card(1200, 430, radius=34)
    draw_pill(draw, 38, 26, "ENGINEERING FOCUS", font(14, bold=True), EMERALD_TINT, EMERALD_BORDER, EMERALD, pad_x=16, height=32)
    columns = [
        ("Applied AI", ["Multilingual voice experiences", "Document-based assistance", "Computer vision and image search"], True),
        ("AI Engineering", ["Retrieval and grounding", "Agents, MCP, and tool integration", "APIs, streaming, semantic caching"], False),
        ("AI / LLM Ops", ["Model and response evaluation", "Deployment and CI/CD", "Traces, metrics, and data quality"], True),
    ]
    for index, (title, lines, is_em) in enumerate(columns):
        x = 38 + index * 380
        draw.rounded_rectangle((x, 74, x + 360, 318), radius=22, fill=BG_SUBTLE, outline=BORDER_SOFT, width=2)
        draw.text((x + 24, 94), title, font=font(24, bold=True), fill=TEXT_PRIMARY)
        draw.line((x + 24, 134, x + 336, 134), fill=EMERALD if is_em else INDIGO, width=3)
        y = 154
        for line in lines:
            for wrapped in textwrap.wrap(line, width=27):
                draw.text((x + 24, y), wrapped, font=font(18), fill=TEXT_SECONDARY)
                y += 25
            y += 10
    pill_x = 38
    for label, is_em in [
        ("Python", True), ("TypeScript", True), ("FastAPI", True),
        ("Vertex AI", False), ("OpenTelemetry", False), ("Prometheus", False),
    ]:
        w = draw_pill(
            draw, pill_x, 348, label, font(17, bold=True),
            EMERALD_TINT if is_em else INDIGO_TINT,
            EMERALD_BORDER if is_em else INDIGO_BORDER,
            EMERALD if is_em else INDIGO,
            pad_x=20, height=42,
        )
        pill_x += w + 14
    image.save(ASSETS / "engineering.png")

    image, draw = make_card(1200, 112, radius=32)
    draw.text((38, 24), "CERTIFICATIONS & BADGES", font=font(26, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 64), "Verified cloud, Agentic AI, and data certifications & learning profiles.", font=font(17), fill=TEXT_MUTED)
    draw_right_pill(draw, 1162, 37, "VERIFIED CREDENTIALS", font(14, bold=True), INDIGO_TINT, INDIGO_BORDER, INDIGO, pad_x=20, height=38)
    image.save(ASSETS / "certifications-heading.png")

    for key, category, title, pill_text, lines, footer, is_em in BADGES:
        accent = EMERALD if is_em else INDIGO
        tint = EMERALD_TINT if is_em else INDIGO_TINT
        border = EMERALD_BORDER if is_em else INDIGO_BORDER
        card, draw = make_card(388, 290, radius=28, footer_y=226)
        draw.text((24, 22), category, font=font(13, bold=True), fill=accent)
        draw.text((24, 44), title, font=font(26, bold=True), fill=TEXT_PRIMARY)
        draw_pill(draw, 24, 98, pill_text, font(15, bold=True), tint, border, accent, pad_x=16, height=34)
        for idx, line in enumerate(lines):
            draw.text((24, 152 + idx * 28), line, font=font(16), fill=TEXT_SECONDARY)
        draw.text((24, 246), footer, font=font(16, bold=True), fill=accent)
        card.save(ASSETS / f"badge-{key}.png")

    image, draw = make_card(1200, 148, radius=34)
    draw_pill(draw, 38, 20, "HONOR & AWARD", font(13, bold=True), EMERALD_TINT, EMERALD_BORDER, EMERALD, pad_x=14, height=28)
    draw.text((38, 58), "Newcomer of the Year  ·  L&T SuFin", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 98), "May 2025  ·  Outstanding contribution & engineering performance", font=font(17), fill=TEXT_SECONDARY)
    draw.line((612, 22, 612, 126), fill=BORDER_SOFT, width=2)
    draw_pill(draw, 642, 20, "HACKATHON", font(13, bold=True), INDIGO_TINT, INDIGO_BORDER, INDIGO, pad_x=14, height=28)
    draw.text((642, 58), "Agentic AI Day  ·  Hack2skill", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((642, 98), "Jul 2025  ·  Credential ID 2025H2S06AID-F00690", font=font(17), fill=TEXT_SECONDARY)
    image.save(ASSETS / "recognition.png")

    image, draw = make_card(1200, 112, radius=32)
    draw.text((38, 22), "Explore all repositories  →", font=font(25, bold=True), fill=EMERALD)
    draw.text((38, 64), "Applied AI · Agents · AI / LLM Ops · Computer vision", font=font(17), fill=TEXT_SECONDARY)
    draw_right_pill(draw, 1162, 37, "GITHUB.COM/SANKETP27", font(13, bold=True), EMERALD_TINT, EMERALD_BORDER, EMERALD, pad_x=18, height=36)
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
