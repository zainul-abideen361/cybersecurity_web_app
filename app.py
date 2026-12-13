"""
CYBER-DEFENSE // NEXUS-9 — Interactive Long-Form Cybersecurity Web Application
A single-file, production-ready NiceGUI application featuring GSAP scroll animations,
HTML5 Canvas Matrix/Cyber-Grid particle telemetry, 3D holographic card tilts,
live terminal simulation, and an interactive Cyber Readiness Assessment.
"""

from nicegui import ui, app

# ==============================================================================
# 1. CYBER-DEFENSE THEME, CUSTOM CSS & CLIENT-SIDE ANIMATION ENGINE
# ==============================================================================

CYBER_HEAD_HTML = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=Orbitron:wght@600;700;900&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>

<style>
  :root {
    --bg-obsidian: #05080f;
    --bg-panel: rgba(10, 16, 29, 0.72);
    --bg-panel-solid: #0a101d;
    --neon-cyan: #00f3ff;
    --electric-green: #00ff41;
    --alert-crimson: #ff2a6d;
    --text-primary: #e2e8f0;
    --text-muted: #8b9bb4;
    --border-cyan: rgba(0, 243, 255, 0.22);
    --border-green: rgba(0, 255, 65, 0.25);
  }

  * {
    box-sizing: border-box;
    scroll-behavior: smooth;
  }

  body, .q-page, .nicegui-content {
    background-color: var(--bg-obsidian) !important;
    color: var(--text-primary);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    overflow-x: hidden;
    margin: 0;
    padding: 0;
  }

  /* Custom Scrollbar */
  ::-webkit-scrollbar { width: 8px; }
  ::-webkit-scrollbar-track { background: #03050a; }
  ::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, var(--neon-cyan), var(--electric-green));
    border-radius: 4px;
  }

  /* Top Scroll Progress Telemetry Bar */
  #scroll-progress-bar {
    position: fixed;
    top: 0;
    left: 0;
    height: 3px;
    width: 0%;
    background: linear-gradient(90deg, var(--neon-cyan), var(--electric-green));
    box-shadow: 0 0 12px var(--neon-cyan), 0 0 20px var(--electric-green);
    z-index: 9999;
    transition: width 0.08s linear;
  }

  /* Full-Screen Matrix + Cyber-Grid Canvas */
  #cyber-canvas {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 0;
    pointer-events: none;
    opacity: 0.42;
  }

  /* Subtle CRT Scanline Overlay */
  .scanline-overlay {
    position: fixed;
    inset: 0;
    background: repeating-linear-gradient(
      0deg,
      rgba(0, 0, 0, 0.14) 0px,
      rgba(0, 0, 0, 0.14) 1px,
      transparent 1px,
      transparent 3px
    );
    pointer-events: none;
    z-index: 1;
  }

  /* Main App Container Layering */
  .cyber-wrapper {
    position: relative;
    z-index: 2;
    width: 100%;
  }

  /* Typography */
  .font-orbitron { font-family: 'Orbitron', sans-serif; }
  .font-mono-code { font-family: 'JetBrains Mono', monospace; }

  /* Glitch Headline Effect */
  .glitch-title {
    position: relative;
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    letter-spacing: 0.04em;
    color: #ffffff;
    text-shadow: 0 0 18px rgba(0, 243, 255, 0.45);
  }
  .glitch-title::before,
  .glitch-title::after {
    content: attr(data-text);
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: transparent;
  }
  .glitch-title::before {
    left: 2px;
    text-shadow: -2px 0 var(--alert-crimson);
    clip-path: inset(24% 0 42% 0);
    animation: glitch-anim-1 3.4s infinite linear alternate-reverse;
  }
  .glitch-title::after {
    left: -2px;
    text-shadow: -2px 0 var(--neon-cyan), 2px 2px var(--electric-green);
    clip-path: inset(58% 0 14% 0);
    animation: glitch-anim-2 2.7s infinite linear alternate-reverse;
  }

  @keyframes glitch-anim-1 {
    0%, 88% { clip-path: inset(100% 0 0 0); transform: translate(0); }
    90% { clip-path: inset(15% 0 65% 0); transform: translate(-3px, 1px); }
    92% { clip-path: inset(60% 0 12% 0); transform: translate(3px, -1px); }
    94% { clip-path: inset(32% 0 40% 0); transform: translate(-2px, 2px); }
    96% { clip-path: inset(75% 0 5% 0); transform: translate(2px, -2px); }
    100% { clip-path: inset(100% 0 0 0); transform: translate(0); }
  }

  @keyframes glitch-anim-2 {
    0%, 91% { clip-path: inset(100% 0 0 0); transform: translate(0); }
    93% { clip-path: inset(10% 0 70% 0); transform: translate(3px, -2px); }
    95% { clip-path: inset(48% 0 25% 0); transform: translate(-3px, 1px); }
    98% { clip-path: inset(80% 0 5% 0); transform: translate(2px, 1px); }
    100% { clip-path: inset(100% 0 0 0); transform: translate(0); }
  }

  /* Glassmorphic Cyber Cards + 3D Tilt */
  .cyber-card {
    background: var(--bg-panel);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid var(--border-cyan);
    border-radius: 14px;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.65), inset 0 0 20px rgba(0, 243, 255, 0.04);
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
    transform-style: preserve-3d;
    will-change: transform;
  }
  .cyber-card:hover {
    border-color: var(--neon-cyan);
    box-shadow: 0 14px 45px rgba(0, 243, 255, 0.16), inset 0 0 24px rgba(0, 243, 255, 0.08);
  }

  .cyber-card-green {
    border-color: var(--border-green);
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.65), inset 0 0 20px rgba(0, 255, 65, 0.04);
  }
  .cyber-card-green:hover {
    border-color: var(--electric-green);
    box-shadow: 0 14px 45px rgba(0, 255, 65, 0.15), inset 0 0 24px rgba(0, 255, 65, 0.08);
  }

  /* Key Takeaway Callout Box */
  .callout-box {
    background: linear-gradient(135deg, rgba(0, 243, 255, 0.08) 0%, rgba(0, 255, 65, 0.05) 100%);
    border-left: 4px solid var(--electric-green);
    border-top: 1px solid rgba(0, 255, 65, 0.2);
    border-right: 1px solid rgba(0, 243, 255, 0.15);
    border-bottom: 1px solid rgba(0, 243, 255, 0.15);
    border-radius: 0 12px 12px 0;
    padding: 1.25rem 1.5rem;
  }

  /* Highlighted Terminal / Code Block */
  .code-window {
    background: #03060c;
    border: 1px solid rgba(0, 243, 255, 0.28);
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.75);
  }
  .code-header {
    background: rgba(13, 22, 38, 0.95);
    border-bottom: 1px solid rgba(0, 243, 255, 0.18);
    padding: 0.55rem 1rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .code-body {
    padding: 1.15rem 1.25rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.84rem;
    line-height: 1.65;
    color: #cbd5e1;
    overflow-x: auto;
    white-space: pre;
  }

  /* Navigation Pill */
  .toc-link {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.6rem 0.85rem;
    border-radius: 8px;
    color: var(--text-muted);
    text-decoration: none;
    font-size: 0.88rem;
    border-left: 2px solid transparent;
    transition: all 0.2s ease;
  }
  .toc-link:hover, .toc-link.active {
    color: var(--neon-cyan);
    background: rgba(0, 243, 255, 0.08);
    border-left-color: var(--neon-cyan);
    transform: translateX(4px);
  }

  /* Glowing Badges & Pulse Indicator */
  .pulse-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--electric-green);
    box-shadow: 0 0 10px var(--electric-green);
    animation: pulse-ring 1.8s infinite ease-in-out;
  }
  @keyframes pulse-ring {
    0%, 100% { transform: scale(0.95); opacity: 0.85; }
    50% { transform: scale(1.3); opacity: 1; }
  }

  /* Radar / Threat Node Pulse on Threat Map */
  .threat-ping {
    animation: ping-ripple 2.4s cubic-bezier(0, 0, 0.2, 1) infinite;
    transform-origin: center;
  }
  @keyframes ping-ripple {
    0% { r: 4; opacity: 0.95; }
    100% { r: 22; opacity: 0; }
  }

  /* Smooth Scroll Reveal Initial State */
  .reveal-section {
    opacity: 0;
    transform: translateY(32px);
  }

  /* Article Prose Styling */
  .article-p {
    color: #cbd5e1;
    font-size: 1.03rem;
    line-height: 1.82;
    margin-bottom: 1.15rem;
  }
  .chapter-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.14em;
    color: var(--electric-green);
    text-transform: uppercase;
  }
  .chapter-heading {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(1.35rem, 2.5vw, 1.85rem);
    font-weight: 700;
    color: #ffffff;
    letter-spacing: 0.02em;
    margin-top: 0.25rem;
    margin-bottom: 1.1rem;
  }
