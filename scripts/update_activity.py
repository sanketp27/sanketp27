"""Render an animated calendar from GitHub's contribution data."""
import datetime
import json
import os
import textwrap
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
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


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def render(calendar):
    weeks = calendar["weeks"]
    days = [day for week in weeks for day in week["contributionDays"]]
    active = sum(day["contributionCount"] > 0 for day in days)
    canvas = Image.new("RGB", (1200, 420), "#0d1117")
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((8, 8, 1191, 411), radius=22, fill="#111c2c", outline="#26364b", width=2)
    draw.text((36, 27), "CONTRIBUTIONS", font=font(19), fill="#22d3ee")
    draw.text((36, 60), f'{calendar["totalContributions"]:,} contributions', font=font(32), fill="#f8fafc")
    draw.text((860, 65), f"{active} active days", font=font(23), fill="#a78bfa")
    draw.rounded_rectangle((24, 114, 1176, 365), radius=16, fill="#edf2f7")
    cells = []
    palette = ["#0891b2", "#0369a1", "#7c3aed", "#4c1d95"]
    previous_month = None
    for column, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            x, y = 62 + column * 20, 157 + row * 22
            count = day["contributionCount"]
            color = "#cbd5e1"
            if count:
                level = sum(count >= threshold for threshold in (4, 10, 20))
                color = palette[level]
                cells.append((x, y))
            draw.rounded_rectangle((x, y, x + 15, y + 16), radius=3, fill=color)
            if row == 0 and date.month != previous_month:
                draw.text((x, 130), date.strftime("%b"), font=font(14), fill="#334155")
                previous_month = date.month
    for row, label in ((1, "M"), (3, "W"), (5, "F")):
        draw.text((35, 156 + row * 22), label, font=font(13), fill="#475569")
    draw.text((44, 330), "Contributions per day", font=font(15), fill="#334155")
    for index, (color, label) in enumerate(zip(["#cbd5e1"] + palette, ["0", "1–3", "4–9", "10–19", "20+"])):
        x = 710 + index * 86
        draw.rounded_rectangle((x, 330, x + 15, 345), radius=3, fill=color)
        draw.text((x + 21, 329), label, font=font(13), fill="#334155")
    draw.text((36, 382), f'{days[0]["date"]} — {days[-1]["date"]}  ·  Refreshed daily from GitHub', font=font(15), fill="#cbd5e1")
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    canvas.save(assets / "contributions.png")
    frames = []
    # Highlight existing contributions while preserving their count-based colors.
    for column in range(len(weeks)):
        frame = canvas.copy()
        pen = ImageDraw.Draw(frame)
        for x, y in cells:
            if (x - 62) // 20 == column:
                pen.rounded_rectangle((x - 2, y - 2, x + 17, y + 18), radius=4, outline="#0f172a", width=2)
        frames.append(frame)
    frames[0].save(assets / "contributions.gif", save_all=True, append_images=frames[1:],
                   duration=100, loop=0, optimize=True)


PROJECTS = [
    ("nischay", "Nischay", "VOICE + APPLIED AI",
     "Explain coding solutions in your own language. Practise the interview-English version and get feedback.",
     ["Speak", "Clarify", "Practise"], "Gemini / Sarvam", "#22d3ee"),
    ("fillwise", "Fillwise", "RETRIEVAL + GROUNDING",
     "Draft job application answers from your resume and documents. Review, edit, and reuse your answers.",
     ["Retrieve", "Draft", "Review"], "TypeScript / IndexedDB", "#a78bfa"),
    ("aiden", "AIDEN", "AGENTS + AI / LLM OPS",
     "Coordinate tasks, calendars, notes, and files with agents. Stream tool calls and trace each handoff.",
     ["Route", "Execute", "Observe"], "ADK / Vertex AI / MCP", "#22d3ee"),
    ("quality", "Data Quality Monitor", "DATA + AGENT WORKFLOWS",
     "A multi-agent data quality pipeline built with LangGraph and Claude.",
     ["Data", "Agents", "Quality"], "LangGraph / Claude", "#a78bfa"),
]


def render_projects(data):
    for key, title, category, description, stages, stack, accent in PROJECTS:
        card = Image.new("RGB", (720, 550), "#0d1117")
        pen = ImageDraw.Draw(card)
        pen.rounded_rectangle((8, 8, 711, 541), radius=22, fill="#111c2c", outline="#26364b", width=2)
        pen.rounded_rectangle((32, 34, 38, 96), radius=3, fill=accent)
        pen.text((54, 32), category, font=font(17), fill=accent)
        pen.text((52, 65), title, font=font(35), fill="#f8fafc")
        for line, text in enumerate(textwrap.wrap(description, width=47)):
            pen.text((36, 130 + line * 29), text, font=font(23), fill="#cbd5e1")
        for index, stage in enumerate(stages):
            x = 36 + index * 226
            pen.rounded_rectangle((x, 290, x + 195, 343), radius=10, fill="#0d1117", outline=accent)
            pen.text((x + 97, 316), stage, anchor="mm", font=font(22), fill="#f8fafc")
            if index < 2:
                pen.line((x + 199, 316, x + 222, 316), fill=accent, width=2)
                pen.polygon([(x + 222, 316), (x + 216, 312), (x + 216, 320)], fill=accent)
        pen.text((36, 371), stack, font=font(21), fill=accent)
        pen.line((36, 474, 682, 474), fill="#26364b", width=1)
        detail = {
            "nischay": "Reasoning / Pseudocode / Spoken feedback",
            "fillwise": "Semantic cache / Local storage / User review",
            "aiden": "Cloud Run / CI/CD / Traces / Metrics",
            "quality": "Agent orchestration / Data pipelines",
        }[key]
        pen.text((36, 415), detail, font=font(20), fill="#cbd5e1")
        metadata = None if key == "fillwise" else data[key]
        status = "Private project"
        if metadata:
            language = (metadata["primaryLanguage"] or {}).get("name", "Mixed")
            date = (metadata["pushedAt"] or "")[:10] or "unavailable"
            status = f'{metadata["stargazerCount"]} stars  /  {language}  /  Pushed {date}'
        pen.text((36, 496), status, font=font(18), fill="#94a3b8")
        card.save(ROOT / "assets" / f"project-{key}.png")




