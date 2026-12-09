"""Render an animated, daily-synced SVG profile banner."""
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
    """Generate the animated SVG profile banner and write it to output_path."""
    contrib_label = f"{total_contributions:,}"
    active_label = f"{active_days:,}"
    if recent_30d is not None:
        third_label = "LAST 30 DAYS"
        third_value = f"{recent_30d:,}"
    else:
        third_label = "AVG / ACTIVE DAY"
        third_value = f"{total_contributions / max(active_days, 1):.1f}"
    safe_date = _escape(sync_date)

    raw_parts = ["AI ENGINEER @ L&T"]
    if public_repos is not None:
        raw_parts.append(f"{public_repos} REPOS")
    raw_parts.append(f"SYNCED {sync_date}")
    raw_status = "  ·  ".join(raw_parts)
    status_text = _escape(raw_status)
    pill_width = max(290, int(len(raw_status) * 8.3) + 50)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400" role="img" aria-labelledby="bannerTitle bannerDesc">
  <title id="bannerTitle">Sanket Patil — Applied AI, AI Engineering, AI / LLM Ops</title>
  <desc id="bannerDesc">Dynamic profile banner for Sanket Patil featuring an animated 3-stage AI pipeline (Retrieve, Reason, Observe) and daily-synced GitHub activity ({contrib_label} contributions, {active_label} active days, {third_value} {third_label.lower()}, synced {safe_date}).</desc>

  <defs>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="1200" height="400" rx="28" ry="28" />
    </clipPath>

    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050b16" />
      <stop offset="52%" stop-color="#0b1628" />
      <stop offset="100%" stop-color="#111c2e" />
    </linearGradient>

    <radialGradient id="cyanAura" cx="10%" cy="94%" r="54%">
      <stop offset="0%" stop-color="#0ea5e9" stop-opacity="0.34" />
      <stop offset="48%" stop-color="#0284c7" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#050b16" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="violetAura" cx="93%" cy="8%" r="48%">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.32" />
      <stop offset="48%" stop-color="#6d28d9" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#050b16" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="floorCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.32" />
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="floorViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#a78bfa" stop-opacity="0.34" />
      <stop offset="100%" stop-color="#a78bfa" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="conduitGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.15" />
      <stop offset="22%" stop-color="#22d3ee" stop-opacity="0.95" />
      <stop offset="52%" stop-color="#a78bfa" stop-opacity="0.95" />
      <stop offset="82%" stop-color="#22d3ee" stop-opacity="0.95" />
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0.20" />
    </linearGradient>

    <linearGradient id="telemetryAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.75" />
      <stop offset="50%" stop-color="#a78bfa" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0.75" />
    </linearGradient>

    <linearGradient id="cyanCubeBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#67e8f9" />
      <stop offset="45%" stop-color="#22d3ee" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#0891b2" stop-opacity="0.9" />
    </linearGradient>

    <linearGradient id="violetCubeBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ddd6fe" />
      <stop offset="45%" stop-color="#a78bfa" stop-opacity="0.70" />
      <stop offset="100%" stop-color="#7c3aed" stop-opacity="0.9" />
    </linearGradient>

    <linearGradient id="cubeGlassFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#162844" stop-opacity="0.88" />
      <stop offset="55%" stop-color="#0b1526" stop-opacity="0.90" />
      <stop offset="100%" stop-color="#070f1d" stop-opacity="0.94" />
    </linearGradient>

    <linearGradient id="gridSweepGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0" />
      <stop offset="45%" stop-color="#22d3ee" stop-opacity="0.06" />
      <stop offset="55%" stop-color="#a78bfa" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#a78bfa" stop-opacity="0" />
    </linearGradient>

    <pattern id="techGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#1e3554" stroke-width="1" stroke-opacity="0.34" />
      <circle cx="0" cy="0" r="1.1" fill="#38bdf8" fill-opacity="0.24" />
    </pattern>

    <filter id="glowSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <filter id="glowStrong" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="3.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <!-- Primary and secondary S-curve conduits threading through the 3 pipeline stages -->
    <path id="conduitA" d="M 550,188 C 584,188 598,208 678,192 C 758,176 786,210 868,192 C 950,174 976,208 1058,192 C 1134,177 1168,196 1212,192" />
    <path id="conduitB" d="M 550,202 C 588,208 604,176 678,192 C 752,208 784,174 868,192 C 952,210 974,176 1058,192 C 1132,206 1170,184 1212,192" />
  </defs>

  <style>
    .title-serif {{
      font-family: Georgia, "Times New Roman", Times, serif;
      font-size: 68px;
      font-weight: 700;
      fill: #f8fafc;
      letter-spacing: -0.6px;
    }}
    .focus-sans {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 15.5px;
      font-weight: 700;
      fill: #22d3ee;
      letter-spacing: 2.1px;
    }}
    .tagline-sans {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 21px;
      font-weight: 500;
      fill: #cbd5e1;
    }}
    .mono-pill {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11.5px;
      font-weight: 600;
      fill: #cbd5e1;
      letter-spacing: 1.2px;
    }}
    .stat-value {{
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      font-size: 21px;
      font-weight: 700;
      fill: #f8fafc;
    }}
    .stat-label {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 10px;
      font-weight: 600;
      fill: #94a3b8;
      letter-spacing: 1.1px;
    }}
    .stage-label {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 1.4px;
    }}

    @keyframes auraBreathe {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes gridSweep {{
      0% {{ transform: translateX(-420px); }}
      100% {{ transform: translateX(1240px); }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 96; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes flowDashReverse {{
      from {{ stroke-dashoffset: 144; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes pulseRing {{
      0% {{ transform: scale(0.8); opacity: 0.85; }}
      70% {{ transform: scale(2.1); opacity: 0; }}
      100% {{ transform: scale(2.1); opacity: 0; }}
    }}
    @keyframes nodeFloat {{
      0%, 100% {{ opacity: 0.25; transform: translateY(0px); }}
      50% {{ opacity: 0.85; transform: translateY(-5px); }}
    }}
    @keyframes cubeStage1 {{
      0%, 100% {{ opacity: 0.88; }}
      18% {{ opacity: 1; }}
      40% {{ opacity: 0.88; }}
    }}
    @keyframes cubeStage2 {{
      0%, 30%, 100% {{ opacity: 0.88; }}
      50% {{ opacity: 1; }}
      70% {{ opacity: 0.88; }}
    }}
    @keyframes cubeStage3 {{
      0%, 60%, 100% {{ opacity: 0.88; }}
      80% {{ opacity: 1; }}
      95% {{ opacity: 0.88; }}
    }}
    @keyframes wordHighlight1 {{
      0%, 24%, 100% {{ fill: #cbd5e1; }}
      8%, 18% {{ fill: #22d3ee; }}
    }}
    @keyframes wordHighlight2 {{
      0%, 22%, 48%, 100% {{ fill: #cbd5e1; }}
      30%, 40% {{ fill: #a78bfa; }}
    }}
    @keyframes wordHighlight3 {{
      0%, 46%, 72%, 100% {{ fill: #cbd5e1; }}
      54%, 64% {{ fill: #22d3ee; }}
    }}
    @keyframes wordHighlight4 {{
      0%, 70%, 96%, 100% {{ fill: #cbd5e1; }}
      78%, 88% {{ fill: #a78bfa; }}
    }}
    @keyframes barPulse1 {{
      0%, 100% {{ transform: scaleY(0.86); }}
      50% {{ transform: scaleY(1.08); }}
    }}
    @keyframes barPulse2 {{
      0%, 100% {{ transform: scaleY(1.04); }}
      50% {{ transform: scaleY(0.78); }}
    }}

    .aura-cyan {{ animation: auraBreathe 7s ease-in-out infinite; }}
    .aura-violet {{ animation: auraBreathe 9s ease-in-out infinite 2s; }}
    .grid-sweep {{ animation: gridSweep 10s linear infinite; }}
    .dash-flow-a {{ animation: flowDash 2.6s linear infinite; }}
    .dash-flow-b {{ animation: flowDashReverse 3.4s linear infinite; }}
    .sonar-ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: pulseRing 2.6s ease-out infinite;
    }}
    .ambient-node-1 {{ animation: nodeFloat 5.5s ease-in-out infinite; }}
    .ambient-node-2 {{ animation: nodeFloat 6.8s ease-in-out infinite 1.4s; }}
    .ambient-node-3 {{ animation: nodeFloat 6.1s ease-in-out infinite 2.7s; }}
    .stage-1 {{ animation: cubeStage1 5.4s ease-in-out infinite; }}
    .stage-2 {{ animation: cubeStage2 5.4s ease-in-out infinite; }}
    .stage-3 {{ animation: cubeStage3 5.4s ease-in-out infinite; }}
    .w1 {{ animation: wordHighlight1 8s ease-in-out infinite; }}
    .w2 {{ animation: wordHighlight2 8s ease-in-out infinite; }}
    .w3 {{ animation: wordHighlight3 8s ease-in-out infinite; }}
    .w4 {{ animation: wordHighlight4 8s ease-in-out infinite; }}
    .bar-a {{ transform-box: fill-box; transform-origin: bottom; animation: barPulse1 3.2s ease-in-out infinite; }}
    .bar-b {{ transform-box: fill-box; transform-origin: bottom; animation: barPulse2 3.2s ease-in-out infinite 0.5s; }}
  </style>

  <g clip-path="url(#cardClip)">
    <!-- Base surface & ambient glows -->
    <rect x="0" y="0" width="1200" height="400" fill="url(#bgGrad)" />
    <rect class="aura-cyan" x="0" y="0" width="1200" height="400" fill="url(#cyanAura)" />
    <rect class="aura-violet" x="0" y="0" width="1200" height="400" fill="url(#violetAura)" />

    <!-- Subtle orthographic grid + animated sweep -->
    <rect x="0" y="0" width="1200" height="400" fill="url(#techGrid)" />
    <rect class="grid-sweep" x="0" y="0" width="380" height="400" fill="url(#gridSweepGrad)" />

    <!-- Subtle perspective floor plane under pipeline -->
    <g stroke="#1f3a5b" stroke-opacity="0.32" stroke-width="1">
      <line x1="540" y1="288" x2="1200" y2="288" />
      <line x1="510" y1="316" x2="1200" y2="316" />
      <line x1="470" y1="350" x2="1200" y2="350" />
      <line x1="650" y1="270" x2="545" y2="400" />
      <line x1="775" y1="270" x2="710" y2="400" />
      <line x1="900" y1="270" x2="890" y2="400" />
      <line x1="1025" y1="270" x2="1075" y2="400" />
      <line x1="1145" y1="270" x2="1230" y2="400" />
    </g>

    <!-- Ambient drifting micro-nodes -->
    <g fill="#67e8f9">
      <circle class="ambient-node-1" cx="584" cy="72" r="2" />
      <circle class="ambient-node-2" cx="768" cy="54" r="1.8" fill="#c4b5fd" />
      <circle class="ambient-node-3" cx="964" cy="68" r="2.2" />
      <circle class="ambient-node-1" cx="1148" cy="96" r="1.8" fill="#c4b5fd" />
      <circle class="ambient-node-2" cx="772" cy="340" r="1.7" />
      <circle class="ambient-node-3" cx="962" cy="348" r="2" fill="#c4b5fd" />
    </g>

    <!-- Floor light reflections beneath the 3 pipeline cubes -->
    <ellipse cx="678" cy="284" rx="76" ry="20" fill="url(#floorCyan)" />
    <ellipse cx="868" cy="284" rx="76" ry="20" fill="url(#floorViolet)" />
    <ellipse cx="1058" cy="284" rx="76" ry="20" fill="url(#floorCyan)" />

    <!-- Flowing energy conduits (glow halo + core line + dashed stream) -->
    <use href="#conduitA" fill="none" stroke="url(#conduitGrad)" stroke-width="10" stroke-opacity="0.16" stroke-linecap="round" />
    <use href="#conduitB" fill="none" stroke="url(#conduitGrad)" stroke-width="8" stroke-opacity="0.12" stroke-linecap="round" />
    <use href="#conduitA" fill="none" stroke="url(#conduitGrad)" stroke-width="1.8" stroke-opacity="0.48" />
    <use href="#conduitB" fill="none" stroke="url(#conduitGrad)" stroke-width="1.4" stroke-opacity="0.34" />
    <use href="#conduitA" class="dash-flow-a" fill="none" stroke="#67e8f9" stroke-width="2.2" stroke-dasharray="16 80" stroke-linecap="round" stroke-opacity="0.85" />
    <use href="#conduitB" class="dash-flow-b" fill="none" stroke="#c4b5fd" stroke-width="1.8" stroke-dasharray="12 132" stroke-linecap="round" stroke-opacity="0.78" />

    <!-- Glowing token pulses flowing along the conduits -->
    <g filter="url(#glowStrong)">
      <circle r="4.2" fill="#ffffff">
        <animateMotion dur="4.6s" repeatCount="indefinite" begin="0s">
          <mpath href="#conduitA" />
        </animateMotion>
      </circle>
      <circle r="3.4" fill="#22d3ee">
        <animateMotion dur="4.6s" repeatCount="indefinite" begin="1.53s">
          <mpath href="#conduitA" />
        </animateMotion>
      </circle>
      <circle r="3.6" fill="#a78bfa">
        <animateMotion dur="4.6s" repeatCount="indefinite" begin="3.06s">
          <mpath href="#conduitA" />
        </animateMotion>
      </circle>
      <circle r="3.2" fill="#e0f2fe">
        <animateMotion dur="5.8s" repeatCount="indefinite" begin="0.8s">
          <mpath href="#conduitB" />
        </animateMotion>
      </circle>
      <circle r="2.8" fill="#c4b5fd">
        <animateMotion dur="5.8s" repeatCount="indefinite" begin="3.7s">
          <mpath href="#conduitB" />
        </animateMotion>
      </circle>
    </g>

    <!-- STAGE 1: RETRIEVE (Cyan glass cube) -->
    <g class="stage-1">
      <rect x="616" y="130" width="124" height="124" rx="22" fill="url(#cubeGlassFill)" stroke="url(#cyanCubeBorder)" stroke-width="2" filter="url(#glowSoft)" />
      <rect x="622" y="136" width="112" height="112" rx="17" fill="none" stroke="#67e8f9" stroke-opacity="0.22" stroke-width="1" />
      <!-- Vector / Database cylinder icon -->
      <g transform="translate(678, 192)" fill="none" stroke="#22d3ee" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
        <ellipse cx="0" cy="-22" rx="24" ry="8.5" fill="#0d273c" fill-opacity="0.7" />
        <path d="M -24,-22 L -24,22 A 24,8.5 0 0 0 24,22 L 24,-22" fill="#091a2d" fill-opacity="0.55" />
        <path d="M -24,-7 A 24,8.5 0 0 0 24,-7" />
        <path d="M -24,8 A 24,8.5 0 0 0 24,8" />
        <circle cx="13" cy="-2" r="2.2" fill="#67e8f9" stroke="none" />
        <circle cx="13" cy="13" r="2.2" fill="#67e8f9" stroke="none" />
      </g>
      <text x="678" y="302" text-anchor="middle" class="stage-label" fill="#22d3ee">01 · RETRIEVE</text>
    </g>

    <!-- STAGE 2: REASON (Violet glass cube) -->
    <g class="stage-2">
      <rect x="806" y="130" width="124" height="124" rx="22" fill="url(#cubeGlassFill)" stroke="url(#violetCubeBorder)" stroke-width="2" filter="url(#glowSoft)" />
      <rect x="812" y="136" width="112" height="112" rx="17" fill="none" stroke="#ddd6fe" stroke-opacity="0.22" stroke-width="1" />
      <!-- Neural / Agent graph icon -->
      <g transform="translate(868, 192)">
        <g stroke="#a78bfa" stroke-width="1.8" stroke-opacity="0.82">
          <line x1="0" y1="-26" x2="23" y2="-13" />
          <line x1="23" y1="-13" x2="23" y2="13" />
          <line x1="23" y1="13" x2="0" y2="26" />
          <line x1="0" y1="26" x2="-23" y2="13" />
          <line x1="-23" y1="13" x2="-23" y2="-13" />
          <line x1="-23" y1="-13" x2="0" y2="-26" />
          <line x1="0" y1="-26" x2="0" y2="26" stroke-opacity="0.55" />
          <line x1="-23" y1="-13" x2="23" y2="13" stroke-opacity="0.55" />
          <line x1="-23" y1="13" x2="23" y2="-13" stroke-opacity="0.55" />
        </g>
        <g fill="#c4b5fd" stroke="#1e1b4b" stroke-width="1.2">
          <circle cx="0" cy="-26" r="4.6" />
          <circle cx="23" cy="-13" r="4.6" />
          <circle cx="23" cy="13" r="4.6" />
          <circle cx="0" cy="26" r="4.6" />
          <circle cx="-23" cy="13" r="4.6" />
          <circle cx="-23" cy="-13" r="4.6" />
          <circle cx="0" cy="0" r="6" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="2" />
        </g>
      </g>
      <text x="868" y="302" text-anchor="middle" class="stage-label" fill="#a78bfa">02 · REASON</text>
    </g>

    <!-- STAGE 3: OBSERVE (Cyan glass cube) -->
    <g class="stage-3">
      <rect x="996" y="130" width="124" height="124" rx="22" fill="url(#cubeGlassFill)" stroke="url(#cyanCubeBorder)" stroke-width="2" filter="url(#glowSoft)" />
      <rect x="1002" y="136" width="112" height="112" rx="17" fill="none" stroke="#67e8f9" stroke-opacity="0.22" stroke-width="1" />
      <!-- Eval & Observability chart icon -->
      <g transform="translate(1058, 192)">
        <rect x="-28" y="-23" width="56" height="46" rx="9" fill="#091a2d" fill-opacity="0.7" stroke="#22d3ee" stroke-width="2" />
        <!-- Animated telemetry bars -->
        <rect class="bar-a" x="-20" y="6" width="6" height="10" rx="2" fill="#0ea5e9" />
        <rect class="bar-b" x="-10" y="2" width="6" height="14" rx="2" fill="#22d3ee" />
        <rect class="bar-a" x="0" y="-1" width="6" height="17" rx="2" fill="#38bdf8" />
        <rect class="bar-b" x="10" y="-5" width="6" height="21" rx="2" fill="#67e8f9" />
        <!-- Rising trace line -->
        <polyline points="-18,-3 -6,-10 5,-6 18,-15" fill="none" stroke="#a78bfa" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
        <circle cx="-18" cy="-3" r="2.3" fill="#e0f2fe" />
        <circle cx="-6" cy="-10" r="2.3" fill="#e0f2fe" />
        <circle cx="5" cy="-6" r="2.3" fill="#e0f2fe" />
        <circle cx="18" cy="-15" r="3" fill="#67e8f9" />
      </g>
      <text x="1058" y="302" text-anchor="middle" class="stage-label" fill="#22d3ee">03 · OBSERVE</text>
    </g>

    <!-- LEFT COLUMN: Minimalist header & live daily-synced telemetry -->
    <g>
      <!-- Status pill -->
      <rect x="54" y="42" width="{pill_width}" height="30" rx="15" fill="#0a1322" fill-opacity="0.88" stroke="#26364b" stroke-width="1.2" />
      <circle class="sonar-ring" cx="73" cy="57" r="4" fill="none" stroke="#22d3ee" stroke-width="1.5" />
      <circle cx="73" cy="57" r="3.6" fill="#22d3ee" />
      <text x="88" y="61" class="mono-pill">{status_text}</text>

      <!-- Name & Specialty -->
      <text x="54" y="148" class="title-serif">Sanket Patil</text>
      <text x="56" y="192" class="focus-sans">APPLIED AI  •  AI ENGINEERING  •  AI / LLM OPS</text>

      <!-- Animated Lifecycle Tagline -->
      <text x="56" y="236" class="tagline-sans">
        <tspan class="w1">Build.</tspan>
        <tspan dx="8" class="w2">Evaluate.</tspan>
        <tspan dx="8" class="w3">Deploy.</tspan>
        <tspan dx="8" class="w4">Observe.</tspan>
      </text>

      <!-- Daily-synced telemetry bar -->
      <rect x="54" y="282" width="490" height="72" rx="16" fill="#0a1322" fill-opacity="0.90" stroke="#24354c" stroke-width="1.2" />
      <rect x="74" y="282" width="450" height="1.5" fill="url(#telemetryAccent)" />

      <!-- Metric 1 -->
      <circle cx="80" cy="306" r="3.2" fill="#22d3ee" />
      <text x="92" y="310" class="stat-label">1Y CONTRIBUTIONS</text>
      <text x="80" y="338" class="stat-value">{contrib_label}</text>

      <line x1="226" y1="296" x2="226" y2="340" stroke="#1e2d44" stroke-width="1.2" />

      <!-- Metric 2 -->
      <circle cx="248" cy="306" r="3.2" fill="#a78bfa" />
      <text x="260" y="310" class="stat-label">ACTIVE DAYS</text>
      <text x="248" y="338" class="stat-value">{active_label}</text>

      <line x1="382" y1="296" x2="382" y2="340" stroke="#1e2d44" stroke-width="1.2" />

      <!-- Metric 3 -->
      <circle cx="404" cy="306" r="3.2" fill="#22d3ee" />
      <text x="416" y="310" class="stat-label">{third_label}</text>
      <text x="404" y="338" class="stat-value">{third_value}</text>
    </g>
  </g>

  <!-- Crisp outer card border -->
  <rect x="1" y="1" width="1198" height="398" rx="27" ry="27" fill="none" stroke="#26364b" stroke-width="1.5" />
</svg>
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(svg, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the animated SVG profile banner.")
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
        recent_30d=args.recent_30d,
        sync_date=args.sync_date,
        public_repos=args.public_repos,
        output_path=args.output,
    )
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
