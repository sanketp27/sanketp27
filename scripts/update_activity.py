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
    peak = max(day["contributionCount"] for day in days)
    active = sum(day["contributionCount"] > 0 for day in days)
    canvas = Image.new("RGB", (1200, 320), "#0d1117")
    draw = ImageDraw.Draw(canvas)
    draw.text((36, 24), "A YEAR OF BUILDING", font=font(20), fill="#94a3b8")
    draw.text((36, 58), f'{calendar["totalContributions"]:,} contributions', font=font(32), fill="#f8fafc")
    draw.text((810, 61), f"{active} active days", font=font(23), fill="#22d3ee")
    cells = []
    palette = ["#123743", "#17627a", "#2099b0", "#22d3ee"]
    previous_month = None
    for column, week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = datetime.date.fromisoformat(day["date"])
            row = (date.weekday() + 1) % 7
            x, y = 36 + column * 21, 130 + row * 20
            count = day["contributionCount"]
            color = "#1e293b"
            if count:
                color = palette[min(3, int(4 * count / max(peak, 1)))]
                cells.append((x, y))
            draw.rounded_rectangle((x, y, x + 15, y + 14), radius=3, fill=color)
            if row == 0 and date.month != previous_month:
                draw.text((x, 106), date.strftime("%b"), font=font(12), fill="#94a3b8")
                previous_month = date.month
    draw.text((36, 285), f'{days[0]["date"]} — {days[-1]["date"]}  ·  GitHub contribution activity', font=font(14), fill="#94a3b8")
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    canvas.save(assets / "contributions.png")
    frames = []
    # The moving outline highlights existing activity. Cell counts stay fixed.
    for phase in range(24):
        frame = canvas.copy()
        pen = ImageDraw.Draw(frame)
        column = round(phase * (len(weeks) - 1) / 23)
        for x, y in cells:
            if (x - 36) // 21 == column:
                pen.rounded_rectangle((x - 1, y - 1, x + 16, y + 15), radius=3, outline="#c4b5fd", width=2)
        frames.append(frame)
    frames[0].save(assets / "contributions.gif", save_all=True, append_images=frames[1:],
                   duration=140, loop=0, optimize=True)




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
        card = Image.new("RGB", (720, 490), "#0d1117")
        pen = ImageDraw.Draw(card)
        pen.rounded_rectangle((8, 8, 711, 481), radius=22, fill="#111c2c", outline="#26364b", width=2)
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
        pen.line((36, 414, 682, 414), fill="#26364b", width=1)
        metadata = None if key == "fillwise" else data[key]
        status = "Private project"
        if metadata:
            language = (metadata["primaryLanguage"] or {}).get("name", "Mixed")
            date = (metadata["pushedAt"] or "")[:10] or "unavailable"
            status = f'{metadata["stargazerCount"]} stars  /  {language}  /  Pushed {date}'
        pen.text((36, 436), status, font=font(18), fill="#94a3b8")
        card.save(ROOT / "assets" / f"project-{key}.png")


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
