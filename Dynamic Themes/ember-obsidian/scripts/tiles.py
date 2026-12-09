"""Render themed, animated SVG profile tiles for GitHub README."""
from __future__ import annotations

import html
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

THEME = {
    "bg_card": "#171412",
    "bg_subtle": "#0f0d0c",
    "bg_footer": "#201c18",
    "border": "#3a322c",
    "border_soft": "#2c2622",
    "accent_1": "#f59e0b",
    "accent_2": "#fb7185",
    "text_primary": "#fafaf9",
    "text_secondary": "#d6d3d1",
    "text_muted": "#a8a29e",
    "pattern": "diagonal",
}

PROJECTS = [
    (
        "nischay",
        "Nischay",
        "VOICE · APPLIED AI",
        "Explain coding solutions in your own language. Practise the interview-English version and get feedback.",
        ["Speak", "Clarify", "Practise"],
        "Gemini / Sarvam",
        "Reasoning  ·  Pseudocode  ·  Spoken feedback",
        True,
    ),
    (
        "fillwise",
        "Fillwise",
        "RETRIEVAL · GROUNDING",
        "Draft job application answers from your resume and documents. Review, edit, and reuse your answers.",
        ["Retrieve", "Draft", "Review"],
        "TypeScript / IndexedDB",
        "Semantic cache  ·  Local storage  ·  User review",
        False,
    ),
    (
        "aiden",
        "AIDEN",
        "AGENTS · LLM OPS",
        "Coordinate tasks, calendars, notes, and files with agents. Stream tool calls and trace each handoff.",
        ["Route", "Execute", "Observe"],
        "ADK / Vertex AI / MCP",
        "Cloud Run  ·  CI/CD  ·  Traces  ·  Metrics",
        True,
    ),
    (
        "quality",
        "Data Quality Monitor",
        "DATA · WORKFLOWS",
        "A multi-agent data quality pipeline built with LangGraph and Claude.",
        ["Data", "Agents", "Quality"],
        "LangGraph / Claude",
        "Agent orchestration  ·  Data pipelines",
        False,
    ),
]

BADGES = [
    (
        "mslearn",
        "MICROSOFT CERTIFIED",
        "Azure AI & Data",
        "AI-103  ·  AI-900  ·  DP-900",
        ["AI Apps & Agents Associate", "121 Badges  ·  35 Trophies"],
        "Microsoft Learn  ·  View profile",
        True,
    ),
    (
        "nvidia-oracle",
        "NVIDIA & ORACLE",
        "Agentic & Gen AI",
        "NVIDIA  ·  OCI  ·  Vector DB",
        ["Certified Prof. – Agentic AI", "OCI Gen AI & AI Vector Search"],
        "Credly  ·  View credential",
        False,
    ),
    (
        "google",
        "GOOGLE CLOUD & DEV",
        "Google Skills & Dev",
        "23 Skill  ·  23 Dev Badges",
        ["Diamond League  ·  Cloud Innovator", "Gemini Agent Ready  ·  NIM on GKE"],
        "Google Skills  ·  View profile",
        True,
    ),
]

ENGINEERING_COLUMNS = [
    (
        "Applied AI",
        ["Multilingual voice experiences", "Document-based assistance", "Computer vision and image search"],
        True,
    ),
    (
        "AI Engineering",
        ["Retrieval and grounding", "Agents, MCP, and tool integration", "APIs, streaming, semantic caching"],
        False,
    ),
    (
        "AI / LLM Ops",
        ["Model and response evaluation", "Deployment and CI/CD", "Traces, metrics, and data quality"],
        True,
    ),
]

STACK_PILLS = [
    ("Python", True),
    ("TypeScript", True),
    ("FastAPI", True),
    ("Vertex AI", False),
    ("OpenTelemetry", False),
    ("Prometheus", False),
]


def _esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def _pill_width(text: str, font_size: int = 13, pad_x: int = 16) -> int:
    return max(88, int(len(text) * font_size * 0.61) + pad_x * 2)