</style>
"""

CYBER_BODY_SCRIPTS = """
<div id="scroll-progress-bar"></div>
<canvas id="cyber-canvas"></canvas>
<div class="scanline-overlay"></div>

<script>
(function() {
  // 1. Scroll Progress Bar & Active TOC Highlighter
  const progressBar = document.getElementById('scroll-progress-bar');
  const sections = ['hero', 'chapter-1', 'chapter-2', 'chapter-3', 'chapter-4', 'assessment'];

  function updateScrollTelemetry() {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
    if (progressBar) progressBar.style.width = pct.toFixed(2) + '%';

    let currentId = 'hero';
    for (const id of sections) {
      const el = document.getElementById(id);
      if (el) {
        const rect = el.getBoundingClientRect();
        if (rect.top <= 220) currentId = id;
      }
    }
    document.querySelectorAll('.toc-link').forEach(link => {
      link.classList.toggle('active', link.getAttribute('data-target') === currentId);
    });
  }
  window.addEventListener('scroll', updateScrollTelemetry, { passive: true });
  updateScrollTelemetry();

  // 2. 60fps Hybrid Matrix Rain + Cyber Perspective Grid Canvas
  const canvas = document.getElementById('cyber-canvas');
  const ctx = canvas.getContext('2d');
  let width = canvas.width = window.innerWidth;
  let height = canvas.height = window.innerHeight;

  const glyphs = '01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲンABCDEF0123456789<>/{}[]';
  const fontSize = 14;
  let columns = Math.floor(width / fontSize);
  let drops = Array.from({ length: columns }, () => Math.random() * -80);
  let gridOffset = 0;

  window.addEventListener('resize', () => {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
    columns = Math.floor(width / fontSize);
    drops = Array.from({ length: columns }, (_, i) => drops[i] || Math.random() * -60);
  });

  function renderCyberBackground() {
    // Trail fade in deep obsidian
    ctx.fillStyle = 'rgba(5, 8, 15, 0.14)';
    ctx.fillRect(0, 0, width, height);

    // Subtle moving perspective cyber-grid at bottom horizon
    gridOffset = (gridOffset + 0.45) % 40;
    ctx.strokeStyle = 'rgba(0, 243, 255, 0.065)';
    ctx.lineWidth = 1;
    const horizon = height * 0.62;
    for (let y = horizon; y < height; y += 28) {
      ctx.beginPath();
      ctx.moveTo(0, y + (gridOffset * 0.5));
      ctx.lineTo(width, y + (gridOffset * 0.5));
      ctx.stroke();
    }
    for (let x = -width * 0.5; x < width * 1.5; x += 65) {
      ctx.beginPath();
      ctx.moveTo(width * 0.5 + (x - width * 0.5) * 0.25, horizon);
      ctx.lineTo(x, height);
      ctx.stroke();
    }

    // Matrix digital rain columns
    ctx.font = fontSize + 'px "JetBrains Mono", monospace';
    for (let i = 0; i < drops.length; i++) {
      // Sparse columns for clean aesthetic & high FPS
      if (i % 2 !== 0) continue;
      const text = glyphs.charAt(Math.floor(Math.random() * glyphs.length));
      const x = i * fontSize;
      const y = drops[i] * fontSize;

      ctx.fillStyle = Math.random() > 0.92 ? '#00f3ff' : '#00ff41';
      ctx.fillText(text, x, y);

      if (y > height && Math.random() > 0.982) {
        drops[i] = 0;
      }
      drops[i] += 0.65;
    }
    requestAnimationFrame(renderCyberBackground);
  }
  requestAnimationFrame(renderCyberBackground);

  // 3. GSAP ScrollTrigger Animations + 3D Card Tilt Engine
  function initMotionEngine() {
    if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
      gsap.registerPlugin(ScrollTrigger);
      document.querySelectorAll('.reveal-section').forEach((sec) => {
        gsap.to(sec, {
          opacity: 1,
          y: 0,
          duration: 0.85,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: sec,
            start: 'top 86%',
            once: true
          }
        });
      });
    } else {
      document.querySelectorAll('.reveal-section').forEach(el => {
        el.style.opacity = '1';
        el.style.transform = 'none';
      });
    }

    // Interactive 3D Tilt Hover on .tilt-card elements
    document.querySelectorAll('.tilt-card').forEach(card => {
      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        const rotateX = ((y - centerY) / centerY) * -5.5;
        const rotateY = ((x - centerX) / centerX) * 5.5;
        card.style.transform = `perspective(950px) rotateX(${rotateX.toFixed(2)}deg) rotateY(${rotateY.toFixed(2)}deg) scale3d(1.01, 1.01, 1.01)`;
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = 'perspective(950px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => setTimeout(initMotionEngine, 120));
  } else {
    setTimeout(initMotionEngine, 120);
  }
})();
</script>
"""

# ==============================================================================
# 2. REUSABLE UI HELPER COMPONENTS
# ==============================================================================

def render_code_block(filename: str, language: str, code_text: str):
    """Renders a sleek cyberpunk terminal/code window with one-click copy."""
    with ui.element('div').classes('code-window my-5 w-full'):
        with ui.element('div').classes('code-header'):
            with ui.row().classes('items-center gap-2'):
                ui.html('<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#ff2a6d;"></span>')
                ui.html('<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#facc15;"></span>')
                ui.html('<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#00ff41;"></span>')
                ui.label(filename).classes('font-mono-code text-xs text-cyan-300 ml-2')
            with ui.row().classes('items-center gap-3'):
                ui.label(language).classes('font-mono-code text-[11px] uppercase tracking-wider text-slate-400')
                ui.button(
                    'COPY',
                    on_click=lambda c=code_text: (
                        ui.clipboard.write(c),
                        ui.notify('Payload copied to clipboard', color='positive', position='bottom-right')
                    )
                ).props('flat dense size=xs').classes('font-mono-code text-xs text-emerald-400 hover:text-cyan-300')
        ui.element('pre').classes('code-body m-0').add_slot('default', code_text)


def render_callout(title: str, body: str):
    """Renders a highlighted Key Takeaway callout card."""
    with ui.element('div').classes('callout-box my-6'):
        with ui.row().classes('items-center gap-2 mb-1.5'):
            ui.icon('shield', color='#00ff41').classes('text-lg')
            ui.label(title).classes('font-orbitron text-xs tracking-widest uppercase text-emerald-400 font-bold')
        ui.label(body).classes('text-slate-200 text-sm leading-relaxed')


# ==============================================================================
# 3. LIVE TELEMETRY & INTERACTIVE SIMULATION WIDGETS
# ==============================================================================

TERMINAL_SCENARIOS = {
    'Zero-Trust Policy Engine': [
        '[00:00.12] INIT // Zero-Trust Continuous Verification Daemon v4.8',
        '[00:00.41] REQ  -> Subject: svc-payment-core@prod.mesh | Target: vault://kms/master-key',
        '[00:00.68] CHK  -> SPIFFE X.509 SVID Validated (TTL: 294s remaining)',
        '[00:00.95] CHK  -> Hardware TPM 2.0 Attestation Quote: PCR[0,7] VERIFIED',
        '[00:01.24] RISK -> Behavioral Anomaly Score: 0.04 / 1.00 (Nominal)',
        '[00:01.52] AUTH -> Ephemeral mTLS Tunnel Provisioned [AES-256-GCM + ML-KEM-768]',
        '[00:01.80] DONE -> Access Granted (Least-Privilege Scope: decrypt:single-record)'
    ],
    'AI Phishing & Deepfake Hunt': [
        '[00:00.10] SCAN -> Inbound Executive Voice/Video Stream (SIP/WebRTC Gateway)',
        '[00:00.38] ML   -> Analyzing Spectral Micro-Tremors & Glottal Pulse Cadence...',
        '[00:00.74] WARN -> Synthetic Neural Vocoder Artifacts Detected (98.7% Confidence)',
        '[00:01.05] OSINT-> Cross-checking C2 Infrastructure: AS209103 (Bulletproof Hosting)',
        '[00:01.36] ACT  -> Session Quarantined | Out-of-Band FIDO2 Hardware Challenge Issued',
        '[00:01.65] DONE -> Credential Harvest & Wire Fraud Attempt Neutralized in 1.65s'
    ],
    'Post-Quantum TLS Handshake': [
        '[00:00.09] TLS  -> ClientHello (TLS 1.3 + Hybrid X25519MLKEM768 KeyShare)',
        '[00:00.33] PQC  -> Encapsulating 1184-byte ML-KEM-768 Public Lattice Key...',
        '[00:00.61] SIGN -> Verifying Server Identity via ML-DSA-65 (CRYSTALS-Dilithium)',
        '[00:00.92] KDF  -> HKDF-SHA3-384 Session Keys Derived (Quantum-Resistant)',
        '[00:01.19] SEC  -> Harvest-Now-Decrypt-Later (HNDL) Mitigation: ACTIVE',
        '[00:01.44] DONE -> Encrypted Channel Established (0-RTT Replay Protection ON)'
    ]
}

THREAT_VECTORS = [
    {
        'id': 'V-01',
        'name': 'Autonomous Polymorphic Phishing',
        'origin': 'Distributed Botnet // EU-East',
        'target': 'Identity Providers (IdP)',
        'severity': 'CRITICAL',
        'cx': 185, 'cy': 115,
        'mitigation': 'Enforce phishing-resistant FIDO2/WebAuthn passkeys and disable legacy SMS/TOTP fallback.'
    },
    {
        'id': 'V-02',
        'name': 'Exfiltration-First Ransomware (RaaS)',
        'origin': 'Tor Hidden Relay // APAC',
        'target': 'Cloud Object Storage & Hypervisors',
        'severity': 'HIGH',
        'cx': 445, 'cy': 155,
        'mitigation': 'Deploy immutable WORM backups, micro-segmented east-west firewalls, and EDR kernel telemetry.'
    },
    {
        'id': 'V-03',
        'name': 'Harvest-Now, Decrypt-Later (HNDL)',
        'origin': 'State-Nexus Fiber Tap // Trans-Atlantic',
        'target': 'Long-Lived TLS & VPN Traffic',
        'severity': 'ELEVATED',
        'cx': 310, 'cy': 95,
        'mitigation': 'Upgrade TLS 1.3 endpoints to hybrid X25519+ML-KEM-768 (NIST FIPS 203) key exchange.'
    },
    {
        'id': 'V-04',
        'name': 'LLM Prompt Injection & Token Theft',
        'origin': 'Compromised NPM/PyPI Package',
        'target': 'Enterprise AI Agents & CI/CD',
        'severity': 'CRITICAL',
        'cx': 125, 'cy': 195,
        'mitigation': 'Isolate AI agent tool execution in ephemeral sandboxes with strict egress allowlists.'
    }
]


# ==============================================================================
# 4. MAIN PAGE BUILDER
# ==============================================================================

@ui.page('/')
def index():
    ui.add_head_html(CYBER_HEAD_HTML)
    ui.add_body_html(CYBER_BODY_SCRIPTS)

    with ui.element('div').classes('cyber-wrapper min-h-screen'):

        # ----------------------------------------------------------------------
        # TOP NAVIGATION BAR
        # ----------------------------------------------------------------------
        with ui.element('header').classes(
            'sticky top-0 z-50 w-full border-b border-cyan-500/20 '
            'bg-[#05080f]/85 backdrop-blur-md px-4 md:px-10 py-3'
        ):
            with ui.row().classes('max-w-7xl mx-auto w-full items-center justify-between'):
                with ui.row().classes('items-center gap-3'):
                    ui.html('<div class="pulse-dot"></div>')
                    ui.label('AEGIS // CYBER-INTEL').classes(
                        'font-orbitron font-bold text-sm md:text-base tracking-widest text-white'
                    )
                    ui.badge('CLEARANCE: LEVEL-5', color='cyan').props('outline').classes(
                        'font-mono-code text-[10px] hidden sm:inline-flex'
                    )

                with ui.row().classes('items-center gap-4 md:gap-6 font-mono-code text-xs'):
                    ui.link('01. SOCIAL ENG', '#chapter-1').classes('text-slate-300 hover:text-cyan-400 no-underline hidden md:inline')
                    ui.link('02. RANSOMWARE', '#chapter-2').classes('text-slate-300 hover:text-cyan-400 no-underline hidden md:inline')
                    ui.link('03. ZERO-TRUST', '#chapter-3').classes('text-slate-300 hover:text-cyan-400 no-underline hidden md:inline')
                    ui.link('04. POST-QUANTUM', '#chapter-4').classes('text-slate-300 hover:text-cyan-400 no-underline hidden md:inline')
                    ui.link('AUDIT QUIZ', '#assessment').classes(
                        'px-3 py-1.5 rounded border border-emerald-400/50 text-emerald-400 '
                        'hover:bg-emerald-400/10 no-underline font-bold'
                    )

        # ----------------------------------------------------------------------
        # HERO SECTION + INTERACTIVE LIVE TERMINAL & THREAT TELEMETRY
        # ----------------------------------------------------------------------
        with ui.element('section').props('id="hero"').classes('max-w-7xl mx-auto px-4 md:px-10 pt-12 pb-16'):
            with ui.grid().classes('grid-cols-1 lg:grid-cols-12 gap-8 items-center'):

                # Left Column: Headline & Executive Brief
                with ui.column().classes('lg:col-span-7 gap-4'):
                    with ui.row().classes('items-center gap-2'):
                        ui.badge('THREAT LANDSCAPE REPORT // 2026 EDITION').classes(
                            'font-mono-code text-xs bg-cyan-500/15 text-cyan-300 border border-cyan-400/40 px-3 py-1'
                        )
                        ui.label('READ TIME: 14 MIN').classes('font-mono-code text-xs text-emerald-400')

                    ui.html(
                        '<h1 class="glitch-title text-3xl sm:text-4xl md:text-5xl leading-tight my-1" '
                        'data-text="MODERN CYBERSECURITY: ZERO-TRUST, AI THREATS & NEXT-GEN ENCRYPTION">'
                        'MODERN CYBERSECURITY: ZERO-TRUST, AI THREATS &amp; NEXT-GEN ENCRYPTION'
                        '</h1>'
                    )

                    ui.label(
                        'Perimeter firewalls are obsolete. As autonomous AI adversaries weaponize hyper-realistic '
                        'social engineering and nation-state actors harvest encrypted traffic for future quantum '
                        'decryption, enterprise defense must transition to continuous cryptographic identity and '
                        'post-quantum primitives.'
                    ).classes('text-slate-300 text-base md:text-lg leading-relaxed')

                    # Metric Telemetry Cards (3D Tilt Enabled)
                    with ui.grid().classes('grid-cols-1 sm:grid-cols-3 gap-4 w-full mt-2'):
                        metrics = [
                            ('74%', 'Breaches Involving Human Element', 'text-cyan-400'),
                            ('2,048-bit', 'RSA Vulnerable to Shor’s Algorithm', 'text-emerald-400'),
                            ('< 45 min', 'Median Lateral Movement Breakout', 'text-rose-400'),
                        ]
                        for val, desc, color_cls in metrics:
                            with ui.element('div').classes('cyber-card tilt-card p-4'):
                                ui.label(val).classes(f'font-orbitron text-xl md:text-2xl font-bold {color_cls}')
                                ui.label(desc).classes('text-xs text-slate-400 mt-1 leading-snug')

                # Right Column: Interactive Live-Typing Cyber Terminal Simulation
                with ui.column().classes('lg:col-span-5 w-full'):
                    with ui.element('div').classes('cyber-card cyber-card-green p-4 md:p-5 w-full'):
                        with ui.row().classes('items-center justify-between w-full mb-3'):
                            with ui.row().classes('items-center gap-2'):
                                ui.icon('terminal', color='#00ff41')
                                ui.label('LIVE DEFENSE KERNEL // SIMULATOR').classes(
                                    'font-mono-code text-xs font-bold text-emerald-400 tracking-wider'
                                )
                            ui.badge('ONLINE', color='green').classes('font-mono-code text-[10px]')

                        selected_scenario = {'value': 'Zero-Trust Policy Engine'}
                        terminal_state = {'lines': [], 'step': 0, 'running': True}

                        terminal_output = ui.html('').classes(
                            'w-full h-56 overflow-y-auto bg-[#03050a] border border-emerald-500/25 '
                            'rounded-lg p-3.5 font-mono-code text-xs leading-relaxed text-emerald-300'
                        )

                        def render_terminal_lines():
                            formatted = []
                            for line in terminal_state['lines']:
                                if 'WARN' in line:
                                    formatted.append(f'<div style="color:#ff2a6d;">{line}</div>')
                                elif 'DONE' in line or 'AUTH' in line or 'SEC' in line:
                                    formatted.append(f'<div style="color:#00f3ff;font-weight:600;">{line}</div>')
                                else:
                                    formatted.append(f'<div>{line}</div>')
                            formatted.append('<div style="color:#00ff41;">root@aegis-node:~# <span class="animate-pulse">█</span></div>')
                            terminal_output.set_content(''.join(formatted))

                        def trigger_scenario(name: str):
                            selected_scenario['value'] = name
                            terminal_state['lines'] = [f'$ exec ./run_defense_probe.py --module="{name}"']
                            terminal_state['step'] = 0
                            terminal_state['running'] = True
                            render_terminal_lines()

                        def tick_terminal():
                            if not terminal_state['running']:
                                return
                            script = TERMINAL_SCENARIOS[selected_scenario['value']]
                            idx = terminal_state['step']
                            if idx < len(script):
                                terminal_state['lines'].append(script[idx])
                                terminal_state['step'] += 1
                                render_terminal_lines()
                            else:
                                terminal_state['running'] = False

                        ui.timer(0.55, tick_terminal)
                        trigger_scenario('Zero-Trust Policy Engine')

                        with ui.row().classes('gap-2 mt-3 flex-wrap'):
                            for sc_name in TERMINAL_SCENARIOS.keys():
                                ui.button(
                                    sc_name.split()[0] + ' ' + sc_name.split()[1],
                                    on_click=lambda s=sc_name: trigger_scenario(s)
                                ).props('outline size=sm').classes(
                                    'font-mono-code text-[11px] text-cyan-300 border-cyan-500/40 hover:bg-cyan-500/15'
                                )

        # ----------------------------------------------------------------------
        # MAIN CONTENT GRID: STICKY TABLE OF CONTENTS + LONG-FORM CHAPTERS
        # ----------------------------------------------------------------------
        with ui.element('div').classes('max-w-7xl mx-auto px-4 md:px-10 pb-20'):
            with ui.grid().classes('grid-cols-1 lg:grid-cols-12 gap-8 items-start'):

                # Sticky Sidebar: Interactive Table of Contents + Threat Radar Map
                with ui.column().classes('lg:col-span-4 lg:sticky lg:top-20 gap-6'):

                    # TOC Card
                    with ui.element('div').classes('cyber-card p-5 w-full'):
                        ui.label('NAVIGATION MATRIX').classes(
                            'font-orbitron text-xs font-bold tracking-widest text-cyan-400 mb-3'
                        )
                        toc_items = [
                            ('hero', '00 // Executive Telemetry'),
                            ('chapter-1', '01 // AI-Driven Social Engineering'),
                            ('chapter-2', '02 // Modern Ransomware Evolution'),
                            ('chapter-3', '03 // Zero-Trust Architecture (ZTA)'),
                            ('chapter-4', '04 // Post-Quantum Cryptography'),
                            ('assessment', '05 // Cyber Readiness Audit'),
                        ]
                        for target_id, label_text in toc_items:
                            ui.html(
                                f'<a href="#{target_id}" data-target="{target_id}" class="toc-link font-mono-code">'
                                f'<span>▸</span><span>{label_text}</span></a>'
                            )

                    # Interactive Global Threat Vector Map Card
                    with ui.element('div').classes('cyber-card p-5 w-full'):
                        with ui.row().classes('items-center justify-between w-full mb-2'):
                            ui.label('ACTIVE THREAT TELEMETRY').classes(
                                'font-orbitron text-xs font-bold tracking-widest text-emerald-400'
                            )
                            ui.label('CLICK NODE').classes('font-mono-code text-[10px] text-cyan-300')

                        active_vector_detail = ui.column().classes(
                            'mt-3 p-3 rounded-lg bg-[#04070e] border border-cyan-500/20 w-full gap-1'
                        )

                        def select_vector(vec: dict):
                            active_vector_detail.clear()
                            with active_vector_detail:
                                with ui.row().classes('items-center justify-between w-full'):
                                    ui.label(f"{vec['id']} // {vec['name']}").classes(
                                        'font-mono-code text-xs font-bold text-cyan-300'
                                    )
                                    ui.badge(vec['severity'], color='red' if vec['severity'] == 'CRITICAL' else 'orange').classes(
                                        'font-mono-code text-[10px]'
                                    )
                                ui.label(f"Origin: {vec['origin']}").classes('font-mono-code text-[11px] text-slate-400')
                                ui.label(f"Mitigation: {vec['mitigation']}").classes('text-xs text-slate-200 mt-1 leading-snug')

                        # Interactive SVG World/Network Grid with Clickable Threat Nodes
                        with ui.row().classes('w-full justify-center bg-[#03050a] rounded-lg border border-cyan-500/20 p-2'):
                            svg_nodes = []
                            for v in THREAT_VECTORS:
                                color = '#ff2a6d' if v['severity'] == 'CRITICAL' else '#00f3ff'
                                svg_nodes.append(
                                    f'<circle cx="{v["cx"]}" cy="{v["cy"]}" r="6" fill="none" stroke="{color}" stroke-width="1.5" class="threat-ping"/>'
                                    f'<circle cx="{v["cx"]}" cy="{v["cy"]}" r="5" fill="{color}"/>'
                                    f'<text x="{v["cx"] + 9}" y="{v["cy"] + 4}" fill="#e2e8f0" font-family="JetBrains Mono" font-size="10">{v["id"]}</text>'
                                )
                            map_svg = f"""
                            <svg viewBox="0 0 560 250" class="w-full h-auto">
                              <defs>
                                <pattern id="smallGrid" width="20" height="20" patternUnits="userSpaceOnUse">
                                  <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(0,243,255,0.08)" stroke-width="0.7"/>
                                </pattern>
                              </defs>
                              <rect width="560" height="250" fill="url(#smallGrid)" />
                              <!-- Stylized Cyber Continents / Backbone Arcs -->
                              <path d="M60,80 Q130,50 190,95 T310,95 T455,145" fill="none" stroke="rgba(0,255,65,0.28)" stroke-width="1.2" stroke-dasharray="4 4"/>
                              <path d="M125,195 Q220,140 310,95 T445,155" fill="none" stroke="rgba(0,243,255,0.28)" stroke-width="1.2" stroke-dasharray="3 3"/>
                              <polygon points="85,75 165,65 195,120 145,155 95,130" fill="rgba(0,243,255,0.06)" stroke="rgba(0,243,255,0.25)"/>
                              <polygon points="275,60 365,55 385,115 305,125 270,95" fill="rgba(0,243,255,0.06)" stroke="rgba(0,243,255,0.25)"/>
                              <polygon points="405,115 495,110 510,175 435,185 400,150" fill="rgba(0,243,255,0.06)" stroke="rgba(0,243,255,0.25)"/>
                              <polygon points="105,165 160,165 170,225 120,230" fill="rgba(0,243,255,0.06)" stroke="rgba(0,243,255,0.25)"/>
                              {''.join(svg_nodes)}
                            </svg>
                            """
                            ui.html(map_svg).classes('w-full')

                        with ui.row().classes('gap-1.5 mt-2 flex-wrap'):
                            for v in THREAT_VECTORS:
                                ui.button(
                                    v['id'],
                                    on_click=lambda vec=v: select_vector(vec)
                                ).props('flat dense size=sm').classes(
                                    'font-mono-code text-xs px-2.5 py-1 rounded bg-cyan-500/10 text-cyan-300 border border-cyan-500/30'
                                )

                        select_vector(THREAT_VECTORS[0])

                # --------------------------------------------------------------
                # RIGHT COLUMN: COMPREHENSIVE LONG-FORM ARTICLE CHAPTERS
                # --------------------------------------------------------------
                with ui.column().classes('lg:col-span-8 gap-12'):

                    # ==========================================================
                    # CHAPTER 1: AI-DRIVEN SOCIAL ENGINEERING
                    # ==========================================================
                    with ui.element('article').props('id="chapter-1"').classes('cyber-card p-6 md:p-9 reveal-section w-full'):
                        ui.label('CHAPTER 01 // COGNITIVE EXPLOITATION').classes('chapter-tag')
                        ui.html('<h2 class="chapter-heading">AI-Driven Social Engineering &amp; Synthetic Identity Attacks</h2>')

                        ui.label(
                            'Traditional phishing relied on mass-mailed templates riddled with grammatical anomalies and '
                            'static malicious attachments. Modern threat actors have replaced manual reconnaissance with '
                            'autonomous Large Language Model (LLM) pipelines that ingest public corporate filings, GitHub '
                            'commit histories, LinkedIn organizational graphs, and leaked credential dumps to synthesize '
                            'hyper-personalized spear-phishing campaigns at machine speed.'
                        ).classes('article-p')

                        ui.label(
                            'More critically, real-time neural voice cloning and diffusion-based video synthesis have '
                            'compromised audio-visual trust. In documented multi-million-dollar enterprise intrusions, '
                            'adversaries joined live video conference bridges using cloned likenesses of Chief Financial '
                            'Officers—trained on fewer than 30 seconds of earnings-call audio—to authorize urgent '
                            'cross-border treasury transfers while bypassing legacy email-security gateways entirely.'
                        ).classes('article-p')

                        with ui.grid().classes('grid-cols-1 md:grid-cols-2 gap-4 my-5'):
                            with ui.element('div').classes('tilt-card p-4 rounded-xl bg-[#060b16] border border-cyan-500/25'):
                                ui.label('Adversary-in-the-Middle (AiTM)').classes('font-orbitron text-sm text-cyan-400 font-bold mb-1')
                                ui.label(
                                    'Reverse-proxy phishing kits intercept authentication flows in real time, capturing '
                                    'both credentials and post-MFA session cookies—rendering push-notification and SMS '
                                    'multi-factor authentication ineffective.'
                                ).classes('text-xs text-slate-300 leading-relaxed')

                            with ui.element('div').classes('tilt-card p-4 rounded-xl bg-[#060b16] border border-emerald-500/25'):
                                ui.label('Cryptographic Origin Binding').classes('font-orbitron text-sm text-emerald-400 font-bold mb-1')
                                ui.label(
                                    'FIDO2 / WebAuthn passkeys bind cryptographic challenge-response signatures directly to '
                                    'the TLS origin domain. Even if an employee clicks an AiTM proxy link, the hardware '
                                    'authenticator refuses to sign assertions for a spoofed domain.'
                                ).classes('text-xs text-slate-300 leading-relaxed')

                        render_code_block(
                            'webauthn_verifier.py',
                            'PYTHON // FIDO2 ORIGIN ENFORCEMENT',
                            """from fido2.server import Fido2Server
