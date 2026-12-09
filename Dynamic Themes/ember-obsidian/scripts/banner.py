"""Render an animated, daily-synced Ember Obsidian SVG profile banner."""
from __future__ import annotations

import argparse
import datetime
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "assets" / "profile-banner.svg"


def _escape(value: object) -> str:
    return html.escape(str(value), quote=True)


def render_banner(
    total_contributions: int,
    active_days: int,
    sync_date: str,
    recent_30d: int | None = None,
    public_repos: int | None = None,
    output_path: Path = DEFAULT_OUTPUT,
) -> Path:
    """Generate the animated Ember Obsidian SVG profile banner."""
    contrib_label = f"{total_contributions:,}"
    active_label = f"{active_days:,}"
    if recent_30d is not None:
        third_label = "LAST 30 DAYS"
        third_value = f"{recent_30d:,}"
    else:
        third_label = "AVG / ACTIVE DAY"
        third_value = f"{total_contributions / max(active_days, 1):.1f}"
    safe_date = _escape(sync_date)

    raw_parts = ["AI ENGINEER · L&T"]
    if public_repos is not None:
        raw_parts.append(f"{public_repos} REPOS")
    raw_parts.append(f"SYNCED {sync_date}")
    raw_status = "  ·  ".join(raw_parts)
    status_text = _escape(raw_status)
    pill_width = max(290, int(len(raw_status) * 8.2) + 52)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400" role="img" aria-labelledby="bannerTitle bannerDesc">
  <title id="bannerTitle">Sanket Patil — Ember Obsidian Dynamic Profile Banner</title>
  <desc id="bannerDesc">Ember Obsidian animated profile banner for Sanket Patil ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d0b0a" />
      <stop offset="55%" stop-color="#15120f" />
      <stop offset="100%" stop-color="#1a1513" />
    </linearGradient>

    <radialGradient id="amberAura" cx="76%" cy="46%" r="48%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.16" />
      <stop offset="60%" stop-color="#b45309" stop-opacity="0.05" />
      <stop offset="100%" stop-color="#0d0b0a" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="roseAura" cx="95%" cy="14%" r="44%">
      <stop offset="0%" stop-color="#fb7185" stop-opacity="0.18" />
      <stop offset="55%" stop-color="#be123c" stop-opacity="0.05" />
      <stop offset="100%" stop-color="#0d0b0a" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#fb7185" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0.85" />
    </linearGradient>

    <pattern id="diagLines" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(24)">
      <line x1="0" y1="0" x2="0" y2="44" stroke="#3a322c" stroke-width="1" stroke-opacity="0.34" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <polygon id="hexOuter" points="908,76 1015,138 1015,262 908,324 801,262 801,138" />
    <polygon id="hexMid" points="908,112 984,156 984,244 908,288 832,244 832,156" />
    <polygon id="hexInner" points="908,148 953,174 953,226 908,252 863,226 863,174" />
  </defs>

  <style>
    .hero-name {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 66px;
      font-weight: 800;
      fill: #fafaf9;
      letter-spacing: -1.4px;
    }}
    .focus-line {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 15.5px;
      font-weight: 700;
      fill: #f59e0b;
      letter-spacing: 1.5px;
    }}
    .tagline-line {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 500;
      fill: #d6d3d1;
    }}
    .mono-pill {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11.5px;
      font-weight: 700;
      fill: #fafaf9;
      letter-spacing: 1.1px;
    }}
    .stack-pill {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 13px;
      font-weight: 700;
      fill: #fafaf9;
    }}
    .stat-value {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 700;
      fill: #fafaf9;
    }}
    .stat-label {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10px;
      font-weight: 600;
      fill: #a8a29e;
      letter-spacing: 1px;
    }}
    .node-label {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 11.5px;
      font-weight: 700;
      letter-spacing: 0.7px;
    }}
    .core-title {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 21px;
      font-weight: 800;
      fill: #fafaf9;
      letter-spacing: 0.8px;
    }}
    .core-sub {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10.5px;
      font-weight: 700;
      fill: #f59e0b;
      letter-spacing: 1.4px;
    }}

    @keyframes auraBreathe {{
      0%, 100% {{ opacity: 0.76; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes hexFlowCW {{
      from {{ stroke-dashoffset: 180; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes hexFlowCCW {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: 140; }}
    }}
    @keyframes emberRise {{
      0%, 100% {{ transform: translateY(0px); opacity: 0.25; }}
      50% {{ transform: translateY(-10px); opacity: 0.85; }}
    }}
    @keyframes pulseRing {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      75% {{ transform: scale(2.2); opacity: 0; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @keyframes w1 {{ 0%, 20%, 100% {{ fill: #d6d3d1; }} 6%, 14% {{ fill: #f59e0b; }} }}
    @keyframes w2 {{ 0%, 18%, 40%, 100% {{ fill: #d6d3d1; }} 24%, 34% {{ fill: #fb7185; }} }}
    @keyframes w3 {{ 0%, 38%, 60%, 100% {{ fill: #d6d3d1; }} 44%, 54% {{ fill: #f59e0b; }} }}
    @keyframes w4 {{ 0%, 58%, 80%, 100% {{ fill: #d6d3d1; }} 64%, 74% {{ fill: #fb7185; }} }}
    @keyframes w5 {{ 0%, 78%, 100% {{ fill: #d6d3d1; }} 84%, 94% {{ fill: #f59e0b; }} }}

    .aura-1 {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-2 {{ animation: auraBreathe 9s ease-in-out infinite 2s; }}
    .hex-dash-cw {{ animation: hexFlowCW 5.5s linear infinite; }}
    .hex-dash-ccw {{ animation: hexFlowCCW 4.4s linear infinite; }}
    .ember-1 {{ animation: emberRise 4.8s ease-in-out infinite; }}
    .ember-2 {{ animation: emberRise 6.2s ease-in-out infinite 1.7s; }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.6s ease-out infinite; }}
    .word-1 {{ animation: w1 10s ease-in-out infinite; }}
    .word-2 {{ animation: w2 10s ease-in-out infinite; }}
    .word-3 {{ animation: w3 10s ease-in-out infinite; }}
    .word-4 {{ animation: w4 10s ease-in-out infinite; }}
    .word-5 {{ animation: w5 10s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect x="0" y="0" width="1200" height="400" fill="url(#diagLines)" />
    <rect class="aura-1" x="0" y="0" width="1200" height="400" fill="url(#amberAura)" />
    <rect class="aura-2" x="0" y="0" width="1200" height="400" fill="url(#roseAura)" />

    <!-- Subtle rising embers -->
    <g>
      <circle class="ember-1" cx="628" cy="316" r="2" fill="#f59e0b" />
      <circle class="ember-2" cx="764" cy="70" r="2.2" fill="#fb7185" />
      <circle class="ember-1" cx="1044" cy="342" r="2" fill="#f59e0b" />
      <circle class="ember-2" cx="1146" cy="184" r="1.8" fill="#fb7185" />
    </g>

    <!-- RIGHT SIDE: Nested Concentric Hexagons & Flanking Pills -->
    <g stroke="#3a322c" stroke-width="1" stroke-dasharray="4 5" stroke-opacity="0.7">
      <line x1="782" y1="106" x2="801" y2="138" />
      <line x1="1028" y1="112" x2="1015" y2="138" />
      <line x1="782" y1="292" x2="801" y2="262" />
      <line x1="1028" y1="290" x2="1015" y2="262" />
    </g>

    <use href="#hexOuter" fill="#171412" fill-opacity="0.35" stroke="#f59e0b" stroke-opacity="0.34" stroke-width="1.5" />
    <use href="#hexOuter" class="hex-dash-cw" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="26 154" stroke-linecap="round" filter="url(#glowSoft)" />

    <use href="#hexMid" fill="#14100e" fill-opacity="0.45" stroke="#fb7185" stroke-opacity="0.48" stroke-width="1.5" />
    <use href="#hexMid" class="hex-dash-ccw" fill="none" stroke="#fda4af" stroke-width="2" stroke-dasharray="22 118" stroke-linecap="round" filter="url(#glowSoft)" />

    <use href="#hexInner" fill="#0f0d0c" stroke="#f59e0b" stroke-width="2.2" filter="url(#glowSoft)" />

    <g filter="url(#glowSoft)">
      <circle r="3.4" fill="#fbbf24">
        <animateMotion dur="6s" repeatCount="indefinite">
          <mpath href="#hexOuter" />
        </animateMotion>
      </circle>
      <circle r="3" fill="#fb7185">
        <animateMotion dur="4.6s" repeatCount="indefinite" begin="1.5s">
          <mpath href="#hexMid" />
        </animateMotion>
      </circle>
    </g>

    <text x="908" y="196" text-anchor="middle" class="core-title">LLM</text>
    <text x="908" y="216" text-anchor="middle" class="core-sub">CORE</text>

    <!-- Flanking telemetry pills -->
    <rect x="668" y="88" width="122" height="32" rx="16" fill="#0f0d0c" stroke="#f59e0b" stroke-width="1.6" />
    <text x="729" y="108" text-anchor="middle" class="node-label" fill="#fafaf9">AGENTS &amp; MCP</text>

    <rect x="1024" y="94" width="114" height="32" rx="16" fill="#0f0d0c" stroke="#fb7185" stroke-width="1.6" />
    <text x="1081" y="114" text-anchor="middle" class="node-label" fill="#fafaf9">GUARDRAILS</text>

    <rect x="674" y="278" width="122" height="32" rx="16" fill="#0f0d0c" stroke="#fb7185" stroke-width="1.6" />
    <text x="735" y="298" text-anchor="middle" class="node-label" fill="#fafaf9">EVAL &amp; TRACES</text>

    <rect x="1022" y="274" width="114" height="32" rx="16" fill="#0f0d0c" stroke="#f59e0b" stroke-width="1.6" />
    <text x="1079" y="294" text-anchor="middle" class="node-label" fill="#fafaf9">AI / LLM OPS</text>

    <!-- LEFT COLUMN: Header, Stack Pills & Live Telemetry -->
    <rect x="54" y="36" width="{pill_width}" height="30" rx="15" fill="#0f0d0c" fill-opacity="0.90" stroke="#f59e0b" stroke-width="1.5" />
    <circle class="sonar-ring" cx="73" cy="51" r="4" fill="none" stroke="#fb7185" stroke-width="1.5" />
    <circle cx="73" cy="51" r="3.5" fill="#fb7185" />
    <text x="88" y="55" class="mono-pill">{status_text}</text>

    <text x="54" y="136" class="hero-name">Sanket Patil</text>
    <text x="56" y="176" class="focus-line">APPLIED AI  ·  AI ENGINEERING  ·  AI / LLM OPS</text>

    <text x="56" y="216" class="tagline-line">
      <tspan class="word-1">Build.</tspan>
      <tspan dx="6" class="word-2">Evaluate.</tspan>
      <tspan dx="6" class="word-3">Guard.</tspan>
      <tspan dx="6" class="word-4">Deploy.</tspan>
      <tspan dx="6" class="word-5">Observe.</tspan>
    </text>

    <g transform="translate(56, 236)">
      <rect x="0" y="0" width="144" height="32" rx="16" fill="#0f0d0c" stroke="#f59e0b" stroke-width="1.5" />
      <text x="72" y="21" text-anchor="middle" class="stack-pill">LangGraph &amp; MCP</text>

      <rect x="154" y="0" width="142" height="32" rx="16" fill="#0f0d0c" stroke="#fb7185" stroke-width="1.5" />
      <text x="225" y="21" text-anchor="middle" class="stack-pill">Azure AI Foundry</text>

      <rect x="306" y="0" width="148" height="32" rx="16" fill="#0f0d0c" stroke="#f59e0b" stroke-width="1.5" />
      <text x="380" y="21" text-anchor="middle" class="stack-pill">Vertex AI &amp; MLflow</text>
    </g>

    <!-- Daily-synced telemetry bar -->
    <rect x="54" y="294" width="490" height="68" rx="16" fill="#0f0d0c" fill-opacity="0.92" stroke="#3a322c" stroke-width="1.2" />
    <rect x="74" y="294" width="450" height="1.5" fill="url(#telemetryAccent)" />

    <circle cx="80" cy="316" r="3.2" fill="#f59e0b" />
    <text x="92" y="320" class="stat-label">1Y CONTRIBUTIONS</text>
    <text x="80" y="346" class="stat-value">{contrib_label}</text>

    <line x1="226" y1="308" x2="226" y2="350" stroke="#2c2622" stroke-width="1.2" />

    <circle cx="248" cy="316" r="3.2" fill="#fb7185" />
    <text x="260" y="320" class="stat-label">ACTIVE DAYS</text>
    <text x="248" y="346" class="stat-value">{active_label}</text>

    <line x1="382" y1="308" x2="382" y2="350" stroke="#2c2622" stroke-width="1.2" />

    <circle cx="404" cy="316" r="3.2" fill="#f59e0b" />
    <text x="416" y="320" class="stat-label">{third_label}</text>
    <text x="404" y="346" class="stat-value">{third_value}</text>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#3a322c" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated Ember Obsidian SVG banner.")
    parser.add_argument("--contributions", type=int, default=279)
    parser.add_argument("--active-days", type=int, default=37)
    parser.add_argument("--recent-30d", type=int, default=None)
    parser.add_argument(
        "--sync-date",
        default=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
    )
    parser.add_argument("--public-repos", type=int, default=None)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    out = render_banner(
        total_contributions=args.contributions,
        active_days=args.active_days,
        sync_date=args.sync_date,
        recent_30d=args.recent_30d,
        public_repos=args.public_repos,
        output_path=args.output,
    )
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