def panel(height):
    image = Image.new("RGB", (1200, height), "#0d1117")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((8, 8, 1191, height - 9), radius=22,
                           fill="#111c2c", outline="#26364b", width=2)
    return image, draw


def render_sections():
    assets = ROOT / "assets"
    image, draw = panel(325)
    draw.text((36, 30), "ABOUT ME", font=font(19), fill="#22d3ee")
    draw.text((36, 68), "Sanket Patil  /  Software Engineer at L&T", font=font(31), fill="#f8fafc")
    paragraphs = [
        "I build applications around language models, retrieval, and agents — from multilingual interview coaching to document-grounded answers and assistants that coordinate tools.",
        "My focus is Applied AI, AI Engineering, and AI/LLM Ops, with an interest in evaluation, deployment, observability, and reliable data pipelines.",
    ]
    y = 125
    for paragraph in paragraphs:
        for line in textwrap.wrap(paragraph, width=93):
            draw.text((36, y), line, font=font(22), fill="#cbd5e1")
            y += 31
        y += 14
    image.save(assets / "about.png")

    image, draw = panel(105)
    draw.text((36, 23), "SELECTED PROJECTS", font=font(27), fill="#f8fafc")
    draw.text((36, 64), "Repository stars, primary language, and push dates refresh daily.", font=font(18), fill="#94a3b8")
    draw.line((1050, 38, 1155, 38), fill="#22d3ee", width=3)
    image.save(assets / "projects-heading.png")

    image, draw = panel(150)
    draw.text((36, 26), "COMPUTER VISION", font=font(18), fill="#a78bfa")
    draw.text((36, 62), "Image search, super-resolution, and image quality assessment", font=font(26), fill="#f8fafc")
    draw.text((36, 108), "Explore Content-Based Image Retrieval  →", font=font(20), fill="#22d3ee")
    image.save(assets / "vision.png")

    image, draw = panel(430)
    draw.text((36, 28), "ENGINEERING FOCUS", font=font(19), fill="#22d3ee")
    columns = [
        ("Applied AI", ["Multilingual voice experiences", "Document-based assistance", "Computer vision and image search"]),
        ("AI Engineering", ["Retrieval and grounding", "Agents, MCP, and tool integration", "APIs, streaming, semantic caching"]),
        ("AI / LLM Ops", ["Model and response evaluation", "Deployment and CI/CD", "Traces, metrics, and data quality"]),
    ]
    for index, (title, lines) in enumerate(columns):
        x = 36 + index * 387
        draw.text((x, 78), title, font=font(27), fill="#f8fafc")
        draw.line((x, 123, x + 338, 123), fill="#a78bfa" if index == 2 else "#22d3ee", width=3)
        y = 148
        for line in lines:
            for wrapped in textwrap.wrap(line, width=29):
                draw.text((x, y), wrapped, font=font(20), fill="#cbd5e1")
                y += 27
            y += 12
    draw.line((36, 326, 1164, 326), fill="#26364b", width=2)
    draw.text((36, 347), "Python  /  TypeScript  /  FastAPI  /  Vertex AI", font=font(23), fill="#22d3ee")
    draw.text((36, 384), "OpenTelemetry  /  Prometheus", font=font(21), fill="#a78bfa")
    image.save(assets / "engineering.png")

    for name, label, subtitle in [
        ("repositories", "Explore all repositories  →", "Applied AI · Agents · AI / LLM Ops · Computer vision"),
        ("calendar-still", "View the still contribution calendar  →", "A static alternative to the animated view"),
    ]:
        image, draw = panel(106)
        draw.text((36, 20), label, font=font(26), fill="#22d3ee")
        draw.text((36, 64), subtitle, font=font(18), fill="#cbd5e1")
        image.save(assets / f"{name}.png")


request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY}).encode(),
    headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
             "Content-Type": "application/json", "User-Agent": "sanketp27-profile"},
)
with urllib.request.urlopen(request, timeout=30) as response:
    result = json.load(response)
if result.get("errors"):
    raise RuntimeError(result["errors"])
render(result["data"]["user"]["contributionsCollection"]["contributionCalendar"])

render_projects(result["data"])

render_sections()