from fido2.webauthn import PublicKeyCredentialRpEntity

# Bind Relying Party strictly to canonical enterprise domain
rp = PublicKeyCredentialRpEntity(id="auth.aegis-enterprise.io", name="Aegis Zero-Trust IdP")
server = Fido2Server(rp, attestation="direct")

def verify_assertion(credential_data, expected_challenge: bytes, stored_public_key):
    # Cryptographically rejects Adversary-in-the-Middle (AiTM) proxy domains
    auth_data = server.authenticate_complete(
        state={"challenge": expected_challenge},
        credentials=[stored_public_key],
        response=credential_data,
    )
    if not auth_data.flags.user_verified:
        raise PermissionError("Biometric or hardware PIN verification missing")
    return {"status": "VERIFIED", "sign_count": auth_data.counter}"""
                        )

                        render_callout(
                            'DEFENSIVE IMPERATIVE // CHAPTER 01',
                            'Retire legacy OTP, SMS, and MFA push notifications across all privileged and employee accounts. '
                            'Enforce hardware-backed FIDO2 passkeys combined with out-of-band cryptographic signing for '
                            'high-value financial and administrative approvals.'
                        )

                    # ==========================================================
                    # CHAPTER 2: RANSOMWARE EVOLUTION
                    # ==========================================================
                    with ui.element('article').props('id="chapter-2"').classes('cyber-card p-6 md:p-9 reveal-section w-full'):
                        ui.label('CHAPTER 02 // EXTORTION ECONOMY').classes('chapter-tag')
                        ui.html('<h2 class="chapter-heading">Ransomware Evolution: From Locker Malware to Quadruple Extortion</h2>')

                        ui.label(
                            'Ransomware has matured from opportunistic endpoint encryption into a specialized, vertically '
                            'integrated Ransomware-as-a-Service (RaaS) supply chain. Initial Access Brokers (IABs) harvest '
                            'valid VPN tokens, exploit edge appliances (such as unpatched SSL-VPN concentrators), and auction '
                            'footholds to affiliate operators who execute silent lateral movement using legitimate administrative '
                            'binaries—a technique known as Living-off-the-Land (LotL).'
                        ).classes('article-p')

                        ui.label(
                            'Rather than immediately detonating encryption payloads, modern operators prioritize high-speed '
                            'data exfiltration over encrypted cloud channels (Rclone, Mega, or compromised S3 buckets) before '
                            'targeting hypervisor infrastructure (VMware ESXi) and Active Directory domain controllers. '
                            'Even organizations with intact offline backups face triple and quadruple extortion: public leak '
                            'sites, direct harassment of customers/regulators, and distributed denial-of-service (DDoS) '
                            'attacks timed to coincide with statutory breach disclosures.'
                        ).classes('article-p')

                        # Attack Kill-Chain Stages Grid
                        with ui.grid().classes('grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 my-5'):
                            stages = [
                                ('01. INITIAL ACCESS', 'Stolen session cookies, edge appliance CVEs, or OAuth consent abuse.'),
                                ('02. PRIVILEGE ESC.', 'Kerberoasting, ADCS ESC1-ESC8 abuse, and LSASS memory dumping.'),
                                ('03. EXFILTRATION', 'Throttled HTTPS/DNS tunneling of PII & IP prior to payload staging.'),
                                ('04. HYPERVISOR LOCK', 'Linux ELF encryptors targeting ESXi datastores & snapshot deletion.'),
                            ]
                            for st_title, st_body in stages:
                                with ui.element('div').classes('tilt-card p-3.5 rounded-lg bg-[#04070f] border border-rose-500/30'):
                                    ui.label(st_title).classes('font-mono-code text-xs font-bold text-rose-400 mb-1')
                                    ui.label(st_body).classes('text-xs text-slate-300 leading-relaxed')

                        render_code_block(
                            'sigma_exfil_detection.yml',
                            'YAML // SIEM TELEMETRY RULE',
                            """title: High-Volume Cloud Storage Exfiltration via Rclone Binary