def _bg_pattern_defs(theme: dict[str, str]) -> tuple[str, str]:
    kind = theme.get("pattern", "grid")
    border_soft = theme["border_soft"]
    a1 = theme["accent_1"]
    if kind == "diagonal":
        return (
            f'<pattern id="tileTex" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(24)">'
            f'<line x1="0" y1="0" x2="0" y2="40" stroke="{border_soft}" stroke-width="1" stroke-opacity="0.45" />'
            f"</pattern>",
            '<rect x="0" y="0" width="100%" height="100%" fill="url(#tileTex)" />',
        )
    if kind == "carbon":
        return (
            f'<pattern id="tileTex" width="36" height="36" patternUnits="userSpaceOnUse" patternTransform="rotate(-28)">'
            f'<line x1="0" y1="0" x2="0" y2="36" stroke="{border_soft}" stroke-width="1" stroke-opacity="0.50" />'
            f"</pattern>",
            '<rect x="0" y="0" width="100%" height="100%" fill="url(#tileTex)" />',
        )
    if kind == "crt":
        return (
            f'<pattern id="tileTex" width="1200" height="8" patternUnits="userSpaceOnUse">'
            f'<line x1="0" y1="0" x2="1200" y2="0" stroke="{border_soft}" stroke-width="1" stroke-opacity="0.42" />'
            f"</pattern>",
            '<rect x="0" y="0" width="100%" height="100%" fill="url(#tileTex)" />',
        )
    return (
        f'<pattern id="tileTex" width="44" height="44" patternUnits="userSpaceOnUse">'
        f'<path d="M 44 0 L 0 0 0 44" fill="none" stroke="{border_soft}" stroke-width="1" stroke-opacity="0.34" />'
        f'<circle cx="0" cy="0" r="1" fill="{a1}" fill-opacity="0.18" />'
        f"</pattern>",
        '<rect x="0" y="0" width="100%" height="100%" fill="url(#tileTex)" />',
    )


