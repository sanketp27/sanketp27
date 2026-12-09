"""Render an animated calendar from GitHub's contribution data."""
import datetime
import json
import os
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
QUERY = """{ user(login: "sanketp27") { contributionsCollection {
  contributionCalendar { totalContributions weeks {
    contributionDays { date contributionCount }
  } }
} } }"""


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