id: 9f4b2c81-7e3a-4d19-b8a2-55c901e84f10
status: production
logsource:
  category: process_creation
  product: windows
detection:
  selection_img:
    Image|endswith: '\\rclone.exe'
  selection_cli:
    CommandLine|contains|all:
      - 'copy'
      - '--transfers'
    CommandLine|contains:
      - 'mega:'
      - 's3:'
      - 'b2:'
  condition: selection_img and selection_cli
level: critical
tags:
  - attack.exfiltration
  - attack.t1567.002"""
                        )

                        render_callout(
                            'DEFENSIVE IMPERATIVE // CHAPTER 02',
                            'Eliminate standing administrative privileges via Just-In-Time (JIT) PAM, isolate hypervisor '
                            'management interfaces onto dedicated out-of-band VLANs, and enforce egress DLP controls that '
                            'block unauthorized cloud-storage CLI tools.'
                        )

                    # ==========================================================
                    # CHAPTER 3: ZERO-TRUST NETWORK ARCHITECTURE (ZTA)
                    # ==========================================================
                    with ui.element('article').props('id="chapter-3"').classes('cyber-card p-6 md:p-9 reveal-section w-full'):
                        ui.label('CHAPTER 03 // IDENTITY-CENTRIC PERIMETER').classes('chapter-tag')
                        ui.html('<h2 class="chapter-heading">Zero-Trust Architecture: Continuous Verification &amp; Micro-Segmentation</h2>')

                        ui.label(
                            'Defined formally in NIST SP 800-207, Zero-Trust Architecture (ZTA) eliminates implicit trust '
                            'derived from physical or network location. Whether a request originates from a corporate '
                            'headquarters subnet or a public airport Wi-Fi hotspot, every packet, API call, and workload '
                            'connection must be authenticated, authorized, and encrypted before session establishment.'
                        ).classes('article-p')

                        ui.label(
                            'In cloud-native and hybrid environments, static IP-based firewall rules collapse under ephemeral '
                            'containers and auto-scaling microservices. Modern Zero-Trust replaces IP allowlists with '
                            'cryptographic workload identities—such as SPIFFE/SPIRE short-lived X.509 SVID certificates—'
                            'paired with real-time Policy Decision Points (PDP) that evaluate device posture, TPM hardware '
                            'attestation, geolocation velocity, and behavioral risk scores on every single request.'
                        ).classes('article-p')

                        render_code_block(
                            'zero_trust_policy.rego',
                            'REGO // OPEN POLICY AGENT (OPA) PDP',
                            """package zero_trust.authz

