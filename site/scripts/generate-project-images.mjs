import sharp from 'sharp';
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';

const outDir = resolve('public/images/projects');
mkdirSync(outDir, { recursive: true });

const W = 1170; // 2x of 585
const H = 1560; // 2x of 780

function baseSvg(inner, w = W, h = H) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
  <defs>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="55" />
    </filter>
    <filter id="softBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="24" />
    </filter>
    <filter id="cardShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="28" stdDeviation="32" flood-color="#120c2c" flood-opacity="0.42" />
    </filter>
    <linearGradient id="bgDark" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#16122c" />
      <stop offset="52%" stop-color="#0b0916" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="bgLight" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f5f6ff" />
      <stop offset="55%" stop-color="#e8eaff" />
      <stop offset="100%" stop-color="#dadcf8" />
    </linearGradient>
    <linearGradient id="violetGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#9188ec" />
      <stop offset="50%" stop-color="#7163f1" />
      <stop offset="100%" stop-color="#3c30a3" />
    </linearGradient>
    <linearGradient id="mintGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#72e3a1" />
      <stop offset="100%" stop-color="#7163f1" />
    </linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.04" />
    </linearGradient>
    <linearGradient id="glassLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.96" />
      <stop offset="100%" stop-color="#eef0ff" stop-opacity="0.88" />
    </linearGradient>
  </defs>
  ${inner}
