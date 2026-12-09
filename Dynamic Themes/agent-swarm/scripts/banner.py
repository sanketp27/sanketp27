"""Render an animated, daily-synced Agent Swarm SVG profile banner."""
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
    """Generate the animated Agent Swarm SVG profile banner."""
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
  <title id="bannerTitle">Sanket Patil — Agent Swarm Dynamic Profile Banner</title>
  <desc id="bannerDesc">Agent Swarm animated profile banner for Sanket Patil ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050a0e" />
      <stop offset="55%" stop-color="#091117" />
      <stop offset="100%" stop-color="#0d1820" />
    </linearGradient>

    <radialGradient id="hubAura" cx="76%" cy="50%" r="44%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.18" />
      <stop offset="55%" stop-color="#0891b2" stop-opacity="0.05" />
      <stop offset="100%" stop-color="#060b0f" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="roseAura" cx="92%" cy="18%" r="42%">
      <stop offset="0%" stop-color="#fb7185" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#060b0f" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.88" />
      <stop offset="50%" stop-color="#fb7185" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0.88" />
    </linearGradient>

    <pattern id="swarmGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#152734" stroke-width="1" stroke-opacity="0.34" />
      <circle cx="0" cy="0" r="1" fill="#22d3ee" fill-opacity="0.18" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <!-- Routing links between satellites and Orchestrator Hub (center 895, 200) -->
    <path id="linkPlanner" d="M 730,136 L 842,184" />
    <path id="linkRetriever" d="M 895,172 L 1060,136" />
    <path id="linkTools" d="M 730,264 L 842,216" />
    <path id="linkGuardrail" d="M 948,216 L 1060,264" />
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
      fill: #22d3ee;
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
    .agent-kicker {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.9px;
    }}
    .agent-title {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 13.5px;
      font-weight: 700;
      fill: #f8fafc;
    }}
    .hub-kicker {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11.5px;
      font-weight: 700;
      fill: #22d3ee;
      letter-spacing: 1px;
    }}
    .hub-title {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 12px;
      font-weight: 600;
      fill: #f8fafc;
    }}

    @keyframes auraBreathe {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 36; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes pulseRing {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      75% {{ transform: scale(2.2); opacity: 0; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @keyframes nodeBeat1 {{ 0%, 40%, 100% {{ opacity: 0.86; }} 16% {{ opacity: 1; }} }}
    @keyframes nodeBeat2 {{ 0%, 20%, 60%, 100% {{ opacity: 0.86; }} 38% {{ opacity: 1; }} }}
    @keyframes nodeBeat3 {{ 0%, 40%, 80%, 100% {{ opacity: 0.86; }} 60% {{ opacity: 1; }} }}
    @keyframes nodeBeat4 {{ 0%, 62%, 100% {{ opacity: 0.86; }} 82% {{ opacity: 1; }} }}
    @keyframes w1 {{ 0%, 20%, 100% {{ fill: #cbd5e1; }} 6%, 14% {{ fill: #22d3ee; }} }}
    @keyframes w2 {{ 0%, 18%, 40%, 100% {{ fill: #cbd5e1; }} 24%, 34% {{ fill: #fb7185; }} }}
    @keyframes w3 {{ 0%, 38%, 60%, 100% {{ fill: #cbd5e1; }} 44%, 54% {{ fill: #22d3ee; }} }}
    @keyframes w4 {{ 0%, 58%, 80%, 100% {{ fill: #cbd5e1; }} 64%, 74% {{ fill: #fb7185; }} }}
    @keyframes w5 {{ 0%, 78%, 100% {{ fill: #cbd5e1; }} 84%, 94% {{ fill: #22d3ee; }} }}

    .aura-1 {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-2 {{ animation: auraBreathe 9s ease-in-out infinite 2s; }}
    .link-dash {{ animation: flowDash 1.8s linear infinite; }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.6s ease-out infinite; }}
    .ag-1 {{ animation: nodeBeat1 4.8s ease-in-out infinite; }}
    .ag-2 {{ animation: nodeBeat2 4.8s ease-in-out infinite; }}
    .ag-3 {{ animation: nodeBeat3 4.8s ease-in-out infinite; }}
    .ag-4 {{ animation: nodeBeat4 4.8s ease-in-out infinite; }}
    .word-1 {{ animation: w1 10s ease-in-out infinite; }}
    .word-2 {{ animation: w2 10s ease-in-out infinite; }}
    .word-3 {{ animation: w3 10s ease-in-out infinite; }}
    .word-4 {{ animation: w4 10s ease-in-out infinite; }}
    .word-5 {{ animation: w5 10s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect class="aura-1" x="0" y="0" width="1200" height="400" fill="url(#hubAura)" />
    <rect class="aura-2" x="0" y="0" width="1200" height="400" fill="url(#roseAura)" />
    <rect x="0" y="0" width="1200" height="400" fill="url(#swarmGrid)" />

    <!-- RIGHT SIDE: Multi-Agent Swarm Topology -->
    <!-- Dashed routing conduits -->
    <use href="#linkPlanner" class="link-dash" fill="none" stroke="#22d3ee" stroke-opacity="0.58" stroke-width="1.6" stroke-dasharray="6 6" />
    <use href="#linkRetriever" class="link-dash" fill="none" stroke="#fb7185" stroke-opacity="0.58" stroke-width="1.6" stroke-dasharray="6 6" />
    <use href="#linkTools" class="link-dash" fill="none" stroke="#fb7185" stroke-opacity="0.58" stroke-width="1.6" stroke-dasharray="6 6" />
    <use href="#linkGuardrail" class="link-dash" fill="none" stroke="#22d3ee" stroke-opacity="0.58" stroke-width="1.6" stroke-dasharray="6 6" />

    <!-- Animated message packets routing across the swarm -->
    <g filter="url(#glowSoft)">
      <circle r="3.4" fill="#22d3ee">
        <animateMotion dur="2.4s" repeatCount="indefinite" begin="0s">
          <mpath href="#linkPlanner" />
        </animateMotion>
      </circle>
      <circle r="3.4" fill="#fb7185">
        <animateMotion dur="2.4s" repeatCount="indefinite" begin="0.6s">
          <mpath href="#linkRetriever" />
        </animateMotion>
      </circle>
      <circle r="3.4" fill="#fb7185">
        <animateMotion dur="2.4s" repeatCount="indefinite" begin="1.2s">
          <mpath href="#linkTools" />
        </animateMotion>
      </circle>
      <circle r="3.4" fill="#22d3ee">
        <animateMotion dur="2.4s" repeatCount="indefinite" begin="1.8s">
          <mpath href="#linkGuardrail" />
        </animateMotion>
      </circle>
    </g>

    <!-- Satellite Agent 1: PLANNER (top-left) -->
    <g class="ag-1">
      <rect x="646" y="88" width="142" height="54" rx="14" fill="#060b0f" stroke="#22d3ee" stroke-width="1.6" />
      <text x="660" y="109" class="agent-kicker" fill="#22d3ee">PLANNER</text>
      <text x="660" y="129" class="agent-title">Decompose</text>
    </g>

    <!-- Satellite Agent 2: RETRIEVER (top-right) -->
    <g class="ag-2">
      <rect x="1002" y="88" width="142" height="54" rx="14" fill="#060b0f" stroke="#fb7185" stroke-width="1.6" />
      <text x="1016" y="109" class="agent-kicker" fill="#fb7185">RETRIEVER</text>
      <text x="1016" y="129" class="agent-title">RAG + Vector</text>
    </g>

    <!-- Satellite Agent 3: MCP TOOLS (bottom-left) -->
    <g class="ag-3">
      <rect x="646" y="258" width="142" height="54" rx="14" fill="#060b0f" stroke="#fb7185" stroke-width="1.6" />
      <text x="660" y="279" class="agent-kicker" fill="#fb7185">MCP TOOLS</text>
      <text x="660" y="299" class="agent-title">Route &amp; Call</text>
    </g>

    <!-- Satellite Agent 4: GUARDRAIL (bottom-right) -->
    <g class="ag-4">
      <rect x="1002" y="258" width="142" height="54" rx="14" fill="#060b0f" stroke="#22d3ee" stroke-width="1.6" />
      <text x="1016" y="279" class="agent-kicker" fill="#22d3ee">GUARDRAIL</text>
      <text x="1016" y="299" class="agent-title">Verify &amp; Audit</text>
    </g>

    <!-- Central ORCHESTRATOR Hub -->
    <rect x="826" y="168" width="138" height="64" rx="18" fill="#060b0f" stroke="#22d3ee" stroke-width="2.2" filter="url(#glowSoft)" />
    <text x="895" y="195" text-anchor="middle" class="hub-kicker">ORCHESTRATOR</text>
    <text x="895" y="216" text-anchor="middle" class="hub-title">Multi-Agent Hub</text>

    <!-- LEFT COLUMN: Header, Stack Pills & Live Telemetry -->
    <rect x="54" y="36" width="{pill_width}" height="30" rx="15" fill="#060b0f" fill-opacity="0.90" stroke="#22d3ee" stroke-width="1.5" />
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
      <rect x="0" y="0" width="144" height="32" rx="16" fill="#060b0f" stroke="#22d3ee" stroke-width="1.5" />
      <text x="72" y="21" text-anchor="middle" class="stack-pill">LangGraph &amp; MCP</text>

      <rect x="154" y="0" width="142" height="32" rx="16" fill="#060b0f" stroke="#fb7185" stroke-width="1.5" />
      <text x="225" y="21" text-anchor="middle" class="stack-pill">Azure AI Foundry</text>

      <rect x="306" y="0" width="148" height="32" rx="16" fill="#060b0f" stroke="#22d3ee" stroke-width="1.5" />
      <text x="380" y="21" text-anchor="middle" class="stack-pill">Vertex AI &amp; MLflow</text>
    </g>

    <!-- Daily-synced telemetry bar -->
    <rect x="54" y="294" width="490" height="68" rx="16" fill="#060b0f" fill-opacity="0.92" stroke="#1e3748" stroke-width="1.2" />
    <rect x="74" y="294" width="450" height="1.5" fill="url(#telemetryAccent)" />

    <circle cx="80" cy="316" r="3.2" fill="#22d3ee" />
    <text x="92" y="320" class="stat-label">1Y CONTRIBUTIONS</text>
    <text x="80" y="346" class="stat-value">{contrib_label}</text>

    <line x1="226" y1="308" x2="226" y2="350" stroke="#152734" stroke-width="1.2" />

    <circle cx="248" cy="316" r="3.2" fill="#fb7185" />
    <text x="260" y="320" class="stat-label">ACTIVE DAYS</text>
    <text x="248" y="346" class="stat-value">{active_label}</text>

    <line x1="382" y1="308" x2="382" y2="350" stroke="#152734" stroke-width="1.2" />

    <circle cx="404" cy="316" r="3.2" fill="#22d3ee" />
    <text x="416" y="320" class="stat-label">{third_label}</text>
    <text x="404" y="346" class="stat-value">{third_value}</text>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#1e3748" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated Agent Swarm SVG banner.")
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
