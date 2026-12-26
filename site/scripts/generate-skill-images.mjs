import sharp from 'sharp';
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';

const outDir = resolve('public/images/skills');
mkdirSync(outDir, { recursive: true });

const W = 1170; // 2x of 585
const H = 1560; // 2x of 780

function wrap(inner) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <defs>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="70" />
    </filter>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="28" stdDeviation="32" flood-color="#05030c" flood-opacity="0.5" />
    </filter>
    <linearGradient id="darkBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#17142b" />
      <stop offset="55%" stop-color="#0b0914" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="violet" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#9188ec" />
      <stop offset="50%" stop-color="#7163f1" />
      <stop offset="100%" stop-color="#3c30a3" />
    </linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.03" />
    </linearGradient>
  </defs>
  ${inner}
</svg>`;
}

const cards = {
  'nvidia.png': wrap(`
    <rect width="${W}" height="${H}" fill="url(#darkBg)" />
    <circle cx="585" cy="600" r="340" fill="#76b900" opacity="0.28" filter="url(#glow)" />
    <circle cx="880" cy="1180" r="240" fill="#7163f1" opacity="0.28" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#shadow)" />
    <!-- Stylized NVIDIA eye/spiral motif -->
    <circle cx="585" cy="645" r="230" fill="none" stroke="#76b900" stroke-width="18" stroke-opacity="0.88" />
    <path d="M410 645 C 455 510, 715 510, 760 645 C 715 780, 455 780, 410 645 Z" fill="none" stroke="#eaffc7" stroke-width="18" stroke-linecap="round" />
    <circle cx="585" cy="645" r="64" fill="#76b900" />
    <circle cx="585" cy="645" r="28" fill="#0b0914" />
    <rect x="170" y="236" width="250" height="54" rx="27" fill="#18181b" stroke="#76b900" stroke-opacity="0.6" />
    <text x="206" y="272" fill="#d9ff9a" font-family="sans-serif" font-size="24" font-weight="700" letter-spacing="0.06em">CERTIFIED PRO</text>
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="82" font-weight="700" letter-spacing="-0.03em">NVIDIA</text>
    <text x="120" y="1380" fill="#bbbac0" font-family="sans-serif" font-size="34">Agentic AI Professional</text>
    <text x="120" y="1435" fill="#76b900" font-family="sans-serif" font-size="26" font-weight="600">Verified Credential · Credly</text>
  `),
  'microsoft-azure.png': wrap(`
    <rect width="${W}" height="${H}" fill="#0a0e1d" />
    <circle cx="620" cy="590" r="360" fill="#0078d4" opacity="0.34" filter="url(#glow)" />
    <circle cx="250" cy="1160" r="240" fill="#7163f1" opacity="0.28" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#shadow)" />
    <!-- 4-square Microsoft mark -->
    <rect x="395" y="455" width="175" height="175" rx="24" fill="#f25022" />
    <rect x="600" y="455" width="175" height="175" rx="24" fill="#7fba00" />
    <rect x="395" y="660" width="175" height="175" rx="24" fill="#00a4ef" />
    <rect x="600" y="660" width="175" height="175" rx="24" fill="#ffb900" />
    <rect x="170" y="236" width="270" height="54" rx="27" fill="#18181b" stroke="#00a4ef" stroke-opacity="0.6" />
    <text x="206" y="272" fill="#bce8ff" font-family="sans-serif" font-size="24" font-weight="700" letter-spacing="0.06em">121× MS LEARN</text>
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">Microsoft Azure</text>
    <text x="120" y="1380" fill="#bbbac0" font-family="sans-serif" font-size="34">AI-103 · AI-900 · DP-900</text>
    <text x="120" y="1435" fill="#00a4ef" font-family="sans-serif" font-size="26" font-weight="600">35 Trophies · Associate &amp; Fundamentals</text>
  `),
  'google-cloud.png': wrap(`
    <rect width="${W}" height="${H}" fill="#0c0b16" />
    <circle cx="585" cy="600" r="360" fill="#4285f4" opacity="0.30" filter="url(#glow)" />
    <circle cx="320" cy="480" r="240" fill="#7163f1" opacity="0.32" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#shadow)" />
    <!-- Google Cloud geometric hexagon cloud -->
    <polygon points="585,435 765,540 765,750 585,855 405,750 405,540" fill="none" stroke="#4285f4" stroke-width="28" stroke-linejoin="round" />
    <path d="M405 540 L585 435 L765 540" fill="none" stroke="#ea4335" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" />
    <path d="M405 540 L405 750 L585 855" fill="none" stroke="#fbbc05" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" />
    <path d="M765 540 L765 750 L585 855" fill="none" stroke="#34a853" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" />
    <circle cx="585" cy="645" r="78" fill="#0c0b16" stroke="#e0e3ff" stroke-opacity="0.4" stroke-width="4" />
    <rect x="170" y="236" width="290" height="54" rx="27" fill="#18181b" stroke="#4285f4" stroke-opacity="0.6" />
    <text x="206" y="272" fill="#cfe2ff" font-family="sans-serif" font-size="24" font-weight="700" letter-spacing="0.06em">DIAMOND LEAGUE</text>
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">Google Cloud</text>
    <text x="120" y="1380" fill="#bbbac0" font-family="sans-serif" font-size="34">Vertex AI · Cloud Run · Skills</text>
    <text x="120" y="1435" fill="#8ab4f8" font-family="sans-serif" font-size="26" font-weight="600">23 Skill Badges · 23 Developer Badges</text>
  `),
  'oracle-oci.png': wrap(`
    <rect width="${W}" height="${H}" fill="#140c0f" />
    <circle cx="585" cy="600" r="340" fill="#f80000" opacity="0.26" filter="url(#glow)" />
    <circle cx="880" cy="1120" r="240" fill="#7163f1" opacity="0.24" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#shadow)" />
    <!-- Iconic Oracle stadium pill outline -->
    <rect x="315" y="505" width="540" height="280" rx="140" fill="none" stroke="#ff3b30" stroke-width="58" />
    <rect x="170" y="236" width="265" height="54" rx="27" fill="#18181b" stroke="#ff3b30" stroke-opacity="0.6" />
    <text x="206" y="272" fill="#ffd2cf" font-family="sans-serif" font-size="24" font-weight="700" letter-spacing="0.06em">OCI 2025 PRO</text>
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="82" font-weight="700" letter-spacing="-0.03em">Oracle Cloud</text>
    <text x="120" y="1380" fill="#bbbac0" font-family="sans-serif" font-size="34">GenAI &amp; AI Vector Search</text>
    <text x="120" y="1435" fill="#ff746c" font-family="sans-serif" font-size="26" font-weight="600">2× Professional Certifications</text>
  `),
  'applied-ai-stack.png': wrap(`
    <rect width="${W}" height="${H}" fill="#120e26" />
    <circle cx="585" cy="590" r="380" fill="#7163f1" opacity="0.45" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#9188ec" stroke-opacity="0.4" stroke-width="2" filter="url(#shadow)" />
    <!-- Stacked pill chips -->
    ${[
      ['ADK · MCP', 360, '#7163f1'],
      ['LangGraph', 490, '#4d3dd9'],
      ['RAG &amp; Vector', 620, '#241b4b'],
      ['Python · TS', 750, '#72e3a1'],
      ['FastAPI', 880, '#18181b'],
    ].map(([label, y, bg], i) => `
      <rect x="${220 + (i % 2) * 80}" y="${y}" width="650" height="96" rx="48" fill="${bg}" stroke="#ffffff" stroke-opacity="0.22" stroke-width="2" />
      <text x="${295 + (i % 2) * 80}" y="${Number(y) + 60}" fill="${bg === '#72e3a1' ? '#0d3b22' : '#ffffff'}" font-family="sans-serif" font-size="38" font-weight="700">${label}</text>
    `).join('')}
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">Applied AI</text>
    <text x="120" y="1380" fill="#e0e3ff" font-family="sans-serif" font-size="34">Agents · Retrieval · Voice AI</text>
    <text x="120" y="1435" fill="#9188ec" font-family="sans-serif" font-size="26" font-weight="600">Core Engineering Stack</text>
  `),
  'llm-ops.png': wrap(`
    <rect width="${W}" height="${H}" fill="url(#darkBg)" />
    <circle cx="585" cy="600" r="360" fill="#72e3a1" opacity="0.22" filter="url(#glow)" />
    <circle cx="820" cy="420" r="240" fill="#7163f1" opacity="0.32" filter="url(#glow)" />
    <rect x="120" y="180" width="930" height="930" rx="56" fill="url(#glass)" stroke="#ffffff" stroke-opacity="0.16" stroke-width="2" filter="url(#shadow)" />
    <!-- Observability trace bars -->
    ${[
      [220, 340, 420, '#72e3a1'],
      [220, 450, 680, '#7163f1'],
      [290, 560, 520, '#9188ec'],
      [360, 670, 380, '#72e3a1'],
      [220, 780, 730, '#4d3dd9'],
      [220, 890, 490, '#e0e3ff'],
    ].map(([x, y, w, c]) => `<rect x="${x}" y="${y}" width="${w}" height="48" rx="24" fill="${c}" opacity="0.9" />`).join('')}
    <rect x="170" y="236" width="250" height="54" rx="27" fill="#18181b" stroke="#72e3a1" stroke-opacity="0.6" />
    <circle cx="206" cy="263" r="9" fill="#72e3a1" />
    <text x="230" y="272" fill="#d3ffe6" font-family="sans-serif" font-size="24" font-weight="700" letter-spacing="0.06em">OBSERVABLE</text>
    <text x="120" y="1310" fill="#ffffff" font-family="sans-serif" font-size="78" font-weight="700" letter-spacing="-0.03em">AI / LLM Ops</text>
    <text x="120" y="1380" fill="#bbbac0" font-family="sans-serif" font-size="34">OpenTelemetry · Prometheus</text>
    <text x="120" y="1435" fill="#72e3a1" font-family="sans-serif" font-size="26" font-weight="600">Evals · Guardrails · Tracing</text>
  `),
};

for (const [filename, svg] of Object.entries(cards)) {
  const dest = resolve(outDir, filename);
  await sharp(Buffer.from(svg)).resize(W, H).png({ compressionLevel: 9 }).toFile(dest);
  console.log(`generated skills/${filename} (${W}x${H})`);
}