def _card_shell(
    width: int,
    height: int,
    radius: int,
    title: str,
    extra_defs: str,
    extra_styles: str,
    body: str,
    theme: dict[str, str],
    footer_y: int | None = None,
) -> str:
    pattern_def, pattern_rect = _bg_pattern_defs(theme)
    a1 = theme["accent_1"]
    a2 = theme["accent_2"]
    bg_card = theme["bg_card"]
    bg_subtle = theme["bg_subtle"]
    bg_footer = theme["bg_footer"]
    border = theme["border"]
    border_soft = theme["border_soft"]

    footer_block = ""
    if footer_y is not None:
        footer_block = (
            f'<rect x="0" y="{footer_y}" width="{width}" height="{height - footer_y}" fill="{bg_footer}" fill-opacity="0.72" />'
            f'<line x1="24" y1="{footer_y}" x2="{width - 24}" y2="{footer_y}" stroke="{border_soft}" stroke-width="1.2" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{_esc(title)}">
  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="{width}" height="{height}" rx="{radius}" ry="{radius}" />
    </clipPath>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_subtle}" />
      <stop offset="55%" stop-color="{bg_card}" />
      <stop offset="100%" stop-color="{bg_card}" />
    </linearGradient>
    <radialGradient id="auraOne" cx="10%" cy="10%" r="55%">
      <stop offset="0%" stop-color="{a1}" stop-opacity="0.11" />
      <stop offset="100%" stop-color="{bg_card}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="auraTwo" cx="92%" cy="90%" r="55%">
      <stop offset="0%" stop-color="{a2}" stop-opacity="0.10" />
      <stop offset="100%" stop-color="{bg_card}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="accentSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{a1}" stop-opacity="0" />
      <stop offset="50%" stop-color="{a1}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{a2}" stop-opacity="0" />
    </linearGradient>
    <filter id="glowTile" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    {pattern_def}
    {extra_defs}
  </defs>
  <style>
    .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; }}
    @keyframes sonar {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      75% {{ transform: scale(2.2); opacity: 0; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @keyframes auraPulse {{
      0%, 100% {{ opacity: 0.75; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes sweepX {{
      0% {{ transform: translateX(-{width}px); }}
      100% {{ transform: translateX({width}px); }}
    }}
    @keyframes arrowNudge {{
      0%, 100% {{ transform: translateX(0px); }}
      50% {{ transform: translateX(5px); }}
    }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: sonar 2.6s ease-out infinite; }}
    .aura-breathe {{ animation: auraPulse 6.5s ease-in-out infinite; }}
    .sweep-band {{ animation: sweepX 9s linear infinite; }}
    .arrow-move {{ animation: arrowNudge 2.2s ease-in-out infinite; }}
    {extra_styles}
  </style>
  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#cardGrad)" />
    <rect class="aura-breathe" x="0" y="0" width="{width}" height="{height}" fill="url(#auraOne)" />
    <rect class="aura-breathe" x="0" y="0" width="{width}" height="{height}" fill="url(#auraTwo)" />
    {pattern_rect}
    {footer_block}
    {body}
  </g>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="{radius - 1}" ry="{radius - 1}" fill="none" stroke="{border}" stroke-width="1.5" />
</svg>
"""


def _live_pill(
    x: int,
    y: int,
    text: str,
    accent: str,
    theme: dict[str, str],
    height: int = 32,
    font_size: int = 12,
    pad_x: int = 16,
    dot: bool = True,
) -> tuple[str, int]:
    extra = 16 if dot else 0
    w = max(92, int(len(text) * font_size * 0.62) + pad_x * 2 + extra)
    cy = y + height / 2
    dot_svg = ""
    text_x = x + w / 2
    anchor = "middle"
    if dot:
        dot_x = x + pad_x + 2
        dot_svg = (
            f'<circle class="sonar-ring" cx="{dot_x}" cy="{cy}" r="4" fill="none" stroke="{accent}" stroke-width="1.4" />'
            f'<circle cx="{dot_x}" cy="{cy}" r="3.2" fill="{accent}" />'
        )
        text_x = dot_x + 12
        anchor = "start"

    svg = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="{height // 2}" fill="{theme["bg_subtle"]}" fill-opacity="0.92" stroke="{accent}" stroke-width="1.5" />'
        f"{dot_svg}"
        f'<text x="{text_x}" y="{cy + 4}" text-anchor="{anchor}" class="sans" font-size="{font_size}" font-weight="700" letter-spacing="0.9" fill="{theme["text_primary"]}">{_esc(text)}</text>'
    )
    return svg, w


def render_about(theme: dict[str, str], assets_dir: Path) -> None:
    a1, a2 = theme["accent_1"], theme["accent_2"]
    pill_svg, _ = _live_pill(38, 26, "ABOUT ME", a1, theme, height=32, font_size=12, pad_x=16, dot=True)
    right_svg, rw = _live_pill(1162 - 236, 26, "APPLIED AI · AI / LLM OPS", a2, theme, height=32, font_size=11, pad_x=14, dot=False)
    right_x = 1162 - rw
    right_svg, _ = _live_pill(right_x, 26, "APPLIED AI · AI / LLM OPS", a2, theme, height=32, font_size=11, pad_x=14, dot=False)

    paragraphs = [
        "I build applications around language models, retrieval, and agents — from multilingual interview coaching to document-grounded answers and assistants that coordinate tools.",
        "My focus is Applied AI, AI Engineering, and AI/LLM Ops, with an interest in evaluation, deployment, observability, and reliable data pipelines.",
    ]
    lines_svg = []
    y = 152
    for paragraph in paragraphs:
        for line in textwrap.wrap(paragraph, width=92):
            lines_svg.append(
                f'<text x="38" y="{y}" class="sans" font-size="20.5" fill="{theme["text_secondary"]}">{_esc(line)}</text>'
            )
            y += 30
        y += 14

    body = f"""
    {pill_svg}
    {right_svg}
    <text x="38" y="98" class="sans" font-size="30" font-weight="700" fill="{theme["text_primary"]}">Sanket Patil  ·  AI Engineer at L&amp;T</text>
    <line x1="38" y1="115" x2="1162" y2="115" stroke="{theme["border_soft"]}" stroke-width="1.5" />
    <rect class="sweep-band" x="0" y="113" width="320" height="3" fill="url(#accentSweep)" />
    {"".join(lines_svg)}
    """
    svg = _card_shell(1200, 320, 34, "About Sanket Patil", "", "", body, theme)
    (assets_dir / "about.svg").write_text(svg, encoding="utf-8")


def render_heading_card(
    filename: str,
    title: str,
    subtitle: str,
    pill_text: str,
    accent: str,
    theme: dict[str, str],
    assets_dir: Path,
) -> None:
    pw = _pill_width(pill_text, font_size=12, pad_x=18) + 16
    pill_svg, _ = _live_pill(1162 - pw, 37, pill_text, accent, theme, height=38, font_size=12, pad_x=18, dot=True)
    body = f"""
    <rect class="sweep-band" x="0" y="0" width="420" height="112" fill="url(#accentSweep)" />
    <text x="38" y="48" class="sans" font-size="26" font-weight="700" fill="{theme["text_primary"]}">{_esc(title)}</text>
    <text x="38" y="80" class="sans" font-size="17" fill="{theme["text_muted"]}">{_esc(subtitle)}</text>
    {pill_svg}
    """
    svg = _card_shell(1200, 112, 32, title, "", "", body, theme)
    (assets_dir / filename).write_text(svg, encoding="utf-8")


def render_project_tiles(data: dict, theme: dict[str, str], assets_dir: Path) -> None:
    for key, title, category, description, stages, stack, detail, is_first in PROJECTS:
        accent = theme["accent_1"] if is_first else theme["accent_2"]
        cat_w = _pill_width(category, font_size=11.5, pad_x=16) + 16
        cat_svg, _ = _live_pill(684 - cat_w, 34, category, accent, theme, height=32, font_size=11.5, pad_x=16, dot=True)

        desc_lines = []
        for idx, line in enumerate(textwrap.wrap(description, width=47)):
            desc_lines.append(
                f'<text x="36" y="{114 + idx * 30}" class="sans" font-size="20.5" fill="{theme["text_secondary"]}">{_esc(line)}</text>'
            )

        stages_svg = []
        for idx, stage in enumerate(stages):
            sx = 36 + idx * 226
            stages_svg.append(
                f'<g class="stage-box-{idx + 1}">'
                f'<rect x="{sx}" y="246" width="195" height="54" rx="16" fill="{theme["bg_subtle"]}" stroke="{accent}" stroke-width="1.8" />'
                f'<text x="{sx + 97.5}" y="279" text-anchor="middle" class="sans" font-size="19.5" font-weight="700" fill="{theme["text_primary"]}">{_esc(stage)}</text>'
                f"</g>"
            )
            if idx < 2:
                lx1 = sx + 199
                lx2 = sx + 220
                stages_svg.append(
                    f'<line x1="{lx1}" y1="273" x2="{lx2}" y2="273" stroke="{accent}" stroke-width="2" />'
                    f'<polygon points="{lx2 + 3},273 {lx2 - 5},269 {lx2 - 5},277" fill="{accent}" />'
                )

        metadata = None if key == "fillwise" else data.get(key)
        status = "Private project"
        if metadata:
            stars = metadata["stargazerCount"]
            star_label = "star" if stars == 1 else "stars"
            language = (metadata.get("primaryLanguage") or {}).get("name", "Mixed")
            date = (metadata.get("pushedAt") or "")[:10] or "unavailable"
            status = f"{stars} {star_label}  ·  {language}  ·  Pushed {date}"

        extra_defs = '<path id="pipeFlow" d="M 134,273 L 585,273" />'
        extra_styles = """
        @keyframes stagePulse1 { 0%, 35%, 100% { opacity: 0.86; } 12% { opacity: 1; } }
        @keyframes stagePulse2 { 0%, 30%, 68%, 100% { opacity: 0.86; } 48% { opacity: 1; } }
        @keyframes stagePulse3 { 0%, 62%, 100% { opacity: 0.86; } 82% { opacity: 1; } }
        .stage-box-1 { animation: stagePulse1 3.6s ease-in-out infinite; }
        .stage-box-2 { animation: stagePulse2 3.6s ease-in-out infinite; }
        .stage-box-3 { animation: stagePulse3 3.6s ease-in-out infinite; }
        """

        body = f"""
        <text x="36" y="60" class="sans" font-size="31" font-weight="700" fill="{theme["text_primary"]}">{_esc(title)}</text>
        {cat_svg}
        {"".join(desc_lines)}
        <use href="#pipeFlow" fill="none" stroke="{accent}" stroke-opacity="0.18" stroke-width="6" />
        <g filter="url(#glowTile)">
          <circle r="3.4" fill="{theme["text_primary"]}">
            <animateMotion dur="3.6s" repeatCount="indefinite" begin="0s">
              <mpath href="#pipeFlow" />
            </animateMotion>
          </circle>
          <circle r="2.8" fill="{accent}">
            <animateMotion dur="3.6s" repeatCount="indefinite" begin="1.8s">
              <mpath href="#pipeFlow" />
            </animateMotion>
          </circle>
        </g>
        {"".join(stages_svg)}
        <text x="36" y="358" class="sans" font-size="20" font-weight="700" fill="{accent}">{_esc(stack)}</text>
        <text x="36" y="394" class="sans" font-size="18.5" fill="{theme["text_secondary"]}">{_esc(detail)}</text>
        <text x="36" y="488" class="sans" font-size="17.5" font-weight="600" fill="{theme["text_muted"]}">{_esc(status)}</text>
        """
        svg = _card_shell(720, 520, 32, f"{title} project card", extra_defs, extra_styles, body, theme, footer_y=444)
        (assets_dir / f"project-{key}.svg").write_text(svg, encoding="utf-8")


def render_vision(theme: dict[str, str], assets_dir: Path) -> None:
    a1, a2 = theme["accent_1"], theme["accent_2"]
    pill_svg, _ = _live_pill(38, 22, "COMPUTER VISION", a2, theme, height=30, font_size=11.5, pad_x=14, dot=True)
    extra_styles = """
    @keyframes scanLaser {
      0%, 100% { transform: translateY(0px); opacity: 0.35; }
      50% { transform: translateY(74px); opacity: 0.95; }
    }
    .vision-laser { animation: scanLaser 3.4s ease-in-out infinite; }
    """
    body = f"""
    {pill_svg}
    <text x="38" y="88" class="sans" font-size="25" font-weight="700" fill="{theme["text_primary"]}">Image search, super-resolution, and image quality assessment</text>
    <text x="38" y="126" class="sans" font-size="18.5" font-weight="700" fill="{a1}">Explore Content-Based Image Retrieval</text>
    <text x="422" y="126" class="sans arrow-move" font-size="19" font-weight="700" fill="{a1}">→</text>

    <!-- Animated Vision Viewfinder motif -->
    <g transform="translate(972, 26)">
      <rect x="0" y="0" width="184" height="100" rx="14" fill="{theme["bg_subtle"]}" stroke="{theme["border_soft"]}" stroke-width="1.4" />
      <path d="M 14,26 L 14,14 L 26,14 M 158,14 L 170,14 L 170,26 M 170,74 L 170,86 L 158,86 M 26,86 L 14,86 L 14,74" fill="none" stroke="{a1}" stroke-width="2" stroke-linecap="round" />
      <rect x="34" y="28" width="46" height="44" rx="8" fill="none" stroke="{a2}" stroke-opacity="0.7" stroke-width="1.5" stroke-dasharray="4 3" />
      <circle cx="126" cy="50" r="18" fill="none" stroke="{a1}" stroke-opacity="0.75" stroke-width="1.5" />
      <circle cx="126" cy="50" r="4" fill="{a1}" />
      <line class="vision-laser" x1="18" y1="14" x2="166" y2="14" stroke="{a2}" stroke-width="2" filter="url(#glowTile)" />
    </g>
    """
    svg = _card_shell(1200, 152, 34, "Computer Vision", "", extra_styles, body, theme)
    (assets_dir / "vision.svg").write_text(svg, encoding="utf-8")


def render_engineering(theme: dict[str, str], assets_dir: Path) -> None:
    a1, a2 = theme["accent_1"], theme["accent_2"]
    pill_svg, _ = _live_pill(38, 24, "ENGINEERING FOCUS", a1, theme, height=32, font_size=12, pad_x=16, dot=True)

    cols_svg = []
    for idx, (title, lines, is_first) in enumerate(ENGINEERING_COLUMNS):
        cx = 38 + idx * 380
        accent = a1 if is_first else a2
        lines_out = []
        ly = 160
        for line in lines:
            for wrapped in textwrap.wrap(line, width=27):
                lines_out.append(
                    f'<text x="{cx + 24}" y="{ly}" class="sans" font-size="18" fill="{theme["text_secondary"]}">{_esc(wrapped)}</text>'
                )
                ly += 25
            ly += 10
        cols_svg.append(
            f'<g class="eng-col-{idx + 1}">'
            f'<rect x="{cx}" y="74" width="360" height="244" rx="22" fill="{theme["bg_subtle"]}" stroke="{theme["border_soft"]}" stroke-width="1.6" />'
            f'<text x="{cx + 24}" y="114" class="sans" font-size="24" font-weight="700" fill="{theme["text_primary"]}">{_esc(title)}</text>'
            f'<line x1="{cx + 24}" y1="134" x2="{cx + 336}" y2="134" stroke="{accent}" stroke-width="2.5" stroke-opacity="0.45" />'
            f'<line class="col-pulse-{idx + 1}" x1="{cx + 24}" y1="134" x2="{cx + 336}" y2="134" stroke="{accent}" stroke-width="3" stroke-dasharray="48 264" stroke-linecap="round" />'
            f'{"".join(lines_out)}'
            f"</g>"
        )

    pills_svg = []
    px = 38
    for label, is_first in STACK_PILLS:
        accent = a1 if is_first else a2
        p_svg, pw = _live_pill(px, 348, label, accent, theme, height=42, font_size=15, pad_x=20, dot=False)
        pills_svg.append(p_svg)
        px += pw + 14

    extra_styles = """
    @keyframes lineFlow {
      from { stroke-dashoffset: 312; }
      to { stroke-dashoffset: 0; }
    }
    .col-pulse-1 { animation: lineFlow 3.6s linear infinite; }
    .col-pulse-2 { animation: lineFlow 3.6s linear infinite 1.2s; }
    .col-pulse-3 { animation: lineFlow 3.6s linear infinite 2.4s; }
    """
    body = f"""
    {pill_svg}
    {"".join(cols_svg)}
    {"".join(pills_svg)}
    """
    svg = _card_shell(1200, 430, 34, "Engineering Focus", "", extra_styles, body, theme)
    (assets_dir / "engineering.svg").write_text(svg, encoding="utf-8")


def render_badges(theme: dict[str, str], assets_dir: Path) -> None:
    a1, a2 = theme["accent_1"], theme["accent_2"]
    for idx, (key, category, title, pill_text, lines, footer, is_first) in enumerate(BADGES):
        accent = a1 if is_first else a2
        pill_svg, _ = _live_pill(24, 98, pill_text, accent, theme, height=34, font_size=13, pad_x=16, dot=False)
        lines_svg = [
            f'<text x="24" y="{168 + i * 28}" class="sans" font-size="16" fill="{theme["text_secondary"]}">{_esc(line)}</text>'
            for i, line in enumerate(lines)
        ]
        footer_x = 24 + int(len(footer) * 8.6) + 10
        extra_styles = f"""
        @keyframes barGlow {{
          0%, 100% {{ opacity: 0.7; }}
          50% {{ opacity: 1; }}
        }}
        .accent-bar {{ animation: barGlow 3.2s ease-in-out infinite {idx * 0.6}s; }}
        """
        body = f"""
        <rect class="accent-bar" x="24" y="22" width="4.5" height="52" rx="2.2" fill="{accent}" filter="url(#glowTile)" />
        <text x="38" y="34" class="sans" font-size="12.5" font-weight="700" letter-spacing="0.8" fill="{accent}">{_esc(category)}</text>
        <text x="38" y="68" class="sans" font-size="25.5" font-weight="700" fill="{theme["text_primary"]}">{_esc(title)}</text>
        {pill_svg}
        {"".join(lines_svg)}
        <text x="24" y="264" class="sans" font-size="15.5" font-weight="700" fill="{accent}">{_esc(footer)}</text>
        <text x="{footer_x}" y="264" class="sans arrow-move" font-size="16" font-weight="700" fill="{accent}">→</text>
        """
        svg = _card_shell(388, 290, 28, title, "", extra_styles, body, theme, footer_y=226)
        (assets_dir / f"badge-{key}.svg").write_text(svg, encoding="utf-8")


def render_recognition(theme: dict[str, str], assets_dir: Path) -> None:
    a1, a2 = theme["accent_1"], theme["accent_2"]
    pill1, _ = _live_pill(38, 20, "HONOR & AWARD", a1, theme, height=28, font_size=11.5, pad_x=14, dot=True)
    pill2, _ = _live_pill(642, 20, "HACKATHON", a2, theme, height=28, font_size=11.5, pad_x=14, dot=True)
    extra_defs = '<path id="divLine" d="M 612,22 L 612,126" />'
    body = f"""
    {pill1}
    <text x="38" y="76" class="sans" font-size="23.5" font-weight="700" fill="{theme["text_primary"]}">Newcomer of the Year  ·  L&amp;T SuFin</text>
    <text x="38" y="112" class="sans" font-size="16.5" fill="{theme["text_secondary"]}">May 2025  ·  Outstanding contribution &amp; engineering performance</text>

    <line x1="612" y1="22" x2="612" y2="126" stroke="{theme["border_soft"]}" stroke-width="2" />
    <circle r="3" fill="{a1}" filter="url(#glowTile)">
      <animateMotion dur="3s" repeatCount="indefinite">
        <mpath href="#divLine" />
      </animateMotion>
    </circle>

    {pill2}
    <text x="642" y="76" class="sans" font-size="23.5" font-weight="700" fill="{theme["text_primary"]}">Agentic AI Day  ·  Hack2skill</text>
    <text x="642" y="112" class="sans" font-size="16.5" fill="{theme["text_secondary"]}">Jul 2025  ·  Credential ID 2025H2S06AID-F00690</text>
    """
    svg = _card_shell(1200, 148, 34, "Awards & Hackathons", extra_defs, "", body, theme)
    (assets_dir / "recognition.svg").write_text(svg, encoding="utf-8")


def render_repositories(theme: dict[str, str], assets_dir: Path) -> None:
    a1 = theme["accent_1"]
    pw = _pill_width("GITHUB.COM/SANKETP27", font_size=11.5, pad_x=18) + 16
    pill_svg, _ = _live_pill(1162 - pw, 37, "GITHUB.COM/SANKETP27", a1, theme, height=36, font_size=11.5, pad_x=18, dot=True)
    body = f"""
    <rect class="sweep-band" x="0" y="0" width="420" height="112" fill="url(#accentSweep)" />
    <text x="38" y="48" class="sans" font-size="25" font-weight="700" fill="{a1}">Explore all repositories</text>
    <text x="374" y="48" class="sans arrow-move" font-size="25" font-weight="700" fill="{a1}">→</text>
    <text x="38" y="80" class="sans" font-size="17" fill="{theme["text_secondary"]}">Applied AI · Agents · AI / LLM Ops · Computer vision</text>
    {pill_svg}
    """
    svg = _card_shell(1200, 112, 32, "Explore all repositories", "", "", body, theme)
    (assets_dir / "repositories.svg").write_text(svg, encoding="utf-8")


def render_all_tiles(
    data: dict | None = None,
    theme: dict[str, str] | None = None,
    assets_dir: Path = ASSETS,
) -> None:
    """Render all animated SVG profile tiles into assets_dir."""
    active_theme = theme or THEME
    project_data = data or {
        "nischay": {"stargazerCount": 0, "primaryLanguage": {"name": "TypeScript"}, "pushedAt": "2026-12-09"},
        "aiden": {"stargazerCount": 1, "primaryLanguage": {"name": "Python"}, "pushedAt": "2026-04-09"},
        "quality": {"stargazerCount": 0, "primaryLanguage": {"name": "Mixed"}, "pushedAt": "2026-03-16"},
    }
    assets_dir.mkdir(parents=True, exist_ok=True)
    render_about(active_theme, assets_dir)
    render_heading_card(
        "projects-heading.svg",
        "SELECTED PROJECTS",
        "Repository stars, primary language, and push dates refresh daily.",
        "DAILY SYNC",
        active_theme["accent_1"],
        active_theme,
        assets_dir,
    )
    render_project_tiles(project_data, active_theme, assets_dir)
    render_vision(active_theme, assets_dir)
    render_engineering(active_theme, assets_dir)
    render_heading_card(
        "certifications-heading.svg",
        "CERTIFICATIONS & BADGES",
        "Verified cloud, Agentic AI, and data certifications & learning profiles.",
        "VERIFIED CREDENTIALS",
        active_theme["accent_2"],
        active_theme,
        assets_dir,
    )
    render_badges(active_theme, assets_dir)
    render_recognition(active_theme, assets_dir)
    render_repositories(active_theme, assets_dir)


if __name__ == "__main__":
    render_all_tiles()
    print(f"Wrote SVG tiles to {ASSETS}")
