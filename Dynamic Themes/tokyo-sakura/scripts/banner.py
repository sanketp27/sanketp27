"""Render an animated, daily-synced Tokyo Sakura SVG profile banner."""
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
    """Generate the animated Tokyo Sakura SVG profile banner."""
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
  <title id="bannerTitle">Sanket Patil — Tokyo Sakura Dynamic Profile Banner</title>
  <desc id="bannerDesc">Tokyo Sakura animated profile banner for Sanket Patil ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b0915" />
      <stop offset="55%" stop-color="#141022" />
      <stop offset="100%" stop-color="#18152b" />
    </linearGradient>

    <radialGradient id="sakuraAura" cx="14%" cy="88%" r="55%">
      <stop offset="0%" stop-color="#f472b6" stop-opacity="0.22" />
      <stop offset="52%" stop-color="#db2777" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#0b0915" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="mintAura" cx="92%" cy="12%" r="50%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.20" />
      <stop offset="50%" stop-color="#059669" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#0b0915" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="coreAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f472b6" stop-opacity="0.24" />
      <stop offset="65%" stop-color="#34d399" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#161324" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f472b6" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#34d399" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#f472b6" stop-opacity="0.85" />
    </linearGradient>

    <linearGradient id="pipelineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#f472b6" stop-opacity="0.95" />
      <stop offset="100%" stop-color="#f472b6" stop-opacity="0.85" />
    </linearGradient>

    <pattern id="sakuraGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#2c2548" stroke-width="1" stroke-opacity="0.28" />
      <circle cx="0" cy="0" r="1.1" fill="#f472b6" fill-opacity="0.22" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <path id="orbitFlowPath" d="M 706,200 C 745,200 778,200 842,200 M 958,200 C 1010,200 1040,200 1084,200" />
    <path id="fullFlowPath" d="M 660,200 Q 780,174 900,200 T 1132,200" />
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
      fill: #f472b6;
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
      letter-spacing: 0.8px;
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
    @keyframes petalDrift {{
      0%, 100% {{ transform: translate(0px, 0px); opacity: 0.25; }}
      50% {{ transform: translate(8px, -10px); opacity: 0.8; }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 64; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes w1 {{ 0%, 20%, 100% {{ fill: #cbd5e1; }} 6%, 14% {{ fill: #f472b6; }} }}
    @keyframes w2 {{ 0%, 18%, 40%, 100% {{ fill: #cbd5e1; }} 24%, 34% {{ fill: #34d399; }} }}
    @keyframes w3 {{ 0%, 38%, 60%, 100% {{ fill: #cbd5e1; }} 44%, 54% {{ fill: #f472b6; }} }}
    @keyframes w4 {{ 0%, 58%, 80%, 100% {{ fill: #cbd5e1; }} 64%, 74% {{ fill: #34d399; }} }}
    @keyframes w5 {{ 0%, 78%, 100% {{ fill: #cbd5e1; }} 84%, 94% {{ fill: #f472b6; }} }}

    .aura-1 {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-2 {{ animation: auraBreathe 9s ease-in-out infinite 2s; }}
    .orbit-cw {{ transform-origin: 900px 200px; animation: spinCW 32s linear infinite; }}
    .orbit-ccw {{ transform-origin: 900px 200px; animation: spinCCW 24s linear infinite; }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.6s ease-out infinite; }}
    .petal-a {{ animation: petalDrift 6s ease-in-out infinite; }}
    .petal-b {{ animation: petalDrift 7.5s ease-in-out infinite 1.8s; }}
    .petal-c {{ animation: petalDrift 5.4s ease-in-out infinite 3.1s; }}
    .flow-line {{ animation: flowDash 2.2s linear infinite; }}
    .word-1 {{ animation: w1 10s ease-in-out infinite; }}
    .word-2 {{ animation: w2 10s ease-in-out infinite; }}
    .word-3 {{ animation: w3 10s ease-in-out infinite; }}
    .word-4 {{ animation: w4 10s ease-in-out infinite; }}
    .word-5 {{ animation: w5 10s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect class="aura-1" x="0" y="0" width="1200" height="400" fill="url(#sakuraAura)" />
    <rect class="aura-2" x="0" y="0" width="1200" height="400" fill="url(#mintAura)" />
    <rect x="0" y="0" width="1200" height="400" fill="url(#sakuraGrid)" />

    <!-- Subtle drifting sakura & mint particles -->
    <g>
      <circle class="petal-a" cx="620" cy="76" r="2.2" fill="#f472b6" />
      <circle class="petal-b" cx="755" cy="54" r="2" fill="#34d399" />
      <circle class="petal-c" cx="1072" cy="64" r="2.4" fill="#f472b6" />
      <circle class="petal-a" cx="1136" cy="316" r="2" fill="#34d399" />
      <circle class="petal-b" cx="672" cy="336" r="2.2" fill="#f472b6" />
    </g>

    <!-- RIGHT SIDE: Concentric Orbital Agentic Systems -->
    <circle cx="900" cy="200" r="185" fill="url(#coreAura)" />

    <!-- Flowing horizontal wave connecting Retrieve -> Agentic Systems -> Observe -->
    <use href="#fullFlowPath" fill="none" stroke="url(#pipelineGrad)" stroke-width="1.6" stroke-opacity="0.35" />
    <use href="#fullFlowPath" class="flow-line" fill="none" stroke="#f9a8d4" stroke-width="2" stroke-dasharray="10 54" stroke-linecap="round" stroke-opacity="0.85" />
    <g filter="url(#glowSoft)">
      <circle r="3.6" fill="#f8fafc">
        <animateMotion dur="4.4s" repeatCount="indefinite" begin="0s">
          <mpath href="#fullFlowPath" />
        </animateMotion>
      </circle>
      <circle r="3" fill="#34d399">
        <animateMotion dur="4.4s" repeatCount="indefinite" begin="2.2s">
          <mpath href="#fullFlowPath" />
        </animateMotion>
      </circle>
    </g>

    <!-- Rotating outer & middle orbital rings with glowing satellites -->
    <g class="orbit-cw">
      <circle cx="900" cy="200" r="144" fill="none" stroke="#f472b6" stroke-opacity="0.36" stroke-width="1.4" stroke-dasharray="5 7" />
      <circle cx="1002" cy="98" r="5.5" fill="#f472b6" filter="url(#glowSoft)" />
      <circle cx="1025" cy="272" r="5.5" fill="#f472b6" filter="url(#glowSoft)" />
    </g>

    <g class="orbit-ccw">
      <circle cx="900" cy="200" r="104" fill="none" stroke="#34d399" stroke-opacity="0.46" stroke-width="1.5" stroke-dasharray="6 6" />
      <circle cx="808" cy="152" r="5.5" fill="#34d399" filter="url(#glowSoft)" />
      <circle cx="838" cy="284" r="5.5" fill="#34d399" filter="url(#glowSoft)" />
    </g>

    <!-- Inner ring & center Agentic Systems hub -->
    <circle cx="900" cy="200" r="68" fill="none" stroke="#f472b6" stroke-opacity="0.72" stroke-width="1.8" />
    <rect x="852" y="172" width="96" height="56" rx="16" fill="#0f0d1a" stroke="#f472b6" stroke-width="2" filter="url(#glowSoft)" />
    <text x="900" y="196" text-anchor="middle" class="node-label" fill="#f472b6">AGENTIC</text>
    <text x="900" y="214" text-anchor="middle" class="node-label" fill="#f8fafc">SYSTEMS</text>

    <!-- Left & Right flanking pills -->
    <rect x="610" y="182" width="96" height="36" rx="18" fill="#0f0d1a" stroke="#34d399" stroke-width="1.8" />
    <text x="658" y="204" text-anchor="middle" class="node-label" fill="#f8fafc">RETRIEVE</text>

    <rect x="1084" y="182" width="92" height="36" rx="18" fill="#0f0d1a" stroke="#f472b6" stroke-width="1.8" />
    <text x="1130" y="204" text-anchor="middle" class="node-label" fill="#f8fafc">OBSERVE</text>

    <!-- LEFT COLUMN: Header, Stack Pills & Live Telemetry -->
    <rect x="54" y="36" width="{pill_width}" height="30" rx="15" fill="#0f0d1a" fill-opacity="0.90" stroke="#f472b6" stroke-width="1.5" />
    <circle class="sonar-ring" cx="73" cy="51" r="4" fill="none" stroke="#34d399" stroke-width="1.5" />
    <circle cx="73" cy="51" r="3.5" fill="#34d399" />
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

    <!-- Stack pills -->
    <g transform="translate(56, 236)">
      <rect x="0" y="0" width="144" height="32" rx="16" fill="#0f0d1a" stroke="#f472b6" stroke-width="1.5" />
      <text x="72" y="21" text-anchor="middle" class="stack-pill">LangGraph &amp; MCP</text>

      <rect x="154" y="0" width="142" height="32" rx="16" fill="#0f0d1a" stroke="#34d399" stroke-width="1.5" />
      <text x="225" y="21" text-anchor="middle" class="stack-pill">Azure AI Foundry</text>

      <rect x="306" y="0" width="148" height="32" rx="16" fill="#0f0d1a" stroke="#f472b6" stroke-width="1.5" />
      <text x="380" y="21" text-anchor="middle" class="stack-pill">Vertex AI &amp; MLflow</text>
    </g>

    <!-- Daily-synced telemetry bar -->
    <rect x="54" y="294" width="490" height="68" rx="16" fill="#0f0d1a" fill-opacity="0.92" stroke="#342d54" stroke-width="1.2" />
    <rect x="74" y="294" width="450" height="1.5" fill="url(#telemetryAccent)" />

    <circle cx="80" cy="316" r="3.2" fill="#f472b6" />
    <text x="92" y="320" class="stat-label">1Y CONTRIBUTIONS</text>
    <text x="80" y="346" class="stat-value">{contrib_label}</text>

    <line x1="226" y1="308" x2="226" y2="350" stroke="#272140" stroke-width="1.2" />

    <circle cx="248" cy="316" r="3.2" fill="#34d399" />
    <text x="260" y="320" class="stat-label">ACTIVE DAYS</text>
    <text x="248" y="346" class="stat-value">{active_label}</text>

    <line x1="382" y1="308" x2="382" y2="350" stroke="#272140" stroke-width="1.2" />

    <circle cx="404" cy="316" r="3.2" fill="#f472b6" />
    <text x="416" y="320" class="stat-label">{third_label}</text>
    <text x="404" y="346" class="stat-value">{third_value}</text>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#342d54" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated Tokyo Sakura SVG banner.")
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
