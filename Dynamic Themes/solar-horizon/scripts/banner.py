"""Render an animated, daily-synced Solar Horizon SVG profile banner."""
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
    """Generate the animated Solar Horizon SVG profile banner."""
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
  <title id="bannerTitle">Sanket Patil — Solar Horizon Dynamic Profile Banner</title>
  <desc id="bannerDesc">Solar Horizon animated profile banner for Sanket Patil ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090d13" />
      <stop offset="55%" stop-color="#0f151f" />
      <stop offset="100%" stop-color="#131922" />
    </linearGradient>

    <radialGradient id="skyAura" cx="84%" cy="48%" r="48%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.18" />
      <stop offset="55%" stop-color="#0284c7" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#0c1016" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="solarAura" cx="83%" cy="52%" r="28%">
      <stop offset="0%" stop-color="#fb923c" stop-opacity="0.22" />
      <stop offset="70%" stop-color="#ea580c" stop-opacity="0.04" />
      <stop offset="100%" stop-color="#0c1016" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fb923c" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#fb923c" stop-opacity="0.85" />
    </linearGradient>

    <pattern id="horizonGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#212b3a" stroke-width="1" stroke-opacity="0.34" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <path id="feedTop" d="M 744,124 L 916,200" />
    <path id="feedMid" d="M 744,200 L 916,200" />
    <path id="feedBot" d="M 744,276 L 916,200" />
  </defs>

  <style>
    .hero-name {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 66px;
      font-weight: 800;
      fill: #f8fafc;
      letter-spacing: -1.4px;
    }}
    .focus-line {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 15.5px;
      font-weight: 700;
      fill: #fb923c;
      letter-spacing: 1.5px;
    }}
    .tagline-line {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 500;
      fill: #cbd5e1;
    }}
    .mono-pill {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11.5px;
      font-weight: 700;
      fill: #f8fafc;
      letter-spacing: 1.1px;
    }}
    .stack-pill {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 13px;
      font-weight: 700;
      fill: #f8fafc;
    }}
    .stat-value {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 700;
      fill: #f8fafc;
    }}
    .stat-label {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10px;
      font-weight: 600;
      fill: #94a3b8;
      letter-spacing: 1px;
    }}
    .node-label {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.9px;
    }}
    .core-title {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 18px;
      font-weight: 800;
      fill: #f8fafc;
      letter-spacing: 0.6px;
    }}
    .core-sub {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11px;
      font-weight: 700;
      fill: #fb923c;
      letter-spacing: 1.5px;
    }}

    @keyframes auraBreathe {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes spinCW {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes spinCCW {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes pulseRing {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      75% {{ transform: scale(2.2); opacity: 0; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 48; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes w1 {{ 0%, 20%, 100% {{ fill: #cbd5e1; }} 6%, 14% {{ fill: #fb923c; }} }}
    @keyframes w2 {{ 0%, 18%, 40%, 100% {{ fill: #cbd5e1; }} 24%, 34% {{ fill: #38bdf8; }} }}
    @keyframes w3 {{ 0%, 38%, 60%, 100% {{ fill: #cbd5e1; }} 44%, 54% {{ fill: #fb923c; }} }}
    @keyframes w4 {{ 0%, 58%, 80%, 100% {{ fill: #cbd5e1; }} 64%, 74% {{ fill: #38bdf8; }} }}
    @keyframes w5 {{ 0%, 78%, 100% {{ fill: #cbd5e1; }} 84%, 94% {{ fill: #fb923c; }} }}

    .aura-1 {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-2 {{ animation: auraBreathe 5.5s ease-in-out infinite 1.5s; }}
    .orbit-cw {{ transform-origin: 985px 200px; animation: spinCW 34s linear infinite; }}
    .orbit-ccw {{ transform-origin: 985px 200px; animation: spinCCW 22s linear infinite; }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.6s ease-out infinite; }}
    .beam-flow {{ animation: flowDash 1.8s linear infinite; }}
    .word-1 {{ animation: w1 10s ease-in-out infinite; }}
    .word-2 {{ animation: w2 10s ease-in-out infinite; }}
    .word-3 {{ animation: w3 10s ease-in-out infinite; }}
    .word-4 {{ animation: w4 10s ease-in-out infinite; }}
    .word-5 {{ animation: w5 10s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect class="aura-1" x="0" y="0" width="1200" height="400" fill="url(#skyAura)" />
    <rect class="aura-2" x="0" y="0" width="1200" height="400" fill="url(#solarAura)" />
    <rect x="0" y="0" width="1200" height="400" fill="url(#horizonGrid)" />

    <!-- RIGHT SIDE: Vector / Agents / Evals -> AI Ops Engine Core -->
    <!-- Converging feed beams -->
    <use href="#feedTop" fill="none" stroke="#38bdf8" stroke-opacity="0.48" stroke-width="1.5" />
    <use href="#feedMid" fill="none" stroke="#fb923c" stroke-opacity="0.58" stroke-width="1.6" />
    <use href="#feedBot" fill="none" stroke="#38bdf8" stroke-opacity="0.48" stroke-width="1.5" />

    <use href="#feedTop" class="beam-flow" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="10 38" stroke-linecap="round" />
    <use href="#feedMid" class="beam-flow" fill="none" stroke="#fdba74" stroke-width="2" stroke-dasharray="10 38" stroke-linecap="round" />
    <use href="#feedBot" class="beam-flow" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="10 38" stroke-linecap="round" />

    <!-- Animated glowing data pulses traveling into the AI Ops Engine -->
    <g filter="url(#glowSoft)">
      <circle r="3.4" fill="#38bdf8">
        <animateMotion dur="2.8s" repeatCount="indefinite" begin="0s">
          <mpath href="#feedTop" />
        </animateMotion>
      </circle>
      <circle r="3.8" fill="#fb923c">
        <animateMotion dur="2.8s" repeatCount="indefinite" begin="0.9s">
          <mpath href="#feedMid" />
        </animateMotion>
      </circle>
      <circle r="3.4" fill="#38bdf8">
        <animateMotion dur="2.8s" repeatCount="indefinite" begin="1.8s">
          <mpath href="#feedBot" />
        </animateMotion>
      </circle>
    </g>

    <!-- Feed pills -->
    <rect x="652" y="106" width="84" height="34" rx="17" fill="#0c1016" stroke="#38bdf8" stroke-width="1.8" />
    <text x="694" y="127" text-anchor="middle" class="node-label" fill="#f8fafc">VECTOR</text>

    <rect x="652" y="183" width="84" height="34" rx="17" fill="#0c1016" stroke="#fb923c" stroke-width="1.8" />
    <text x="694" y="204" text-anchor="middle" class="node-label" fill="#f8fafc">AGENTS</text>

    <rect x="652" y="260" width="84" height="34" rx="17" fill="#0c1016" stroke="#38bdf8" stroke-width="1.8" />
    <text x="694" y="281" text-anchor="middle" class="node-label" fill="#f8fafc">EVALS</text>

    <!-- Concentric rotating AI OPS ENGINE rings -->
    <g class="orbit-cw">
      <circle cx="985" cy="200" r="142" fill="none" stroke="#38bdf8" stroke-opacity="0.34" stroke-width="1.5" stroke-dasharray="14 8" />
      <circle cx="985" cy="58" r="4" fill="#38bdf8" filter="url(#glowSoft)" />
      <circle cx="985" cy="342" r="4" fill="#38bdf8" filter="url(#glowSoft)" />
    </g>
    <g class="orbit-ccw">
      <circle cx="985" cy="200" r="100" fill="none" stroke="#fb923c" stroke-opacity="0.52" stroke-width="1.6" stroke-dasharray="10 6" />
      <circle cx="885" cy="200" r="4" fill="#fb923c" filter="url(#glowSoft)" />
      <circle cx="1085" cy="200" r="4" fill="#fb923c" filter="url(#glowSoft)" />
    </g>

    <circle cx="985" cy="200" r="68" fill="#0c1016" stroke="#fb923c" stroke-width="2.4" filter="url(#glowSoft)" />
    <text x="985" y="195" text-anchor="middle" class="core-title">AI OPS</text>
    <text x="985" y="216" text-anchor="middle" class="core-sub">ENGINE</text>

    <!-- LEFT COLUMN: Header, Stack Pills & Live Telemetry -->
    <rect x="54" y="36" width="{pill_width}" height="30" rx="15" fill="#0c1016" fill-opacity="0.90" stroke="#fb923c" stroke-width="1.5" />
    <circle class="sonar-ring" cx="73" cy="51" r="4" fill="none" stroke="#38bdf8" stroke-width="1.5" />
    <circle cx="73" cy="51" r="3.5" fill="#38bdf8" />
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
      <rect x="0" y="0" width="144" height="32" rx="16" fill="#0c1016" stroke="#fb923c" stroke-width="1.5" />
      <text x="72" y="21" text-anchor="middle" class="stack-pill">LangGraph &amp; MCP</text>

      <rect x="154" y="0" width="142" height="32" rx="16" fill="#0c1016" stroke="#38bdf8" stroke-width="1.5" />
      <text x="225" y="21" text-anchor="middle" class="stack-pill">Azure AI Foundry</text>

      <rect x="306" y="0" width="148" height="32" rx="16" fill="#0c1016" stroke="#fb923c" stroke-width="1.5" />
      <text x="380" y="21" text-anchor="middle" class="stack-pill">Vertex AI &amp; MLflow</text>
    </g>

    <!-- Daily-synced telemetry bar -->
    <rect x="54" y="294" width="490" height="68" rx="16" fill="#0c1016" fill-opacity="0.92" stroke="#2c384a" stroke-width="1.2" />
    <rect x="74" y="294" width="450" height="1.5" fill="url(#telemetryAccent)" />

    <circle cx="80" cy="316" r="3.2" fill="#fb923c" />
    <text x="92" y="320" class="stat-label">1Y CONTRIBUTIONS</text>
    <text x="80" y="346" class="stat-value">{contrib_label}</text>

    <line x1="226" y1="308" x2="226" y2="350" stroke="#212b3a" stroke-width="1.2" />

    <circle cx="248" cy="316" r="3.2" fill="#38bdf8" />
    <text x="260" y="320" class="stat-label">ACTIVE DAYS</text>
    <text x="248" y="346" class="stat-value">{active_label}</text>

    <line x1="382" y1="308" x2="382" y2="350" stroke="#212b3a" stroke-width="1.2" />

    <circle cx="404" cy="316" r="3.2" fill="#fb923c" />
    <text x="416" y="320" class="stat-label">{third_label}</text>
    <text x="404" y="346" class="stat-value">{third_value}</text>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#2c384a" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated Solar Horizon SVG banner.")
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
