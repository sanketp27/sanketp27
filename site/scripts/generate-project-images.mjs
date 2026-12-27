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
      <feGaussianBlur stdDeviation="60" />
    </filter>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="16" />
    </filter>
    <filter id="cardShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="28" stdDeviation="34" flood-color="#000000" flood-opacity="0.45" />
    </filter>
    <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.12" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.03" />
    </linearGradient>
    <linearGradient id="bgNischay" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#220c04" />
      <stop offset="55%" stop-color="#140702" />
      <stop offset="100%" stop-color="#090301" />
    </linearGradient>
    <linearGradient id="bgFillwise" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#18181B" />
      <stop offset="55%" stop-color="#27272A" />
      <stop offset="100%" stop-color="#4C0519" />
    </linearGradient>
    <linearGradient id="bgMedlog" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2a0814" />
      <stop offset="55%" stop-color="#18050d" />
      <stop offset="100%" stop-color="#0d0207" />
    </linearGradient>
    <linearGradient id="medlogIconGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FB7185" />
      <stop offset="48%" stop-color="#F43F5E" />
      <stop offset="100%" stop-color="#DB2777" />
    </linearGradient>
    <linearGradient id="bgSolaris" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#140A1C" />
      <stop offset="55%" stop-color="#1E0F24" />
      <stop offset="100%" stop-color="#291220" />
    </linearGradient>
    <linearGradient id="goldRose" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FBBF24" />
      <stop offset="55%" stop-color="#F97316" />
      <stop offset="100%" stop-color="#F43F5E" />
    </linearGradient>
    <linearGradient id="bgMint" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D1117" />
      <stop offset="100%" stop-color="#070B11" />
    </linearGradient>
    <linearGradient id="mintMain" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#059669" />
      <stop offset="55%" stop-color="#10B981" />
      <stop offset="100%" stop-color="#6EE7B7" />
    </linearGradient>
    <linearGradient id="mintBar" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#064E3B" />
      <stop offset="100%" stop-color="#10B981" />
    </linearGradient>
    <linearGradient id="bgInfer" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#09090b" />
      <stop offset="100%" stop-color="#111115" />
    </linearGradient>
    <linearGradient id="bgSlate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0c1016" />
      <stop offset="55%" stop-color="#131922" />
      <stop offset="100%" stop-color="#0e141c" />
    </linearGradient>
    <linearGradient id="bgGemini" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1024" />
      <stop offset="55%" stop-color="#111834" />
      <stop offset="100%" stop-color="#070a18" />
    </linearGradient>
    <linearGradient id="geminiGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4285F4" />
      <stop offset="50%" stop-color="#8B5CF6" />
      <stop offset="100%" stop-color="#22D3EE" />
    </linearGradient>
    <linearGradient id="bgTarmic" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#05231e" />
      <stop offset="55%" stop-color="#092d27" />
      <stop offset="100%" stop-color="#041512" />
    </linearGradient>
    <linearGradient id="tarmicGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#34D399" />
      <stop offset="100%" stop-color="#0D9488" />
    </linearGradient>
    <linearGradient id="violetGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#9188ec" />
      <stop offset="50%" stop-color="#7163f1" />
      <stop offset="100%" stop-color="#3c30a3" />
    </linearGradient>
    <linearGradient id="bgDarkHero" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#16122c" />
      <stop offset="52%" stop-color="#0b0916" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
  </defs>
  ${inner}