</svg>`;
}

const assets = {
  'nischay.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="640" r="340" fill="#7163f1" opacity="0.48" filter="url(#glow)" />
      <circle cx="840" cy="1120" r="260" fill="#9188ec" opacity="0.24" filter="url(#glow)" />
      <circle cx="290" cy="300" r="200" fill="#4d3dd9" opacity="0.32" filter="url(#glow)" />
      <!-- Subtle grid -->
      ${Array.from({ length: 12 }, (_, i) => `<line x1="${i * 106}" y1="0" x2="${i * 106}" y2="${H}" stroke="#ffffff" stroke-opacity="0.035" />`).join('')}
      <!-- Main acoustic orb card -->
      <rect x="130" y="210" width="910" height="960" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#cardShadow)" />
      <!-- Soundwave bars -->
      ${[120, 210, 320, 250, 440, 520, 380, 610, 470, 340, 490, 280, 210, 140].map((bh, idx) => {
        const x = 235 + idx * 52;
        const y = 690 - bh / 2;
        return `<rect x="${x}" y="${y}" width="26" height="${bh}" rx="13" fill="url(#violetGrad)" opacity="${0.55 + (bh / 610) * 0.45}" />`;
      }).join('')}
      <!-- Voice orb ring -->
      <circle cx="585" cy="690" r="215" fill="none" stroke="#9188ec" stroke-opacity="0.35" stroke-width="2" />
      <circle cx="585" cy="690" r="280" fill="none" stroke="#7163f1" stroke-opacity="0.2" stroke-width="2" stroke-dasharray="10 14" />
      <!-- Top pill -->
      <rect x="180" y="268" width="230" height="54" rx="27" fill="#18181b" stroke="#ffffff" stroke-opacity="0.18" />
      <circle cx="218" cy="295" r="9" fill="#72e3a1" />
      <text x="242" y="303" fill="#ffffff" font-family="sans-serif" font-size="24" font-weight="600" letter-spacing="0.06em">MULTILINGUAL</text>
      <!-- Bottom floating caption card -->
      <rect x="180" y="1010" width="810" height="104" rx="30" fill="#0d0b1a" stroke="#9188ec" stroke-opacity="0.35" />
      <rect x="218" y="1044" width="260" height="16" rx="8" fill="#e0e3ff" opacity="0.85" />
      <rect x="218" y="1074" width="460" height="14" rx="7" fill="#9188ec" opacity="0.45" />
      <circle cx="920" cy="1062" r="24" fill="#7163f1" />
      <text x="130" y="1360" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">Nischay</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Gemini · Sarvam · Voice AI Coach</text>
    `),
  },
  'fillwise.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgLight)" />
      <circle cx="880" cy="360" r="320" fill="#8481f8" opacity="0.35" filter="url(#glow)" />
      <circle cx="240" cy="1180" r="280" fill="#9188ec" opacity="0.28" filter="url(#glow)" />
      <!-- Back stacked doc -->
      <rect x="210" y="210" width="760" height="820" rx="44" fill="#ffffff" opacity="0.55" transform="rotate(-6 585 620)" stroke="#d1d3dd" stroke-width="2" />
      <!-- Middle stacked doc -->
      <rect x="195" y="220" width="780" height="820" rx="44" fill="#e0e3ff" opacity="0.82" transform="rotate(4 585 620)" stroke="#9188ec" stroke-opacity="0.45" stroke-width="2" />
      <!-- Front crisp card -->
      <rect x="160" y="260" width="850" height="840" rx="48" fill="url(#glassLight)" stroke="#ffffff" stroke-width="3" filter="url(#cardShadow)" />
      <!-- Document lines -->
      <rect x="230" y="340" width="180" height="44" rx="22" fill="#241b4b" />
      <text x="262" y="370" fill="#ffffff" font-family="sans-serif" font-size="22" font-weight="600">LOCAL RAG</text>
      <rect x="230" y="438" width="660" height="22" rx="11" fill="#241b4b" opacity="0.14" />
      <rect x="230" y="484" width="540" height="22" rx="11" fill="#241b4b" opacity="0.10" />
      <rect x="230" y="530" width="600" height="22" rx="11" fill="#241b4b" opacity="0.10" />
      <!-- Highlighted grounded answer block -->
      <rect x="220" y="612" width="730" height="210" rx="30" fill="#e0e3ff" stroke="#7163f1" stroke-width="3" />
      <rect x="264" y="660" width="380" height="20" rx="10" fill="#4d3dd9" opacity="0.78" />
      <rect x="264" y="704" width="610" height="18" rx="9" fill="#7163f1" opacity="0.45" />
      <rect x="264" y="746" width="510" height="18" rx="9" fill="#7163f1" opacity="0.35" />
      <!-- Floating semantic cache badge -->
      <rect x="220" y="886" width="340" height="78" rx="39" fill="#7163f1" />
      <circle cx="272" cy="925" r="14" fill="#72e3a1" />
      <text x="304" y="934" fill="#ffffff" font-family="sans-serif" font-size="26" font-weight="600">IndexedDB Cache</text>
      <!-- Search lens accent -->
      <circle cx="885" cy="925" r="68" fill="#241b4b" opacity="0.08" />
      <circle cx="885" cy="925" r="36" fill="none" stroke="#7163f1" stroke-width="10" />
      <line x1="911" y1="951" x2="942" y2="982" stroke="#7163f1" stroke-width="10" stroke-linecap="round" />
      <text x="130" y="1360" fill="#0d0b1a" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">Fillwise</text>
      <text x="130" y="1420" fill="#5e5b70" font-family="sans-serif" font-size="30" font-weight="500">TypeScript · IndexedDB · Semantic Caching</text>
    `),
  },
  'aiden.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="560" r="360" fill="#7163f1" opacity="0.45" filter="url(#glow)" />
      <circle cx="220" cy="980" r="240" fill="#72e3a1" opacity="0.16" filter="url(#glow)" />
      <!-- Graph connector curves -->
      <path d="M585 430 C 585 560, 310 520, 310 680" fill="none" stroke="#9188ec" stroke-width="6" stroke-opacity="0.7" />
      <path d="M585 430 C 585 560, 860 520, 860 680" fill="none" stroke="#9188ec" stroke-width="6" stroke-opacity="0.7" />
      <path d="M310 760 C 310 900, 585 860, 585 980" fill="none" stroke="url(#mintGrad)" stroke-width="6" stroke-opacity="0.85" />
      <path d="M860 760 C 860 900, 585 860, 585 980" fill="none" stroke="#7163f1" stroke-width="6" stroke-opacity="0.75" />
      <!-- Central orchestrator node -->
      <rect x="375" y="250" width="420" height="180" rx="44" fill="url(#violetGrad)" stroke="#ffffff" stroke-opacity="0.3" stroke-width="2" filter="url(#cardShadow)" />
      <circle cx="435" cy="310" r="10" fill="#72e3a1" />
      <text x="462" y="319" fill="#e0e3ff" font-family="sans-serif" font-size="24" font-weight="600">ORCHESTRATOR</text>
      <text x="430" y="378" fill="#ffffff" font-family="sans-serif" font-size="38" font-weight="700">ADK + MCP</text>
      <!-- Left agent node -->
      <rect x="145" y="620" width="330" height="150" rx="34" fill="url(#glass)" stroke="#9188ec" stroke-opacity="0.4" stroke-width="2" />
      <circle cx="195" cy="675" r="9" fill="#72e3a1" />
      <text x="218" y="684" fill="#ffffff" font-family="sans-serif" font-size="28" font-weight="600">Calendar</text>
      <rect x="186" y="712" width="210" height="14" rx="7" fill="#e0e3ff" opacity="0.35" />
      <!-- Right agent node -->
      <rect x="695" y="620" width="330" height="150" rx="34" fill="url(#glass)" stroke="#9188ec" stroke-opacity="0.4" stroke-width="2" />
      <circle cx="745" cy="675" r="9" fill="#9188ec" />
      <text x="768" y="684" fill="#ffffff" font-family="sans-serif" font-size="28" font-weight="600">Tasks &amp; Files</text>
      <rect x="736" y="712" width="220" height="14" rx="7" fill="#e0e3ff" opacity="0.35" />
      <!-- Telemetry trace bar -->
      <rect x="190" y="960" width="790" height="170" rx="38" fill="#120f24" stroke="#ffffff" stroke-opacity="0.14" stroke-width="2" />
      <rect x="240" y="1010" width="210" height="20" rx="10" fill="#72e3a1" />
      <rect x="468" y="1010" width="310" height="20" rx="10" fill="#7163f1" />
      <rect x="240" y="1058" width="540" height="18" rx="9" fill="#9188ec" opacity="0.55" />
      <rect x="798" y="1058" width="130" height="18" rx="9" fill="#e0e3ff" opacity="0.3" />
      <text x="130" y="1360" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">AIDEN</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Vertex AI · Cloud Run · OpenTelemetry</text>
    `),
  },
  'data-quality-monitor.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="#241b4b" />
      <rect width="${W}" height="${H}" fill="url(#violetGrad)" opacity="0.32" />
      <circle cx="880" cy="400" r="340" fill="#9188ec" opacity="0.36" filter="url(#glow)" />
      <circle cx="240" cy="1060" r="300" fill="#000000" opacity="0.5" filter="url(#glow)" />
      <!-- Bento cards -->
      <rect x="130" y="210" width="440" height="310" rx="40" fill="#0d0a1a" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#cardShadow)" />
      <text x="178" y="305" fill="#72e3a1" font-family="sans-serif" font-size="68" font-weight="700">99.4%</text>
      <text x="178" y="362" fill="#bbbac0" font-family="sans-serif" font-size="26">Pipeline checks passing</text>
      <circle cx="500" cy="285" r="14" fill="#72e3a1" />
      <rect x="605" y="210" width="435" height="310" rx="40" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.2" stroke-width="2" />
      <text x="655" y="305" fill="#ffffff" font-family="sans-serif" font-size="62" font-weight="700">Multi</text>
      <text x="655" y="362" fill="#e0e3ff" font-family="sans-serif" font-size="26">LangGraph QA agents</text>
      <!-- Pulse chart card -->
      <rect x="130" y="560" width="910" height="560" rx="48" fill="#0a0814" stroke="#9188ec" stroke-opacity="0.35" stroke-width="2" filter="url(#cardShadow)" />
      ${[700, 800, 900, 1000].map((y) => `<line x1="190" y1="${y}" x2="980" y2="${y}" stroke="#ffffff" stroke-opacity="0.06" />`).join('')}
      <path d="M190 960 L300 910 L420 940 L540 780 L650 820 L780 680 L910 715 L980 640" fill="none" stroke="url(#mintGrad)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" />
      <path d="M190 960 L300 910 L420 940 L540 780 L650 820 L780 680 L910 715 L980 640 L980 1050 L190 1050 Z" fill="#7163f1" opacity="0.22" />
      <circle cx="540" cy="780" r="14" fill="#72e3a1" />
      <circle cx="780" cy="680" r="14" fill="#9188ec" />
      <circle cx="980" cy="640" r="14" fill="#72e3a1" />
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="68" font-weight="700" letter-spacing="-0.03em">Data Quality</text>
      <text x="130" y="1420" fill="#e0e3ff" font-family="sans-serif" font-size="30" font-weight="400">LangGraph · Claude · Automated Pipelines</text>
    `),
  },
  'cbir.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="680" r="380" fill="#4d3dd9" opacity="0.45" filter="url(#glow)" />
      <!-- Tile mosaic -->
      ${[0, 1, 2].map((r) => [0, 1, 2].map((c) => {
        const x = 155 + c * 300;
        const y = 240 + r * 300;
        const isCenter = r === 1 && c === 1;
        const fills = ['#241b4b', '#3c30a3', '#18181b', '#4d3dd9', '#7163f1', '#2a2258', '#1f1b38', '#8481f8', '#241b4b'];
        return `<rect x="${x}" y="${y}" width="260" height="260" rx="34" fill="${fills[r * 3 + c]}" stroke="${isCenter ? '#72e3a1' : '#ffffff'}" stroke-opacity="${isCenter ? '0.95' : '0.16'}" stroke-width="${isCenter ? '6' : '2'}" />
        <circle cx="${x + 130}" cy="${y + 130}" r="${isCenter ? 68 : 42}" fill="${isCenter ? '#e0e3ff' : '#9188ec'}" opacity="${isCenter ? '0.88' : '0.28'}" />`;
      }).join('')).join('')}
      <!-- Reticle corners around center -->
      <path d="M430 570 L430 515 L485 515 M740 570 L740 515 L685 515 M430 790 L430 845 L485 845 M740 790 L740 845 L685 845" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" />
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="68" font-weight="700" letter-spacing="-0.03em">Vision / CBIR</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Image Retrieval · Super-Resolution · QA</text>
    `),
  },
  'tarmic-pharma.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="640" r="360" fill="#7163f1" opacity="0.34" filter="url(#glow)" />
      <!-- Sculptural capsule/ring geometry -->
      <circle cx="585" cy="640" r="245" fill="none" stroke="url(#violetGrad)" stroke-width="58" opacity="0.88" />
      <circle cx="585" cy="640" r="245" fill="none" stroke="#ffffff" stroke-opacity="0.22" stroke-width="2" />
      <rect x="440" y="545" width="290" height="190" rx="95" fill="url(#glass)" stroke="#e0e3ff" stroke-opacity="0.45" stroke-width="3" />
      <circle cx="585" cy="640" r="32" fill="#72e3a1" opacity="0.9" />
      <rect x="130" y="190" width="300" height="58" rx="29" fill="#18181b" stroke="#72e3a1" stroke-opacity="0.55" />
      <circle cx="164" cy="219" r="9" fill="#72e3a1" />
      <text x="188" y="228" fill="#e0e3ff" font-family="sans-serif" font-size="23" font-weight="600" letter-spacing="0.06em">LIVE WEBSITE</text>
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="68" font-weight="700" letter-spacing="-0.03em">Tarmic Pharma</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">tarmic.in · Online Medicine Catalog</text>
    `),
  },
  'medlog.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="#0c0a18" />
      <circle cx="620" cy="620" r="360" fill="#4d3dd9" opacity="0.38" filter="url(#glow)" />
      <circle cx="300" cy="960" r="250" fill="#72e3a1" opacity="0.16" filter="url(#glow)" />
      <!-- Layered timeline cards -->
      <rect x="160" y="340" width="850" height="190" rx="38" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" />
      <circle cx="235" cy="435" r="22" fill="#72e3a1" opacity="0.85" />
      <rect x="290" y="408" width="380" height="20" rx="10" fill="#e0e3ff" opacity="0.82" />
      <rect x="290" y="448" width="560" height="16" rx="8" fill="#9188ec" opacity="0.38" />
      <rect x="160" y="575" width="850" height="190" rx="38" fill="url(#glass)" stroke="#9188ec" stroke-opacity="0.4" stroke-width="2" />
      <path d="M210 670 L320 670 L360 620 L405 720 L450 670 L530 670" fill="none" stroke="#72e3a1" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" />
      <rect x="570" y="646" width="340" height="20" rx="10" fill="#ffffff" opacity="0.72" />
      <rect x="570" y="684" width="240" height="16" rx="8" fill="#9188ec" opacity="0.4" />
      <rect x="160" y="810" width="850" height="190" rx="38" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.12" stroke-width="2" />
      <circle cx="235" cy="905" r="22" fill="#7163f1" opacity="0.9" />
      <rect x="290" y="878" width="440" height="20" rx="10" fill="#e0e3ff" opacity="0.55" />
      <rect x="290" y="918" width="320" height="16" rx="8" fill="#9188ec" opacity="0.3" />
      <rect x="130" y="190" width="320" height="58" rx="29" fill="#18181b" stroke="#72e3a1" stroke-opacity="0.55" />
      <circle cx="164" cy="219" r="9" fill="#72e3a1" />
      <text x="188" y="228" fill="#e0e3ff" font-family="sans-serif" font-size="23" font-weight="600" letter-spacing="0.06em">PRODUCTION PWA</text>
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">MedLog</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Next.js 15 · Cloudflare D1 · Sarvam AI</text>
    `),
  },
  'automations.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="320" cy="480" r="320" fill="#7163f1" opacity="0.42" filter="url(#glow)" />
      <circle cx="900" cy="960" r="280" fill="#72e3a1" opacity="0.18" filter="url(#glow)" />
      <rect x="130" y="220" width="910" height="880" rx="48" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#cardShadow)" />
      <rect x="180" y="280" width="270" height="54" rx="27" fill="#18181b" stroke="#72e3a1" stroke-opacity="0.45" />
      <circle cx="216" cy="307" r="9" fill="#72e3a1" />
      <text x="240" y="315" fill="#e0e3ff" font-family="sans-serif" font-size="22" font-weight="600" letter-spacing="0.06em">24/7 SYSTEMD</text>
      ${['AI Events Radar', 'AI News Digest', 'Job Search', 'LinkedIn Planner', 'Topic Research'].map((label, i) => {
        const y = 390 + i * 124;
        return `<rect x="185" y="${y}" width="800" height="92" rx="24" fill="#120f24" stroke="#9188ec" stroke-opacity="${i === 0 ? '0.65' : '0.28'}" stroke-width="2" />
        <circle cx="240" cy="${y + 46}" r="14" fill="${i % 2 === 0 ? '#72e3a1' : '#7163f1'}" />
        <text x="278" y="${y + 56}" fill="#ffffff" font-family="sans-serif" font-size="30" font-weight="600">${label}</text>
        <rect x="780" y="${y + 34}" width="150" height="24" rx="12" fill="#7163f1" opacity="${0.35 + (i % 3) * 0.2}" />`;
      }).join('')}
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="72" font-weight="700" letter-spacing="-0.03em">Automations</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">GCP e2-micro · FIFO Agents · Telegram</text>
    `),
  },
  'mintflow.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="#0a0e14" />
      <circle cx="860" cy="420" r="340" fill="#72e3a1" opacity="0.28" filter="url(#glow)" />
      <circle cx="280" cy="1000" r="300" fill="#7163f1" opacity="0.32" filter="url(#glow)" />
      <rect x="130" y="210" width="910" height="320" rx="44" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#cardShadow)" />
      <text x="188" y="330" fill="#72e3a1" font-family="sans-serif" font-size="78" font-weight="700">&lt;50 MB</text>
      <text x="188" y="400" fill="#bbbac0" font-family="sans-serif" font-size="28">Zero-pandas market loop · 17 commands</text>
      <rect x="130" y="575" width="910" height="545" rx="44" fill="#0d0b1a" stroke="#72e3a1" stroke-opacity="0.3" stroke-width="2" filter="url(#cardShadow)" />
      ${[700, 820, 940, 1040].map((y) => `<line x1="190" y1="${y}" x2="980" y2="${y}" stroke="#ffffff" stroke-opacity="0.06" />`).join('')}
      <path d="M190 980 L310 910 L420 940 L540 760 L660 800 L780 680 L900 720 L980 630" fill="none" stroke="url(#mintGrad)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" />
      <circle cx="540" cy="760" r="14" fill="#72e3a1" />
      <circle cx="980" cy="630" r="14" fill="#72e3a1" />
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">MintFlow</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Python 3.11 · SmartAPI · Upstox · Kite</text>
    `),
  },
  'inferlab.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="640" r="380" fill="#4d3dd9" opacity="0.42" filter="url(#glow)" />
      <rect x="130" y="230" width="910" height="860" rx="48" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#cardShadow)" />
      ${[
        { label: 'FP32', w: 720, text: '~28 GB', color: '#4d3dd9' },
        { label: 'FP16', w: 500, text: '~14 GB', color: '#7163f1' },
        { label: 'INT8', w: 320, text: '~7.5 GB', color: '#9188ec' },
        { label: 'INT4', w: 200, text: '~4.2 GB', color: '#72e3a1' },
      ].map((row, i) => {
        const y = 340 + i * 170;
        return `<text x="190" y="${y}" fill="#e0e3ff" font-family="sans-serif" font-size="28" font-weight="700">${row.label}</text>
        <text x="860" y="${y}" fill="#bbbac0" font-family="sans-serif" font-size="26" font-weight="500">${row.text}</text>
        <rect x="190" y="${y + 24}" width="790" height="44" rx="22" fill="#18181b" />
        <rect x="190" y="${y + 24}" width="${row.w}" height="44" rx="22" fill="${row.color}" />`;
      }).join('')}
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">InferLab</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Ollama · llama.cpp · MLX · Quantization</text>
    `),
  },
  'sitevoice.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgDark)" />
      <circle cx="585" cy="650" r="360" fill="#7163f1" opacity="0.44" filter="url(#glow)" />
      <circle cx="880" cy="300" r="220" fill="#72e3a1" opacity="0.2" filter="url(#glow)" />
      <rect x="130" y="190" width="320" height="58" rx="29" fill="#18181b" stroke="#9188ec" stroke-opacity="0.5" />
      <text x="168" y="228" fill="#e0e3ff" font-family="sans-serif" font-size="22" font-weight="600" letter-spacing="0.06em">CONCEPT · GEMINI</text>
      <circle cx="585" cy="670" r="150" fill="url(#violetGrad)" filter="url(#cardShadow)" />
      <circle cx="585" cy="670" r="230" fill="none" stroke="#9188ec" stroke-opacity="0.4" stroke-width="3" />
      <circle cx="585" cy="670" r="310" fill="none" stroke="#72e3a1" stroke-opacity="0.25" stroke-width="2" stroke-dasharray="12 16" />
      <text x="585" y="688" text-anchor="middle" fill="#ffffff" font-family="sans-serif" font-size="44" font-weight="700">≤1s</text>
      <text x="130" y="1352" fill="#ffffff" font-family="sans-serif" font-size="74" font-weight="700" letter-spacing="-0.03em">SiteVoice</text>
      <text x="130" y="1420" fill="#bbbac0" font-family="sans-serif" font-size="30" font-weight="400">Gemini Live API · ADK · Frontline Ops</text>
    `),
  },
  'hero-featured-wide.png': {
    w: 1344, // 2x of 672
    h: 862,  // 2x of 431
    svg: baseSvg(`
      <rect width="1344" height="862" fill="url(#bgDark)" />
      <circle cx="380" cy="240" r="360" fill="#7163f1" opacity="0.46" filter="url(#glow)" />
      <circle cx="1020" cy="640" r="340" fill="#9188ec" opacity="0.30" filter="url(#glow)" />
      <rect x="110" y="130" width="520" height="600" rx="44" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.18" stroke-width="2" transform="rotate(-4 370 430)" filter="url(#cardShadow)" />
      <rect x="410" y="160" width="540" height="540" rx="44" fill="url(#violetGrad)" opacity="0.9" stroke="#ffffff" stroke-opacity="0.28" stroke-width="2" filter="url(#cardShadow)" />
      <circle cx="510" cy="255" r="14" fill="#72e3a1" />
      <text x="544" y="264" fill="#e0e3ff" font-family="sans-serif" font-size="24" font-weight="600">APPLIED AI SYSTEMS</text>
      <text x="480" y="388" fill="#ffffff" font-family="sans-serif" font-size="70" font-weight="700" letter-spacing="-0.03em">Build.</text>
      <text x="480" y="468" fill="#e0e3ff" font-family="sans-serif" font-size="70" font-weight="700" letter-spacing="-0.03em">Evaluate.</text>
      <text x="480" y="548" fill="#72e3a1" font-family="sans-serif" font-size="70" font-weight="700" letter-spacing="-0.03em">Observe.</text>
      <rect x="780" y="240" width="450" height="440" rx="40" fill="url(#glass)" stroke="#9188ec" stroke-opacity="0.35" stroke-width="2" transform="rotate(5 1005 460)" />
    `, 1344, 862),
  },
};

for (const [filename, { svg, w, h }] of Object.entries(assets)) {
  const dest = resolve(outDir, filename);
  await sharp(Buffer.from(svg))
    .resize(w, h)
    .png({ compressionLevel: 9 })
    .toFile(dest);
  console.log(`generated ${filename} (${w}x${h})`);
}
