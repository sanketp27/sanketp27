"""Render an animated, daily-synced Code IDE SVG profile banner."""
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
    """Generate the animated Code IDE SVG profile banner."""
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
  <title id="bannerTitle">Sanket Patil — Code IDE Dynamic Profile Banner</title>
  <desc id="bannerDesc">Code IDE animated profile banner for Sanket Patil ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b0d12" />
      <stop offset="55%" stop-color="#11141c" />
      <stop offset="100%" stop-color="#151923" />
    </linearGradient>

    <radialGradient id="blueAura" cx="82%" cy="18%" r="52%">
      <stop offset="0%" stop-color="#60a5fa" stop-opacity="0.14" />
      <stop offset="58%" stop-color="#2563eb" stop-opacity="0.04" />
      <stop offset="100%" stop-color="#0d0f15" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="amberAura" cx="14%" cy="90%" r="48%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#0d0f15" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#60a5fa" stop-opacity="0.88" />
      <stop offset="50%" stop-color="#fbbf24" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#60a5fa" stop-opacity="0.88" />
    </linearGradient>

    <pattern id="ideGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#212633" stroke-width="1" stroke-opacity="0.34" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>

  <style>
    .hero-name {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 66px;
      font-weight: 800;
      fill: #f1f5f9;
      letter-spacing: -1.4px;
    }}
    .focus-line {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 15.5px;
      font-weight: 700;
      fill: #60a5fa;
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
      fill: #f1f5f9;
      letter-spacing: 1.1px;
    }}
    .stack-pill {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 13px;
      font-weight: 700;
      fill: #f1f5f9;
    }}
    .stat-value {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 700;
      fill: #f1f5f9;
    }}
    .stat-label {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10px;
      font-weight: 600;
      fill: #94a3b8;
      letter-spacing: 1px;
    }}
    .ide-tab {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11.5px;
      font-weight: 700;
    }}
    .code-ln {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 12px;
      fill: #475569;
    }}
    .code-txt {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 12.5px;
      font-weight: 500;
    }}
    .ide-badge {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10.5px;
      font-weight: 700;
      fill: #f1f5f9;
      letter-spacing: 0.9px;
    }}

    @keyframes auraBreathe {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes activeLineMove {{
      0%, 14% {{ transform: translateY(0px); }}
      18%, 32% {{ transform: translateY(25px); }}
      36%, 50% {{ transform: translateY(50px); }}
      54%, 68% {{ transform: translateY(75px); }}
      72%, 86% {{ transform: translateY(100px); }}
      90%, 100% {{ transform: translateY(0px); }}
    }}
    @keyframes cursorBlink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulseRing {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      75% {{ transform: scale(2.2); opacity: 0; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @keyframes w1 {{ 0%, 20%, 100% {{ fill: #cbd5e1; }} 6%, 14% {{ fill: #60a5fa; }} }}
    @keyframes w2 {{ 0%, 18%, 40%, 100% {{ fill: #cbd5e1; }} 24%, 34% {{ fill: #fbbf24; }} }}
    @keyframes w3 {{ 0%, 38%, 60%, 100% {{ fill: #cbd5e1; }} 44%, 54% {{ fill: #60a5fa; }} }}
    @keyframes w4 {{ 0%, 58%, 80%, 100% {{ fill: #cbd5e1; }} 64%, 74% {{ fill: #fbbf24; }} }}
    @keyframes w5 {{ 0%, 78%, 100% {{ fill: #cbd5e1; }} 84%, 94% {{ fill: #60a5fa; }} }}

    .aura-1 {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-2 {{ animation: auraBreathe 9s ease-in-out infinite 2s; }}
    .active-line {{ animation: activeLineMove 8.4s ease-in-out infinite; }}
    .cursor-blink {{ animation: cursorBlink 1.1s steps(1, end) infinite; }}
    .sonar-ring {{ transform-box: fill-box; transform-origin: center; animation: pulseRing 2.6s ease-out infinite; }}
    .word-1 {{ animation: w1 10s ease-in-out infinite; }}
    .word-2 {{ animation: w2 10s ease-in-out infinite; }}
    .word-3 {{ animation: w3 10s ease-in-out infinite; }}
    .word-4 {{ animation: w4 10s ease-in-out infinite; }}
    .word-5 {{ animation: w5 10s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect class="aura-1" x="0" y="0" width="1200" height="400" fill="url(#blueAura)" />
    <rect class="aura-2" x="0" y="0" width="1200" height="400" fill="url(#amberAura)" />
    <rect x="0" y="0" width="1200" height="400" fill="url(#ideGrid)" />

    <!-- RIGHT SIDE: Live IDE Editor Window -->
    <g>
      <rect x="614" y="42" width="540" height="316" rx="18" fill="#0d0f15" fill-opacity="0.96" stroke="#2e3547" stroke-width="1.5" filter="url(#glowSoft)" />
      <!-- Title bar & tabs -->
      <path d="M 614,60 A 18,18 0 0 1 632,42 L 1136,42 A 18,18 0 0 1 1154,60 L 1154,84 L 614,84 Z" fill="#181c26" />
      <line x1="614" y1="84" x2="1154" y2="84" stroke="#2e3547" stroke-width="1.2" />

      <circle cx="638" cy="63" r="4.5" fill="#ef4444" />
      <circle cx="654" cy="63" r="4.5" fill="#fbbf24" />
      <circle cx="670" cy="63" r="4.5" fill="#4ade80" />

      <rect x="692" y="49" width="112" height="28" rx="14" fill="#0d0f15" stroke="#60a5fa" stroke-width="1.4" />
      <text x="748" y="67" text-anchor="middle" class="ide-tab" fill="#f1f5f9">agent_ops.py</text>
      <text x="866" y="67" text-anchor="middle" class="ide-tab" fill="#64748b">guardrails.yaml</text>

      <!-- Active line highlight bar -->
      <rect class="active-line" x="622" y="131" width="524" height="22" rx="5" fill="#60a5fa" fill-opacity="0.09" />

      <!-- Line numbers -->
      <text x="634" y="121" class="code-ln">01</text>
      <text x="634" y="146" class="code-ln">02</text>
      <text x="634" y="171" class="code-ln">03</text>
      <text x="634" y="196" class="code-ln">04</text>
      <text x="634" y="221" class="code-ln">05</text>
      <text x="634" y="246" class="code-ln">06</text>
      <text x="634" y="271" class="code-ln">07</text>

      <!-- Syntax-highlighted code -->
      <text x="666" y="121" class="code-txt">
        <tspan fill="#fbbf24">@agent.workflow</tspan><tspan fill="#94a3b8">(trace=True)</tspan>
      </text>
      <text x="666" y="146" class="code-txt">
        <tspan fill="#60a5fa">async def </tspan><tspan fill="#7dd3fc">execute_task</tspan><tspan fill="#e2e8f0">(query: str):</tspan>
      </text>
      <text x="690" y="171" class="code-txt">
        <tspan fill="#e2e8f0">ctx = </tspan><tspan fill="#60a5fa">await </tspan><tspan fill="#e2e8f0">retriever.search(query)</tspan>
      </text>
      <text x="690" y="196" class="code-txt">
        <tspan fill="#e2e8f0">draft = </tspan><tspan fill="#60a5fa">await </tspan><tspan fill="#e2e8f0">langgraph.run(ctx, tools=mcp)</tspan>
      </text>
      <text x="690" y="221" class="code-txt">
        <tspan fill="#e2e8f0">verdict = </tspan><tspan fill="#fbbf24">guardrails.check</tspan><tspan fill="#e2e8f0">(draft, policy="strict")</tspan>
      </text>
      <text x="690" y="246" class="code-txt">
        <tspan fill="#60a5fa">metrics.record</tspan><tspan fill="#e2e8f0">(verdict.latency, verdict.grounded)</tspan>
      </text>
      <text x="690" y="271" class="code-txt">
        <tspan fill="#60a5fa">return </tspan><tspan fill="#4ade80">verdict.safe_output</tspan>
      </text>
      <rect class="cursor-blink" x="892" y="259" width="7" height="14" rx="1" fill="#60a5fa" />

      <!-- Bottom IDE telemetry pill -->
      <rect x="640" y="302" width="286" height="30" rx="15" fill="#0b1512" stroke="#4ade80" stroke-width="1.3" />
      <circle class="sonar-ring" cx="657" cy="317" r="3.8" fill="none" stroke="#4ade80" stroke-width="1.3" />
      <circle cx="657" cy="317" r="3" fill="#4ade80" />
      <text x="670" y="321" class="ide-badge">PASS · 0 PII LEAKS · OTEL TRACED</text>
    </g>

    <!-- LEFT COLUMN: Header, Stack Pills & Live Telemetry -->
    <rect x="54" y="36" width="{pill_width}" height="30" rx="15" fill="#0d0f15" fill-opacity="0.90" stroke="#60a5fa" stroke-width="1.5" />
    <circle class="sonar-ring" cx="73" cy="51" r="4" fill="none" stroke="#fbbf24" stroke-width="1.5" />
    <circle cx="73" cy="51" r="3.5" fill="#fbbf24" />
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
      <rect x="0" y="0" width="144" height="32" rx="16" fill="#0d0f15" stroke="#60a5fa" stroke-width="1.5" />
      <text x="72" y="21" text-anchor="middle" class="stack-pill">LangGraph &amp; MCP</text>

      <rect x="154" y="0" width="142" height="32" rx="16" fill="#0d0f15" stroke="#fbbf24" stroke-width="1.5" />
      <text x="225" y="21" text-anchor="middle" class="stack-pill">Azure AI Foundry</text>

      <rect x="306" y="0" width="148" height="32" rx="16" fill="#0d0f15" stroke="#60a5fa" stroke-width="1.5" />
      <text x="380" y="21" text-anchor="middle" class="stack-pill">Vertex AI &amp; MLflow</text>
    </g>

    <!-- Daily-synced telemetry bar -->
    <rect x="54" y="294" width="490" height="68" rx="16" fill="#0d0f15" fill-opacity="0.92" stroke="#2e3547" stroke-width="1.2" />
    <rect x="74" y="294" width="450" height="1.5" fill="url(#telemetryAccent)" />

    <circle cx="80" cy="316" r="3.2" fill="#60a5fa" />
    <text x="92" y="320" class="stat-label">1Y CONTRIBUTIONS</text>
    <text x="80" y="346" class="stat-value">{contrib_label}</text>

    <line x1="226" y1="308" x2="226" y2="350" stroke="#212633" stroke-width="1.2" />

    <circle cx="248" cy="316" r="3.2" fill="#fbbf24" />
    <text x="260" y="320" class="stat-label">ACTIVE DAYS</text>
    <text x="248" y="346" class="stat-value">{active_label}</text>

    <line x1="382" y1="308" x2="382" y2="350" stroke="#212633" stroke-width="1.2" />

    <circle cx="404" cy="316" r="3.2" fill="#60a5fa" />
    <text x="416" y="320" class="stat-label">{third_label}</text>
    <text x="404" y="346" class="stat-value">{third_value}</text>
  </g>

  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#2e3547" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated Code IDE SVG banner.")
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
