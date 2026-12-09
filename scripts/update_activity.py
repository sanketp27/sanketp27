"""Render rounded-edge profile cards and daily-refreshed GitHub activity visuals."""
import datetime
import json
import os
import textwrap
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont

from banner import render_banner
from tiles import render_all_tiles

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BG_CARD = "#111c2c"
BG_INNER = "#0d1522"
BORDER_COLOR = "#26364b"
CYAN = "#22d3ee"
VIOLET = "#a78bfa"
TEXT_PRIMARY = "#f8fafc"
TEXT_SECONDARY = "#cbd5e1"
TEXT_MUTED = "#94a3b8"

QUERY = """{ user(login: "sanketp27") { contributionsCollection {
  contributionCalendar { totalContributions weeks {
    contributionDays { date contributionCount }
  } }
}
repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
  totalCount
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


def make_card(width, height, radius=34, border_width=2):
    """Create a transparent RGBA card with anti-aliased rounded corners and border."""
    scale = 4
    sw, sh = width * scale, height * scale
    sr = radius * scale

    surface = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(surface)
    sdraw.rounded_rectangle(
        (0, 0, sw - 1, sh - 1),
        radius=sr,
        fill=BG_CARD,
        outline=BORDER_COLOR,
        width=border_width * scale,
    )

    mask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, sw - 1, sh - 1),
        radius=sr,
        fill=255,
    )

    card = surface.resize((width, height), Image.Resampling.LANCZOS)
    card.putalpha(mask.resize((width, height), Image.Resampling.LANCZOS))
    return card, ImageDraw.Draw(card)


def draw_pill(draw, x, y, text, text_font, accent, fill=BG_INNER, pad_x=18, height=38):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    text_w = bbox[2] - bbox[0]
    width = text_w + pad_x * 2
    draw.rounded_rectangle(
        (x, y, x + width, y + height),
        radius=height // 2,
        fill=fill,
        outline=accent,
        width=2,
    )
    draw.text((x + width / 2, y + height / 2), text, anchor="mm", font=text_font, fill=TEXT_PRIMARY)
    return width


def draw_right_pill(draw, right_x, y, text, text_font, accent, fill=BG_INNER, pad_x=18, height=38):
    bbox = draw.textbbox((0, 0), text, font=text_font)
    width = (bbox[2] - bbox[0]) + pad_x * 2
    return draw_pill(draw, right_x - width, y, text, text_font, accent, fill=fill, pad_x=pad_x, height=height)


def rgba_to_gif_frame(rgba_image):
    """Convert an RGBA rounded card into an indexed GIF frame preserving transparent corners."""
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
    draw.text((38, 28), "CONTRIBUTIONS", font=font(18, bold=True), fill=CYAN)
    draw.text((38, 58), f'{calendar["totalContributions"]:,} contributions', font=font(32, bold=True), fill=TEXT_PRIMARY)
    draw.text((1162, 74), f"{active} active days", anchor="rm", font=font(22, bold=True), fill=VIOLET)

    draw.rounded_rectangle((26, 114, 1174, 362), radius=22, fill="#edf2f7")
    cells = []
    palette = ["#0891b2", "#0369a1", "#7c3aed", "#4c1d95"]
    previous_month = None
    for column, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            x, y = 62 + column * 20, 156 + row * 22
            count = day["contributionCount"]
            color = "#cbd5e1"
            if count:
                level = sum(count >= threshold for threshold in (4, 10, 20))
                color = palette[level]
                cells.append((x, y))
            draw.rounded_rectangle((x, y, x + 15, y + 16), radius=4, fill=color)
            if row == 0 and date.month != previous_month:
                draw.text((x, 129), date.strftime("%b"), font=font(14), fill="#334155")
                previous_month = date.month

    for row, label in ((1, "M"), (3, "W"), (5, "F")):
        draw.text((36, 155 + row * 22), label, font=font(13), fill="#475569")
    draw.text((44, 328), "Contributions per day", font=font(15), fill="#334155")
    for index, (color, label) in enumerate(zip(["#cbd5e1"] + palette, ["0", "1–3", "4–9", "10–19", "20+"])):
        x = 710 + index * 86
        draw.rounded_rectangle((x, 328, x + 15, 343), radius=4, fill=color)
        draw.text((x + 21, 327), label, font=font(13), fill="#334155")
    draw.text(
        (38, 378),
        f'{days[0]["date"]} — {days[-1]["date"]}  ·  Refreshed daily from GitHub',
        font=font(15),
        fill=TEXT_SECONDARY,
    )

    ASSETS.mkdir(exist_ok=True)
    canvas.save(ASSETS / "contributions.png")

    frames = []
    for column in range(len(weeks)):
        frame = canvas.copy()
        pen = ImageDraw.Draw(frame)
        for x, y in cells:
            if (x - 62) // 20 == column:
                pen.rounded_rectangle((x - 2, y - 2, x + 17, y + 18), radius=5, outline="#0f172a", width=2)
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
    ("nischay", "Nischay", "VOICE + APPLIED AI",
     "Explain coding solutions in your own language. Practise the interview-English version and get feedback.",
     ["Speak", "Clarify", "Practise"], "Gemini / Sarvam",
     "Reasoning  ·  Pseudocode  ·  Spoken feedback", CYAN),
    ("fillwise", "Fillwise", "RETRIEVAL + GROUNDING",
     "Draft job application answers from your resume and documents. Review, edit, and reuse your answers.",
     ["Retrieve", "Draft", "Review"], "TypeScript / IndexedDB",
     "Semantic cache  ·  Local storage  ·  User review", VIOLET),
    ("aiden", "AIDEN", "AGENTS + AI / LLM OPS",
     "Coordinate tasks, calendars, notes, and files with agents. Stream tool calls and trace each handoff.",
     ["Route", "Execute", "Observe"], "ADK / Vertex AI / MCP",
     "Cloud Run  ·  CI/CD  ·  Traces  ·  Metrics", CYAN),
    ("quality", "Data Quality Monitor", "DATA + AGENT WORKFLOWS",
     "A multi-agent data quality pipeline built with LangGraph and Claude.",
     ["Data", "Agents", "Quality"], "LangGraph / Claude",
     "Agent orchestration  ·  Data pipelines", VIOLET),
]


def render_projects(data):
    for key, title, category, description, stages, stack, detail, accent in PROJECTS:
        card, pen = make_card(720, 520, radius=32)
        pen.rounded_rectangle((32, 32, 38, 96), radius=3, fill=accent)
        pen.text((54, 30), category, font=font(16, bold=True), fill=accent)
        pen.text((52, 60), title, font=font(34, bold=True), fill=TEXT_PRIMARY)

        for line, text in enumerate(textwrap.wrap(description, width=48)):
            pen.text((36, 122 + line * 30), text, font=font(22), fill=TEXT_SECONDARY)

        for index, stage in enumerate(stages):
            x = 36 + index * 226
            pen.rounded_rectangle((x, 268, x + 195, 322), radius=14, fill=BG_INNER, outline=accent, width=2)
            pen.text((x + 97, 295), stage, anchor="mm", font=font(21, bold=True), fill=TEXT_PRIMARY)
            if index < 2:
                pen.line((x + 199, 295, x + 222, 295), fill=accent, width=2)
                pen.polygon([(x + 222, 295), (x + 215, 291), (x + 215, 299)], fill=accent)

        pen.text((36, 352), stack, font=font(20, bold=True), fill=accent)
        pen.text((36, 392), detail, font=font(19), fill=TEXT_SECONDARY)
        pen.line((36, 448, 684, 448), fill=BORDER_COLOR, width=1)

        metadata = None if key == "fillwise" else data[key]
        status = "Private project"
        if metadata:
            stars = metadata["stargazerCount"]
            star_label = "star" if stars == 1 else "stars"
            language = (metadata["primaryLanguage"] or {}).get("name", "Mixed")
            date = (metadata["pushedAt"] or "")[:10] or "unavailable"
            status = f"{stars} {star_label}  ·  {language}  ·  Pushed {date}"
        pen.text((36, 470), status, font=font(18), fill=TEXT_MUTED)
        card.save(ASSETS / f"project-{key}.png")


BADGES = [
    ("mslearn", "MICROSOFT CERTIFIED", "Azure AI & Data", "AI-103  ·  AI-900  ·  DP-900",
     ["AI Apps & Agents Associate", "121 Badges  ·  35 Trophies"],
     "Microsoft Learn  ·  View profile  →", CYAN),
    ("nvidia-oracle", "NVIDIA & ORACLE", "Agentic & Gen AI", "NVIDIA  ·  OCI  ·  Vector DB",
     ["Certified Prof. – Agentic AI", "OCI Gen AI & AI Vector Search"],
     "Credly  ·  View credential  →", VIOLET),
    ("google", "GOOGLE CLOUD & DEV", "Google Skills & Dev", "23 Skill  ·  23 Dev Badges",
     ["Diamond League  ·  Cloud Innovator", "Gemini Agent Ready  ·  NIM on GKE"],
     "Google Skills  ·  View profile  →", CYAN),
]


def render_sections():
    ASSETS.mkdir(exist_ok=True)

    image, draw = make_card(1200, 315, radius=34)
    draw.text((38, 28), "ABOUT ME", font=font(18, bold=True), fill=CYAN)
    draw.text((38, 62), "Sanket Patil  ·  AI Engineer at L&T", font=font(30, bold=True), fill=TEXT_PRIMARY)
    paragraphs = [
        "I build applications around language models, retrieval, and agents — from multilingual interview coaching to document-grounded answers and assistants that coordinate tools.",
        "My focus is Applied AI, AI Engineering, and AI/LLM Ops, with an interest in evaluation, deployment, observability, and reliable data pipelines.",
    ]
    y = 118
    for paragraph in paragraphs:
        for line in textwrap.wrap(paragraph, width=92):
            draw.text((38, y), line, font=font(21), fill=TEXT_SECONDARY)
            y += 30
        y += 14
    image.save(ASSETS / "about.png")

    image, draw = make_card(1200, 108, radius=32)
    draw.text((38, 22), "SELECTED PROJECTS", font=font(26, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 64), "Repository stars, primary language, and push dates refresh daily.", font=font(17), fill=TEXT_MUTED)
    draw_right_pill(draw, 1162, 35, "DAILY SYNC", font(14, bold=True), CYAN, pad_x=20, height=38)
    image.save(ASSETS / "projects-heading.png")

    image, draw = make_card(1200, 148, radius=34)
    draw.text((38, 24), "COMPUTER VISION", font=font(17, bold=True), fill=VIOLET)
    draw.text((38, 56), "Image search, super-resolution, and image quality assessment", font=font(25, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 102), "Explore Content-Based Image Retrieval  →", font=font(19, bold=True), fill=CYAN)
    image.save(ASSETS / "vision.png")

    image, draw = make_card(1200, 420, radius=34)
    draw.text((38, 28), "ENGINEERING FOCUS", font=font(18, bold=True), fill=CYAN)
    columns = [
        ("Applied AI", ["Multilingual voice experiences", "Document-based assistance", "Computer vision and image search"]),
        ("AI Engineering", ["Retrieval and grounding", "Agents, MCP, and tool integration", "APIs, streaming, semantic caching"]),
        ("AI / LLM Ops", ["Model and response evaluation", "Deployment and CI/CD", "Traces, metrics, and data quality"]),
    ]
    for index, (title, lines) in enumerate(columns):
        x = 38 + index * 386
        draw.text((x, 74), title, font=font(26, bold=True), fill=TEXT_PRIMARY)
        draw.line((x, 118, x + 338, 118), fill=VIOLET if index == 2 else CYAN, width=3)
        y = 142
        for line in lines:
            for wrapped in textwrap.wrap(line, width=29):
                draw.text((x, y), wrapped, font=font(19), fill=TEXT_SECONDARY)
                y += 26
            y += 12
    draw.line((38, 322, 1162, 322), fill=BORDER_COLOR, width=2)
    pill_x = 38
    for label, accent in [
        ("Python", CYAN), ("TypeScript", CYAN), ("FastAPI", CYAN),
        ("Vertex AI", VIOLET), ("OpenTelemetry", VIOLET), ("Prometheus", VIOLET),
    ]:
        w = draw_pill(draw, pill_x, 348, label, font(17, bold=True), accent, pad_x=20, height=42)
        pill_x += w + 14
    image.save(ASSETS / "engineering.png")

    image, draw = make_card(1200, 108, radius=32)
    draw.text((38, 22), "CERTIFICATIONS & BADGES", font=font(26, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 64), "Verified cloud, Agentic AI, and data certifications & learning profiles.", font=font(17), fill=TEXT_MUTED)
    draw_right_pill(draw, 1162, 35, "VERIFIED CREDENTIALS", font(14, bold=True), VIOLET, pad_x=20, height=38)
    image.save(ASSETS / "certifications-heading.png")

    for key, category, title, pill_text, lines, footer, accent in BADGES:
        card, draw = make_card(388, 290, radius=28)
        draw.rounded_rectangle((24, 24, 30, 80), radius=3, fill=accent)
        draw.text((44, 22), category, font=font(14, bold=True), fill=accent)
        draw.text((44, 48), title, font=font(26, bold=True), fill=TEXT_PRIMARY)
        draw_pill(draw, 24, 102, pill_text, font(15, bold=True), accent, pad_x=16, height=34)
        for idx, line in enumerate(lines):
            draw.text((24, 156 + idx * 28), line, font=font(16), fill=TEXT_SECONDARY)
        draw.line((24, 226, 364, 226), fill=BORDER_COLOR, width=1)
        draw.text((24, 244), footer, font=font(16, bold=True), fill=accent)
        card.save(ASSETS / f"badge-{key}.png")

    image, draw = make_card(1200, 144, radius=34)
    draw.text((38, 22), "HONOR & AWARD", font=font(16, bold=True), fill=CYAN)
    draw.text((38, 52), "Newcomer of the Year  ·  L&T SuFin", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((38, 92), "May 2025  ·  Outstanding contribution & engineering performance", font=font(17), fill=TEXT_SECONDARY)

    draw.line((612, 24, 612, 120), fill=BORDER_COLOR, width=2)

    draw.text((642, 22), "HACKATHON", font=font(16, bold=True), fill=VIOLET)
    draw.text((642, 52), "Agentic AI Day  ·  Hack2skill", font=font(24, bold=True), fill=TEXT_PRIMARY)
    draw.text((642, 92), "Jul 2025  ·  Credential ID 2025H2S06AID-F00690", font=font(17), fill=TEXT_SECONDARY)
    image.save(ASSETS / "recognition.png")

    image, draw = make_card(1200, 108, radius=32)
    draw.text((38, 20), "Explore all repositories  →", font=font(25, bold=True), fill=CYAN)
    draw.text((38, 64), "Applied AI · Agents · AI / LLM Ops · Computer vision", font=font(17), fill=TEXT_SECONDARY)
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
    user = result["data"]["user"]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    render_banner(
        total_contributions=calendar["totalContributions"],
        active_days=sum(day["contributionCount"] > 0 for day in days),
        recent_30d=sum(day["contributionCount"] for day in days[-30:]),
        sync_date=days[-1]["date"] if days else datetime.date.today().isoformat(),
        public_repos=(user.get("repositories") or {}).get("totalCount"),
        output_path=ASSETS / "profile-banner.svg",
    )
    render(calendar)
    render_projects(result["data"])
    render_sections()
    render_all_tiles(result["data"], assets_dir=ASSETS)


if __name__ == "__main__":
    main()