default allow := false

# Allow workload-to-workload communication ONLY when all telemetry invariants hold
allow if {
    input.mtls.verified == true
    startswith(input.mtls.spiffe_id, "spiffe://aegis.prod/ns/payments/")
    input.device.tpm_attested == true
    input.device.os_patch_age_days <= 14
    input.telemetry.anomaly_score < 0.25
    is_least_privilege_action
}

is_least_privilege_action if {
    input.request.method == "POST"
    input.request.path == "/v2/ledger/commit"
    "ledger:write" in input.token.scopes
}"""
                        )

                        render_callout(
                            'DEFENSIVE IMPERATIVE // CHAPTER 03',
                            'Transition from flat VPN concentrators to Identity-Aware Proxies (IAP) and mutual TLS (mTLS) '
                            'service meshes. Enforce short-lived credentials (TTL < 15 minutes) so compromised tokens '
                            'expire before an adversary can pivot laterally.'
                        )

                    # ==========================================================
                    # CHAPTER 4: POST-QUANTUM CRYPTOGRAPHY (PQC)
                    # ==========================================================
                    with ui.element('article').props('id="chapter-4"').classes('cyber-card p-6 md:p-9 reveal-section w-full'):
                        ui.label('CHAPTER 04 // QUANTUM RESILIENCE').classes('chapter-tag')
                        ui.html('<h2 class="chapter-heading">Post-Quantum Cryptography: Defeating Harvest-Now, Decrypt-Later</h2>')

                        ui.label(
                            'Asymmetric public-key algorithms that underpin global digital trust—RSA, Elliptic Curve '
                            'Diffie-Hellman (ECDH), and ECDSA—rely on the computational intractability of integer '
                            'factorization and discrete logarithms. A Cryptographically Relevant Quantum Computer (CRQC) '
                            'executing Shor’s algorithm will solve these problems in polynomial time, shattering legacy '
                            'TLS handshakes, code-signing certificates, and VPN key exchanges.'
                        ).classes('article-p')

                        ui.label(
                            'The threat is already operational today through "Harvest-Now, Decrypt-Later" (HNDL) collection: '
                            'adversaries intercept and archive high-value encrypted intellectual property, diplomatic cables, '
                            'and health records now, awaiting quantum decryption maturity within the next decade. To counter '
                            'this, NIST has standardized lattice-based Post-Quantum Cryptography (PQC) primitives—specifically '
                            'ML-KEM (FIPS 203, formerly CRYSTALS-Kyber) for key encapsulation and ML-DSA (FIPS 204, formerly '
                            'CRYSTALS-Dilithium) for digital signatures.'
                        ).classes('article-p')

                        # PQC Comparison Table
                        columns = [
                            {'name': 'primitive', 'label': 'NIST Standard', 'field': 'primitive', 'align': 'left'},
                            {'name': 'family', 'label': 'Math Hardness', 'field': 'family', 'align': 'left'},
                            {'name': 'replaces', 'label': 'Replaces Legacy', 'field': 'replaces', 'align': 'left'},
                            {'name': 'deployment', 'label': 'Hybrid Strategy', 'field': 'deployment', 'align': 'left'},
                        ]
                        rows = [
                            {
                                'primitive': 'ML-KEM-768 (FIPS 203)',
                                'family': 'Module-Lattice (MLWE)',
                                'replaces': 'RSA-2048 / ECDH (P-256)',
                                'deployment': 'X25519MLKEM768 in TLS 1.3'
                            },
                            {
                                'primitive': 'ML-DSA-65 (FIPS 204)',
                                'family': 'Module-Lattice (Fiat-Shamir)',
                                'replaces': 'ECDSA / RSA-PSS Signatures',
                                'deployment': 'Composite X.509 PKI & Firmware'
                            },
                            {
                                'primitive': 'SLH-DSA (FIPS 205)',
                                'family': 'Stateless Hash-Based (SPHINCS+)',
                                'replaces': 'Long-Lived Root CA Keys',
                                'deployment': 'Conservative Backup Signature'
                            },
                        ]
                        ui.table(columns=columns, rows=rows, row_key='primitive').props('dark flat bordered').classes(
                            'w-full my-5 bg-[#040812] text-slate-200 font-mono-code text-xs'
                        )

                        render_code_block(
                            'pqc_crypto_agility.py',
                            'PYTHON // CRYPTOGRAPHIC AGILITY & HYBRID TLS CHECK',
                            """import ssl