</svg>`;
}

function pill(x, y, width, label, strokeColor, dotColor, textColor = '#ffffff') {
  return `
    <rect x="${x}" y="${y}" width="${width}" height="58" rx="29" fill="#0c0c10" fill-opacity="0.72" stroke="${strokeColor}" stroke-opacity="0.65" stroke-width="2" />
    <circle cx="${x + 34}" cy="${y + 29}" r="9" fill="${dotColor}" />
    <text x="${x + 58}" y="${y + 38}" fill="${textColor}" font-family="system-ui, -apple-system, sans-serif" font-size="22" font-weight="700" letter-spacing="0.06em">${label}</text>
  `;
}

const assets = {
  // 1. Nischay — Exact icon.svg ({ } + mic) & burnt orange #d9480f theme
  'nischay.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgNischay)" />
      <circle cx="585" cy="600" r="380" fill="#d9480f" opacity="0.46" filter="url(#glow)" />
      <circle cx="880" cy="1120" r="260" fill="#f76707" opacity="0.22" filter="url(#glow)" />
      ${Array.from({ length: 12 }, (_, i) => `<line x1="${i * 106}" y1="0" x2="${i * 106}" y2="${H}" stroke="#ff922b" stroke-opacity="0.04" />`).join('')}
      ${pill(120, 120, 320, 'VOICE · EDTECH', '#f76707', '#ff922b')}
      <!-- Exact Nischay App Icon centered -->
      <g transform="translate(305, 360) scale(4.375)" filter="url(#cardShadow)">
        <rect width="128" height="128" rx="28" fill="#d9480f" />
        <rect x="1" y="1" width="126" height="126" rx="27" fill="none" stroke="#ffc078" stroke-opacity="0.35" stroke-width="2" />
        <path d="M40 30Q26 30 26 44v12q0 8-8 8 8 0 8 8v12q0 14 14 14M88 30q14 0 14 14v12q0 8 8 8-8 0-8 8v12q0 14-14 14" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" />
        <rect x="53" y="32" width="22" height="36" rx="11" fill="#ffffff" />
        <path d="M44 58a20 20 0 0 0 40 0M64 78v14M51 92h26" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" />
      </g>
      <!-- Subtle accent bar chips -->
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="280" height="58" rx="29" fill="#2b1106" stroke="#f76707" stroke-opacity="0.45" stroke-width="2" />
        <text x="140" y="38" text-anchor="middle" fill="#ffd8a8" font-family="system-ui, sans-serif" font-size="24" font-weight="600">7 Indian mixes</text>
        <rect x="304" y="0" width="260" height="58" rx="29" fill="#2b1106" stroke="#f76707" stroke-opacity="0.45" stroke-width="2" />
        <text x="434" y="38" text-anchor="middle" fill="#ffd8a8" font-family="system-ui, sans-serif" font-size="24" font-weight="600">Socratic Coach</text>
        <rect x="588" y="0" width="240" height="58" rx="29" fill="#2b1106" stroke="#f76707" stroke-opacity="0.45" stroke-width="2" />
        <text x="708" y="38" text-anchor="middle" fill="#ffd8a8" font-family="system-ui, sans-serif" font-size="24" font-weight="600">Chrome MV3</text>
      </g>
      <text x="120" y="1335" fill="#ffffff" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">Nischay</text>
      <text x="120" y="1405" fill="#ffc078" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">Gemini · Sarvam AI · Next.js 15</text>
    `),
  },

  // 2. Fillwise — Graphite & Rose theme (#18181B -> #4C0519, accent #BE123C / #FDA4AF) + actual F-bar icon
  'fillwise.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgFillwise)" />
      <circle cx="880" cy="440" r="380" fill="#BE123C" opacity="0.38" filter="url(#glow)" />
      <circle cx="240" cy="1080" r="280" fill="#9F1239" opacity="0.26" filter="url(#glow)" />
      ${pill(120, 120, 340, 'LOCAL-FIRST RAG', '#FDA4AF', '#BE123C', '#FFE4E6')}
      <!-- Actual Fillwise F-Bar Icon inside blush rounded frame -->
      <g transform="translate(305, 355)" filter="url(#cardShadow)">
        <rect width="560" height="560" rx="124" fill="#FFF1F2" />
        <rect x="96" y="70" width="368" height="420" rx="22" fill="#802B49" />
        <rect x="172" y="170" width="216" height="44" rx="4" fill="#FFFFFF" />
        <rect x="172" y="258" width="170" height="44" rx="4" fill="#FFFFFF" />
        <rect x="172" y="346" width="116" height="44" rx="4" fill="#FFFFFF" />
      </g>
      <!-- Subtle grounded-answer pill row -->
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="290" height="58" rx="29" fill="#2b0f1b" stroke="#FDA4AF" stroke-opacity="0.4" stroke-width="2" />
        <text x="145" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">IndexedDB Cache</text>
        <rect x="314" y="0" width="250" height="58" rx="29" fill="#2b0f1b" stroke="#FDA4AF" stroke-opacity="0.4" stroke-width="2" />
        <text x="439" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">Zero Backend</text>
        <rect x="588" y="0" width="230" height="58" rx="29" fill="#2b0f1b" stroke="#FDA4AF" stroke-opacity="0.4" stroke-width="2" />
        <text x="703" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">WXT · MV3</text>
      </g>
      <text x="120" y="1335" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">Fillwise</text>
      <text x="120" y="1405" fill="#FDA4AF" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">React 19 · Dexie v4 · BM25 + Vectors</text>
    `),
  },

  // 3. MedLog — Exact medlog-icon.svg (rose-pink #FB7185 -> #F43F5E -> #DB2777 + white heart + ECG pulse)
  'medlog.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgMedlog)" />
      <circle cx="585" cy="610" r="390" fill="#F43F5E" opacity="0.38" filter="url(#glow)" />
      <circle cx="880" cy="1100" r="260" fill="#DB2777" opacity="0.24" filter="url(#glow)" />
      ${pill(120, 120, 350, 'PRODUCTION PWA', '#FB7185', '#F43F5E', '#FFE4E6')}
      <!-- Exact MedLog Icon centered -->
      <g transform="translate(305, 360) scale(4.375)" filter="url(#cardShadow)">
        <rect x="4" y="4" width="120" height="120" rx="30" fill="url(#medlogIconGrad)" />
        <circle cx="64" cy="64" r="46" fill="none" stroke="#FFFFFF" stroke-width="1.8" opacity="0.22" />
        <circle cx="64" cy="64" r="54" fill="none" stroke="#FFE4E6" stroke-width="1.2" opacity="0.16" />
        <rect x="5" y="5" width="118" height="118" rx="29" fill="none" stroke="#FFFFFF" stroke-opacity="0.32" stroke-width="1.8" />
        <g transform="translate(64, 65)">
          <g transform="translate(-38, -37) scale(3.16)">
            <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z" fill="#FFFFFF" />
          </g>
          <path d="M32 62 L49 62 L54.5 49 L61 75 L67.5 44 L74 69 L79.5 62 L96 62" transform="translate(-64, -65)" fill="none" stroke="#E11D48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
          <circle cx="15.5" cy="-3" r="3.4" fill="#E11D48" />
        </g>
      </g>
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="280" height="58" rx="29" fill="#350a1b" stroke="#FB7185" stroke-opacity="0.45" stroke-width="2" />
        <text x="140" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">Cloudflare D1</text>
        <rect x="304" y="0" width="270" height="58" rx="29" fill="#350a1b" stroke="#FB7185" stroke-opacity="0.45" stroke-width="2" />
        <text x="439" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">mr-IN Voice AI</text>
        <rect x="598" y="0" width="220" height="58" rx="29" fill="#350a1b" stroke="#FB7185" stroke-opacity="0.45" stroke-width="2" />
        <text x="708" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">A4 OPD PDF</text>
      </g>
      <text x="120" y="1335" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">MedLog</text>
      <text x="120" y="1405" fill="#FDA4AF" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">Next.js 15 · OpenNext · Gemini · Sarvam</text>
    `),
  },

  // 4. Automations — Solaris Kinetic theme & gyroscope turbine icon from banner-6-solaris-kinetic.svg
  'automations.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgSolaris)" />
      <circle cx="585" cy="610" r="390" fill="#F97316" opacity="0.32" filter="url(#glow)" />
      <circle cx="880" cy="980" r="280" fill="#F43F5E" opacity="0.22" filter="url(#glow)" />
      <!-- Subtle horizon arcs -->
      <g fill="none" stroke="url(#goldRose)" stroke-width="3">
        <circle cx="1080" cy="1480" r="280" stroke-opacity="0.22" />
        <circle cx="1080" cy="1480" r="380" stroke-opacity="0.16" />
        <circle cx="1080" cy="1480" r="480" stroke-opacity="0.12" />
      </g>
      ${pill(120, 120, 320, '24/7 SYSTEMD', '#FBBF24', '#F97316', '#FEF3C7')}
      <!-- Kinetic Gyroscope & 3-Blade Rotor Icon -->
      <g transform="translate(585, 640) scale(2.45)" filter="url(#cardShadow)">
        <g transform="rotate(-28)">
          <ellipse cx="0" cy="0" rx="116" ry="44" fill="none" stroke="#FBBF24" stroke-opacity="0.82" stroke-width="3.2" />
          <circle cx="116" cy="0" r="7.5" fill="#FBBF24" />
        </g>
        <g transform="rotate(28)">
          <ellipse cx="0" cy="0" rx="116" ry="44" fill="none" stroke="#F43F5E" stroke-opacity="0.82" stroke-width="3.2" />
          <circle cx="-86" cy="29" r="7.5" fill="#F43F5E" />
        </g>
        <g transform="rotate(90)">
          <ellipse cx="0" cy="0" rx="116" ry="44" fill="none" stroke="#F97316" stroke-opacity="0.65" stroke-width="2.4" stroke-dasharray="7 7" />
          <circle cx="0" cy="-44" r="6.5" fill="#F97316" />
        </g>
        <circle cx="0" cy="0" r="44" fill="#1A0D20" stroke="url(#goldRose)" stroke-width="4" />
        <g fill="url(#goldRose)">
          <path d="M 0 -6 C 12 -22, 28 -18, 22 -4 C 16 4, 8 2, 0 -6 Z" />
          <path d="M 5 4 C 24 6, 26 22, 12 24 C 2 24, 0 14, 5 4 Z" />
          <path d="M -6 3 C -18 18, -30 10, -24 -4 C -18 -14, -10 -8, -6 3 Z" />
        </g>
        <circle cx="0" cy="0" r="8" fill="#FFFBEB" />
      </g>
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="240" height="58" rx="29" fill="#2A1224" stroke="#FBBF24" stroke-opacity="0.55" stroke-width="2" />
        <text x="120" y="38" text-anchor="middle" fill="#FEF3C7" font-family="system-ui, sans-serif" font-size="24" font-weight="600">5 Workflows</text>
        <rect x="264" y="0" width="260" height="58" rx="29" fill="#2A1224" stroke="#F97316" stroke-opacity="0.55" stroke-width="2" />
        <text x="394" y="38" text-anchor="middle" fill="#FFEDD5" font-family="system-ui, sans-serif" font-size="24" font-weight="600">FIFO Agents</text>
        <rect x="548" y="0" width="270" height="58" rx="29" fill="#2A1224" stroke="#F43F5E" stroke-opacity="0.55" stroke-width="2" />
        <text x="683" y="38" text-anchor="middle" fill="#FFE4E6" font-family="system-ui, sans-serif" font-size="24" font-weight="600">Telegram Hub</text>
      </g>
      <text x="120" y="1335" fill="#FFFBEB" font-family="system-ui, -apple-system, sans-serif" font-size="78" font-weight="800" letter-spacing="-0.03em">Automations</text>
      <text x="120" y="1405" fill="#FDBA74" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">GCP e2-micro · agy CLI · SQLite · Atlas</text>
    `),
  },

  // 5. MintFlow — Exact mintflow/assets/icon.svg (rising emerald pill bars + flow ribbon + gold apex spark)
  'mintflow.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgMint)" />
      <circle cx="720" cy="480" r="360" fill="#10B981" opacity="0.26" filter="url(#glow)" />
      <circle cx="800" cy="420" r="180" fill="#FBBF24" opacity="0.24" filter="url(#glow)" />
      ${pill(120, 120, 350, 'MARKET INTEL BOT', '#10B981', '#FBBF24', '#ECFDF5')}
      <!-- Exact MintFlow Icon centered -->
      <g transform="translate(305, 355) scale(0.547)" filter="url(#cardShadow)">
        <rect width="1024" height="1024" rx="224" fill="#0D1117" />
        <rect x="4" y="4" width="1016" height="1016" rx="220" fill="none" stroke="#1F2937" stroke-width="8" />
        <rect x="240" y="540" width="110" height="240" rx="55" fill="url(#mintBar)" opacity="0.72" />
        <rect x="457" y="420" width="110" height="360" rx="55" fill="url(#mintBar)" opacity="0.88" />
        <rect x="674" y="270" width="110" height="510" rx="55" fill="url(#mintMain)" />
        <path d="M 275 560 C 340 430, 410 430, 480 515 C 540 585, 610 470, 728 310" fill="none" stroke="#ECFDF5" stroke-width="34" stroke-linecap="round" opacity="0.95" />
        <circle cx="729" cy="220" r="105" fill="#FBBF24" opacity="0.32" />
        <circle cx="729" cy="220" r="36" fill="#FBBF24" />
      </g>
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="240" height="58" rx="29" fill="#0b1f18" stroke="#10B981" stroke-opacity="0.45" stroke-width="2" />
        <text x="120" y="38" text-anchor="middle" fill="#A7F3D0" font-family="system-ui, sans-serif" font-size="24" font-weight="600">&lt;50 MB RAM</text>
        <rect x="264" y="0" width="270" height="58" rx="29" fill="#0b1f18" stroke="#10B981" stroke-opacity="0.45" stroke-width="2" />
        <text x="399" y="38" text-anchor="middle" fill="#A7F3D0" font-family="system-ui, sans-serif" font-size="24" font-weight="600">17 Commands</text>
        <rect x="558" y="0" width="260" height="58" rx="29" fill="#0b1f18" stroke="#FBBF24" stroke-opacity="0.45" stroke-width="2" />
        <text x="688" y="38" text-anchor="middle" fill="#FEF3C7" font-family="system-ui, sans-serif" font-size="24" font-weight="600">NSE · SEBI</text>
      </g>
      <text x="120" y="1335" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">MintFlow</text>
      <text x="120" y="1405" fill="#6EE7B7" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">Python 3.11 · SmartAPI · Upstox · Kite</text>
    `),
  },

  // 6. InferLab — Carbon Zinc #09090b + Electric Lime #a3e635 + Amber #fbbf24
  'inferlab.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgInfer)" />
      <circle cx="585" cy="580" r="360" fill="#a3e635" opacity="0.18" filter="url(#glow)" />
      ${Array.from({ length: 12 }, (_, i) => `<line x1="${i * 106}" y1="0" x2="${i * 106}" y2="${H}" stroke="#27272a" stroke-opacity="0.45" />`).join('')}
      ${pill(120, 120, 320, 'QUANTIZATION LAB', '#a3e635', '#a3e635', '#ecfccb')}
      <!-- Crisp Quantization Icon Badge -->
      <g transform="translate(120, 310)" filter="url(#cardShadow)">
        <rect width="930" height="680" rx="44" fill="#141418" stroke="#27272a" stroke-width="3" />
        <rect width="930" height="92" rx="44" fill="#18181b" />
        <rect y="50" width="930" height="42" fill="#18181b" />
        <text x="48" y="58" fill="#a3e635" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="700" letter-spacing="1.5">INFERLAB // 7B VRAM SPECTRUM</text>
        ${[
          { label: 'FP32', w: 720, text: '~28 GB', color: '#3f3f46' },
          { label: 'FP16 / BF16', w: 510, text: '~14 GB', color: '#fbbf24' },
          { label: 'INT8 / Q8_0', w: 320, text: '~7.5 GB', color: '#84cc16' },
          { label: 'INT4 / Q4_K_M', w: 195, text: '~4.2 GB', color: '#a3e635' },
        ].map((row, i) => {
          const y = 165 + i * 124;
          return `<text x="48" y="${y}" fill="#fafafa" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="26" font-weight="700">${row.label}</text>
          <text x="882" y="${y}" text-anchor="end" fill="#a1a1aa" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="24" font-weight="600">${row.text}</text>
          <rect x="48" y="${y + 22}" width="834" height="38" rx="19" fill="#09090b" stroke="#27272a" stroke-width="1.5" />
          <rect x="48" y="${y + 22}" width="${row.w}" height="38" rx="19" fill="${row.color}" />`;
        }).join('')}
      </g>
      <g transform="translate(120, 1060)">
        <rect x="0" y="0" width="240" height="58" rx="29" fill="#181b10" stroke="#a3e635" stroke-opacity="0.5" stroke-width="2" />
        <text x="120" y="38" text-anchor="middle" fill="#d9f99d" font-family="ui-monospace, monospace" font-size="22" font-weight="700">Local $0</text>
        <rect x="264" y="0" width="260" height="58" rx="29" fill="#181b10" stroke="#a3e635" stroke-opacity="0.5" stroke-width="2" />
        <text x="394" y="38" text-anchor="middle" fill="#d9f99d" font-family="ui-monospace, monospace" font-size="22" font-weight="700">GGUF / NF4</text>
        <rect x="548" y="0" width="270" height="58" rx="29" fill="#1f1b0d" stroke="#fbbf24" stroke-opacity="0.5" stroke-width="2" />
        <text x="683" y="38" text-anchor="middle" fill="#fef3c7" font-family="ui-monospace, monospace" font-size="22" font-weight="700">Free GPUs</text>
      </g>
      <text x="120" y="1335" fill="#fafafa" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">InferLab</text>
      <text x="120" y="1405" fill="#a3e635" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="28" font-weight="600">Ollama · llama.cpp · MLX · bitsandbytes</text>
    `),
  },

  // 7. AIDEN — Slate Obsidian + Warm Orange #fb923c + Sky #38bdf8 (from sanketp27/assets/project-aiden.svg)
  'aiden.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgSlate)" />
      <circle cx="300" cy="400" r="360" fill="#fb923c" opacity="0.22" filter="url(#glow)" />
      <circle cx="920" cy="960" r="320" fill="#38bdf8" opacity="0.18" filter="url(#glow)" />
      ${pill(120, 120, 350, 'AGENTS · LLM OPS', '#fb923c', '#fb923c', '#f8fafc')}
      <!-- Orchestration Flow Emblem -->
      <g transform="translate(160, 340)" filter="url(#cardShadow)">
        <rect x="245" y="0" width="360" height="150" rx="34" fill="#0c1016" stroke="#fb923c" stroke-width="4" />
        <text x="425" y="88" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="44" font-weight="700">Route</text>
        <line x1="425" y1="150" x2="425" y2="230" stroke="#fb923c" stroke-width="6" />
        <polygon points="425,244 409,218 441,218" fill="#fb923c" />
        <rect x="245" y="248" width="360" height="150" rx="34" fill="#0c1016" stroke="#38bdf8" stroke-width="4" />
        <text x="425" y="336" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="44" font-weight="700">Execute</text>
        <line x1="425" y1="398" x2="425" y2="478" stroke="#38bdf8" stroke-width="6" />
        <polygon points="425,492 409,466 441,466" fill="#38bdf8" />
        <rect x="245" y="496" width="360" height="150" rx="34" fill="#0c1016" stroke="#fb923c" stroke-width="4" />
        <text x="425" y="584" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="44" font-weight="700">Observe</text>
      </g>
      <text x="120" y="1335" fill="#f8fafc" font-family="system-ui, -apple-system, sans-serif" font-size="86" font-weight="800" letter-spacing="-0.03em">AIDEN</text>
      <text x="120" y="1405" fill="#fb923c" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="600">ADK · Vertex AI · MCP · OpenTelemetry</text>
    `),
  },

  // 8. Data Quality Monitor — Slate Obsidian + Sky #38bdf8 + Orange #fb923c (from sanketp27/assets/project-quality.svg)
  'data-quality-monitor.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgSlate)" />
      <circle cx="880" cy="400" r="360" fill="#38bdf8" opacity="0.22" filter="url(#glow)" />
      <circle cx="240" cy="1020" r="300" fill="#fb923c" opacity="0.14" filter="url(#glow)" />
      ${pill(120, 120, 360, 'DATA · WORKFLOWS', '#38bdf8', '#38bdf8', '#f8fafc')}
      <g transform="translate(120, 330)" filter="url(#cardShadow)">
        <rect width="930" height="630" rx="44" fill="#0c1016" stroke="#2c384a" stroke-width="3" />
        <path d="M90 480 L230 410 L360 445 L490 270 L620 315 L750 185 L840 155" fill="none" stroke="#38bdf8" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
        <circle cx="490" cy="270" r="18" fill="#fb923c" />
        <circle cx="750" cy="185" r="18" fill="#38bdf8" />
        <circle cx="840" cy="155" r="18" fill="#38bdf8" />
        <g transform="translate(70, 515)">
          <rect x="0" y="0" width="230" height="64" rx="20" fill="#131922" stroke="#38bdf8" stroke-width="2.5" />
          <text x="115" y="41" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="26" font-weight="700">Data</text>
          <rect x="280" y="0" width="230" height="64" rx="20" fill="#131922" stroke="#38bdf8" stroke-width="2.5" />
          <text x="395" y="41" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="26" font-weight="700">Agents</text>
          <rect x="560" y="0" width="230" height="64" rx="20" fill="#131922" stroke="#fb923c" stroke-width="2.5" />
          <text x="675" y="41" text-anchor="middle" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="26" font-weight="700">Quality</text>
        </g>
      </g>
      <text x="120" y="1335" fill="#f8fafc" font-family="system-ui, -apple-system, sans-serif" font-size="74" font-weight="800" letter-spacing="-0.03em">Data Quality</text>
      <text x="120" y="1405" fill="#38bdf8" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="600">LangGraph · Claude · Agent Pipelines</text>
    `),
  },

  // 9. CBIR — Slate Obsidian + Sky #38bdf8 + Orange #fb923c Viewfinder (from sanketp27/assets/vision.svg)
  'cbir.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgSlate)" />
      <circle cx="585" cy="630" r="360" fill="#38bdf8" opacity="0.2" filter="url(#glow)" />
      <circle cx="300" cy="400" r="240" fill="#fb923c" opacity="0.16" filter="url(#glow)" />
      ${pill(120, 120, 350, 'COMPUTER VISION', '#38bdf8', '#fb923c', '#f8fafc')}
      <!-- Viewfinder Reticle Card -->
      <g transform="translate(185, 340)" filter="url(#cardShadow)">
        <rect width="800" height="620" rx="44" fill="#0c1016" stroke="#212b3a" stroke-width="4" />
        <path d="M90 160 L90 90 L160 90 M640 90 L710 90 L710 160 M710 460 L710 530 L640 530 M160 530 L90 530 L90 460" fill="none" stroke="#fb923c" stroke-width="10" stroke-linecap="round" />
        <rect x="170" y="190" width="210" height="240" rx="26" fill="none" stroke="#38bdf8" stroke-width="6" stroke-dasharray="16 12" />
        <circle cx="540" cy="310" r="105" fill="none" stroke="#fb923c" stroke-width="6" />
        <circle cx="540" cy="310" r="22" fill="#fb923c" />
        <line x1="110" y1="310" x2="690" y2="310" stroke="#38bdf8" stroke-width="5" filter="url(#softGlow)" />
      </g>
      <text x="120" y="1335" fill="#f8fafc" font-family="system-ui, -apple-system, sans-serif" font-size="74" font-weight="800" letter-spacing="-0.03em">Vision / CBIR</text>
      <text x="120" y="1405" fill="#fb923c" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="600">Image Retrieval · Super-Resolution · IQA</text>
    `),
  },

  // 10. SiteVoice (ReplyOps) — Gemini Blue / Violet / Cyan
  'sitevoice.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgGemini)" />
      <circle cx="585" cy="610" r="360" fill="#4285F4" opacity="0.32" filter="url(#glow)" />
      <circle cx="880" cy="300" r="240" fill="#22D3EE" opacity="0.2" filter="url(#glow)" />
      ${pill(120, 120, 350, 'CONCEPT · GEMINI', '#4285F4', '#22D3EE', '#e0f2fe')}
      <g transform="translate(585, 630)" filter="url(#cardShadow)">
        <circle r="290" fill="none" stroke="#22D3EE" stroke-opacity="0.24" stroke-width="3" stroke-dasharray="14 18" />
        <circle r="215" fill="none" stroke="#8B5CF6" stroke-opacity="0.45" stroke-width="4" />
        <circle r="145" fill="url(#geminiGrad)" />
        <!-- 4-point Gemini spark inside orb -->
        <path d="M0 -72 C8 -20, 20 -8, 72 0 C20 8, 8 20, 0 72 C-8 20, -20 8, -72 0 C-20 -8, -8 -20, 0 -72 Z" fill="#FFFFFF" />
      </g>
      <text x="120" y="1335" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="82" font-weight="800" letter-spacing="-0.03em">SiteVoice</text>
      <text x="120" y="1405" fill="#93C5FD" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">Gemini Live API · ADK · Frontline Ops</text>
    `),
  },

  // 11. Tarmic Pharma — Medical Emerald/Teal theme + Capsule & Cross icon
  'tarmic-pharma.png': {
    w: W,
    h: H,
    svg: baseSvg(`
      <rect width="${W}" height="${H}" fill="url(#bgTarmic)" />
      <circle cx="585" cy="600" r="360" fill="#14B8A6" opacity="0.28" filter="url(#glow)" />
      ${pill(120, 120, 320, 'LIVE WEBSITE', '#34D399', '#34D399', '#ECFDF5')}
      <!-- Clean Pharmacy Cross + Capsule Emblem -->
      <g transform="translate(335, 360)" filter="url(#cardShadow)">
        <rect width="500" height="500" rx="124" fill="url(#tarmicGrad)" />
        <rect x="4" y="4" width="492" height="492" rx="120" fill="none" stroke="#FFFFFF" stroke-opacity="0.25" stroke-width="4" />
        <rect x="200" y="105" width="100" height="290" rx="34" fill="#FFFFFF" />
        <rect x="105" y="200" width="290" height="100" rx="34" fill="#FFFFFF" />
        <circle cx="250" cy="250" r="32" fill="#0D9488" />
      </g>
      <text x="120" y="1335" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="74" font-weight="800" letter-spacing="-0.03em">Tarmic Pharma</text>
      <text x="120" y="1405" fill="#5EEAD4" font-family="system-ui, -apple-system, sans-serif" font-size="31" font-weight="500">tarmic.in · Online Medicine Catalog</text>
    `),
  },

  // Wide hero banner (unchanged aspect 672:431 -> 1344x862)
  'hero-featured-wide.png': {
    w: 1344,
    h: 862,
    svg: baseSvg(`
      <rect width="1344" height="862" fill="url(#bgDarkHero)" />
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