import socket

def audit_tls_pqc_readiness(hostname: str, port: int = 443) -> dict:
    # Inspect negotiated TLS 1.3 cipher suite and key exchange group
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3

    with socket.create_connection((hostname, port), timeout=5) as sock:
        with ctx.wrap_socket(sock, server_hostname=hostname) as ssock:
            cipher_name, tls_ver, secret_bits = ssock.cipher()
            return {
                "target": hostname,
                "protocol": tls_ver,
                "symmetric_cipher": cipher_name,
                "symmetric_bits": secret_bits,  # AES-256 remains Grover-resistant
                "recommendation": "Enable X25519MLKEM768 hybrid key share on edge ADC"
            }"""
                        )

                        render_callout(
                            'DEFENSIVE IMPERATIVE // CHAPTER 04',
                            'Build a Cryptographic Bill of Materials (CBOM) across all applications, APIs, and hardware '
                            'security modules. Prioritize hybrid X25519+ML-KEM-768 deployment on external TLS endpoints '
                            'protecting data with multi-year confidentiality lifespans.'
                        )

                    # ==========================================================
                    # CHAPTER 5: INTERACTIVE CYBER READINESS ASSESSMENT WIDGET
                    # ==========================================================
                    with ui.element('section').props('id="assessment"').classes(
                        'cyber-card cyber-card-green p-6 md:p-9 reveal-section w-full'
                    ):
                        with ui.row().classes('items-center justify-between w-full mb-2'):
                            ui.label('INTERACTIVE DIAGNOSTIC // MODULE 05').classes('chapter-tag')
                            ui.badge('LIVE SCORING ENGINE', color='green').props('outline').classes('font-mono-code text-xs')

                        ui.html('<h2 class="chapter-heading">Enterprise Cyber-Defense Readiness Assessment</h2>')
                        ui.label(
                            'Evaluate your architecture against Zero-Trust, AI-phishing resistance, and Post-Quantum '
                            'cryptographic benchmarks. Answer all 4 diagnostic controls below to compute your resilience posture.'
                        ).classes('text-slate-300 text-sm mb-6')

                        quiz_questions = [
                            {
                                'q': '1. How do privileged administrators and employees authenticate to critical cloud & identity systems?',
                                'options': {
                                    0: 'Passwords + SMS or TOTP Authenticator Codes',
                                    15: 'Push-Notification MFA with Number Matching',
                                    25: 'Hardware-backed FIDO2 / WebAuthn Passkeys (Phishing-Resistant)'
                                }
                            },
                            {
                                'q': '2. How is east-west traffic between internal microservices and workloads authorized?',
                                'options': {
                                    0: 'Implicitly trusted once inside the corporate VPN / VPC subnet',
                                    15: 'Static IP-based security groups and long-lived API keys',
                                    25: 'Mutual TLS (mTLS) with short-lived SPIFFE identities & continuous policy checks'
                                }
                            },
                            {
                                'q': '3. What is your organization’s posture regarding Post-Quantum Cryptography (PQC)?',
                                'options': {
                                    0: 'No cryptographic inventory; relying exclusively on RSA-2048 / ECDH',
                                    15: 'Cryptographic Bill of Materials (CBOM) discovery underway',
                                    25: 'Hybrid X25519+ML-KEM-768 deployed on external TLS 1.3 gateways'
                                }
                            },
                            {
                                'q': '4. How are hypervisors and backup repositories protected against modern ransomware?',
                                'options': {
                                    0: 'Domain-joined ESXi hosts with online network-accessible backups',
                                    15: 'Segmented management VLANs with daily snapshot replication',
                                    25: 'Air-gapped immutable WORM storage + hardware MFA on hypervisor consoles'
                                }
                            }
                        ]

                        selections = {i: None for i in range(len(quiz_questions))}
                        result_container = ui.column().classes('w-full mt-6')

                        def compute_posture():
                            if any(v is None for v in selections.values()):
                                ui.notify('Complete all 4 architectural controls before running diagnostic.', color='warning')
                                return

                            total_score = sum(selections.values())
                            result_container.clear()

                            if total_score >= 85:
                                tier = 'TIER-1 // QUANTUM-READY ZERO-TRUST'
                                badge_color = '#00ff41'
                                summary = (
                                    'Your architecture demonstrates elite cryptographic resilience. Phishing-resistant '
                                    'authentication, workload identity, and quantum-safe key exchange neutralize modern '
                                    'automated intrusion vectors.'
                                )
                            elif total_score >= 50:
                                tier = 'TIER-2 // TRANSITIONAL HYBRID POSTURE'
                                badge_color = '#00f3ff'
                                summary = (
                                    'Foundational controls are active, but gaps remain in lateral-movement containment '
                                    'or Harvest-Now-Decrypt-Later cryptographic exposure. Prioritize FIDO2 enforcement '
                                    'and CBOM-driven hybrid PQC rollout.'
                                )
                            else:
                                tier = 'TIER-3 // HIGH PERIMETER EXPOSURE'
                                badge_color = '#ff2a6d'
                                summary = (
                                    'Critical vulnerability to AiTM session hijacking, rapid ransomware lateral movement, '
                                    'and future quantum decryption. Immediate migration away from implicit network trust '
                                    'and legacy MFA is required.'
                                )

                            with result_container:
                                with ui.element('div').classes(
                                    'p-5 rounded-xl bg-[#03060d] border w-full'
                                ).style(f'border-color: {badge_color};'):
                                    with ui.row().classes('items-center justify-between w-full mb-2'):
                                        ui.label(tier).classes('font-orbitron font-bold text-sm md:text-base').style(f'color: {badge_color};')
                                        ui.label(f'SCORE: {total_score} / 100').classes('font-mono-code font-bold text-lg text-white')

                                    ui.linear_progress(value=total_score / 100.0, show_value=False).props(
                                        f'size=10px color={"positive" if total_score >= 85 else ("info" if total_score >= 50 else "negative")}'
                                    ).classes('my-3 rounded')

                                    ui.label(summary).classes('text-sm text-slate-300 leading-relaxed')

                        for idx, item in enumerate(quiz_questions):
                            with ui.element('div').classes('p-4 rounded-xl bg-[#040812]/90 border border-cyan-500/20 mb-4 w-full'):
                                ui.label(item['q']).classes('font-semibold text-sm text-white mb-2')
                                ui.radio(
                                    options=item['options'],
                                    on_change=lambda e, q_idx=idx: selections.update({q_idx: e.value})
                                ).props('dark color=cyan').classes('text-xs sm:text-sm text-slate-300')

                        ui.button(
                            'EXECUTE READINESS DIAGNOSTIC',
                            icon='radar',
                            on_click=compute_posture
                        ).props('unelevated').classes(
                            'font-orbitron font-bold tracking-wider text-xs px-6 py-3 rounded-lg '
                            'bg-gradient-to-r from-cyan-500 to-emerald-400 text-slate-950 hover:opacity-95'
                        )

# ==============================================================================
# 5. APPLICATION ENTRYPOINT
# ==============================================================================

import os

if __name__ in {'__main__', '__mp_main__'}:
    ui.run(
        title='AEGIS // Modern Cybersecurity & Zero-Trust Intel',
        dark=True,
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 8080)),
        reload=False,
        show=False
    )