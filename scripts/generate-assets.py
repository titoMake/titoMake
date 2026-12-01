#!/usr/bin/env python3
"""
GitHub Profile Asset Generator
Generates all SVG assets for the titoMake GitHub profile README.
Terminal aesthetic — premium, minimal, technical.
"""

import os
from pathlib import Path

ASSETS_DIR = Path(__file__).parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Design tokens
DARK = {
    "bg": "#0d1117",
    "surface": "#161b22",
    "accent": "#6ee7a0",
    "accent_dim": "#3fb950",
    "text": "#e6edf3",
    "text_sec": "#8b949e",
    "border": "#30363d",
    "red": "#f85149",
    "yellow": "#d29922",
    "blue": "#58a6ff",
    "purple": "#bc8cff",
}

LIGHT = {
    "bg": "#ffffff",
    "surface": "#f6f8fa",
    "accent": "#1a7f37",
    "accent_dim": "#2da44e",
    "text": "#1f2328",
    "text_sec": "#656d76",
    "border": "#d0d7de",
    "red": "#cf222e",
    "yellow": "#9a6700",
    "blue": "#0969da",
    "purple": "#8250df",
}

FONT = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', 'SF Mono', 'Consolas', monospace"

def esc(text):
    """Escape XML special characters."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def terminal_header(c, suffix):
    """Terminal window header SVG with prompt and cursor."""
    W, H = 800, 180
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    
    # Background
    parts.append(f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Title bar
    parts.append(f'<rect x="0" y="0" width="{W}" height="36" rx="8" fill="{c["bg"]}"/>')
    parts.append(f'<rect x="0" y="28" width="{W}" height="8" fill="{c["bg"]}"/>')
    parts.append(f'<line x1="0" y1="36" x2="{W}" y2="36" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Traffic lights
    parts.append(f'<circle cx="16" cy="18" r="5" fill="{c["red"]}" opacity="0.7"/>')
    parts.append(f'<circle cx="32" cy="18" r="5" fill="{c["yellow"]}" opacity="0.7"/>')
    parts.append(f'<circle cx="48" cy="18" r="5" fill="{c["accent"]}" opacity="0.7"/>')
    
    # Title text
    parts.append(f'<text x="{W//2}" y="23" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{c["text_sec"]}">titoMake@github: ~</text>')
    
    # Content
    y = 64
    lh = 22
    
    # Prompt line 1
    parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y}" font-family="{FONT}" font-size="14" fill="{c["text"]}">whoami</text>')
    
    # Output: username
    y += lh
    parts.append(f'<text x="48" y="{y}" font-family="{FONT}" font-size="15" font-weight="bold" fill="{c["accent"]}">titoMake</text>')
    
    # Output: description
    y += lh
    parts.append(f'<text x="48" y="{y}" font-family="{FONT}" font-size="13" fill="{c["text_sec"]}">Developer &amp; IT Engineer — FSU Jena</text>')
    
    y += lh + 4
    
    # Prompt line 2
    parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y}" font-family="{FONT}" font-size="14" fill="{c["text"]}">cat about.json</text>')
    
    y += lh + 2
    
    # Cursor (blinking)
    parts.append(f'<rect x="24" y="{y-12}" width="10" height="16" rx="2" fill="{c["accent"]}" opacity="0.8">')
    parts.append(f'<animate attributeName="opacity" values="0.8;0.1;0.8" dur="1.2s" repeatCount="indefinite"/>')
    parts.append('</rect>')
    
    parts.append('</svg>')
    return '\n'.join(parts)

def neofetch_about(c, suffix):
    """Neofetch-inspired about section SVG."""
    W, H = 800, 300
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    
    # Background
    parts.append(f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Prompt
    y0 = 28
    parts.append(f'<text x="24" y="{y0}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y0}" font-family="{FONT}" font-size="14" fill="{c["text"]}">neofetch</text>')
    
    # ASCII logo (left side) — terminal monogram
    logo_x = 28
    logo_y = y0 + 28
    logo_lines = [
        "  ___  _  _  _  ",
        " |_ _|| \\| || | ",
        "  | | | .' || | ",
        " |___||_|\\_||_| ",
    ]
    for i, line in enumerate(logo_lines):
        parts.append(f'<text x="{logo_x}" y="{logo_y + i*18}" font-family="{FONT}" font-size="16" font-weight="bold" fill="{c["accent"]}">{esc(line)}</text>')
    
    # Subtle separator
    sep_x = 200
    parts.append(f'<line x1="{sep_x}" y1="{logo_y - 8}" x2="{sep_x}" y2="{logo_y + 80}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Info (right side)
    info_x = sep_x + 20
    info_y = logo_y
    lh = 20
    
    info = [
        ("user",     "titoMake"),
        ("focus",    "Platform Eng · AI Infra · 3D"),
        ("langs",    "TS · Python · C · C++ · C# · Rust"),
        ("frameworks", "Next.js · React · Three.js · FastAPI"),
        ("infra",    "Docker · k3s · nginx · Tailscale"),
        ("ai/ml",    "llama.cpp · LiteLLM · MCP · bge-m3"),
        ("cad",      "SolidCraft · OrcaSlicer · STEP/STL"),
        ("location", "Jena, Germany"),
    ]
    
    for i, (key, val) in enumerate(info):
        y = info_y + i * lh
        parts.append(f'<text x="{info_x}" y="{y}" font-family="{FONT}" font-size="13" fill="{c["text_sec"]}">{key}:</text>')
        parts.append(f'<text x="{info_x + 90}" y="{y}" font-family="{FONT}" font-size="13" fill="{c["text"]}">{esc(val)}</text>')
    
    # Bottom prompt with cursor
    by = info_y + len(info) * lh + 16
    parts.append(f'<text x="24" y="{by}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<rect x="42" y="{by-12}" width="10" height="16" rx="2" fill="{c["accent"]}" opacity="0.8">')
    parts.append(f'<animate attributeName="opacity" values="0.8;0.1;0.8" dur="1.2s" repeatCount="indefinite" begin="0.6s"/>')
    parts.append('</rect>')
    
    parts.append('</svg>')
    return '\n'.join(parts)

def tech_stack(c, suffix):
    """Tech stack as terminal config output."""
    W, H = 800, 400
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    
    # Background
    parts.append(f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Prompt
    y = 28
    parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y}" font-family="{FONT}" font-size="14" fill="{c["text"]}">cat stack.config</text>')
    
    y += 28
    
    # Categories
    categories = [
        ("[languages]",    ["TypeScript", "Python", "C", "C++", "C#", "Rust", "PHP", "Bash"]),
        ("[frontend]",     ["React 19", "Next.js 16", "Three.js", "R3F", "WebGL/GLSL", "CSS/SCSS"]),
        ("[backend]",       ["Node.js", "FastAPI", "GraphQL", "MCP Protocol"]),
        ("[infrastructure]", ["Docker", "Kubernetes (k3s)", "nginx", "Cloudflare", "launchd"]),
        ("[networking]",    ["Tailscale", "WireGuard", "WebSocket", "Reverse Proxies"]),
        ("[ai/ml]",         ["llama.cpp", "LiteLLM", "sentence-transformers", "bge-m3"]),
        ("[databases]",     ["PostgreSQL", "MariaDB", "SQLite", "Meilisearch"]),
        ("[3d/cad]",        ["SolidCraft", "OrcaSlicer", "STEP/STL", "GLSL Shaders"]),
    ]
    
    for cat_name, items in categories:
        parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="13" font-weight="bold" fill="{c["accent"]}">{cat_name}</text>')
        y += 20
        items_str = "  " + " · ".join(items)
        parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="12" fill="{c["text"]}">{esc(items_str)}</text>')
        y += 22
    
    # Cursor
    parts.append(f'<rect x="24" y="{y-12}" width="10" height="16" rx="2" fill="{c["accent"]}" opacity="0.8">')
    parts.append(f'<animate attributeName="opacity" values="0.8;0.1;0.8" dur="1.2s" repeatCount="indefinite" begin="0.3s"/>')
    parts.append('</rect>')
    
    parts.append('</svg>')
    return '\n'.join(parts)

def projects_tree(c, suffix):
    """Featured projects as terminal tree output."""
    W, H = 800, 300
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    
    # Background
    parts.append(f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Prompt
    y = 28
    parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y}" font-family="{FONT}" font-size="14" fill="{c["text"]}">tree ./projects --depth=1</text>')
    
    y += 28
    
    tree_lines = [
        ("projects/", c["accent"], True),
        ("├── fsu-connect", c["text"], True),
        ("│   University platform — Moodle, WordPress, Opencast, Tobira, GraphQL, k3s", c["text_sec"], False),
        ("├── exchange-mcp", c["text"], True),
        ("│   MCP server — Exchange/Outlook, 12 tools, EWS, IMAP, launchd", c["text_sec"], False),
        ("├── mercury-remote", c["text"], True),
        ("│   WebSocket relay — Cloudflare Tunnel, P2P, multi-platform", c["text_sec"], False),
        ("├── tito-portfolio", c["text"], True),
        ("│   Next.js 16 — React 19, Three.js, 65k GPU shader particles", c["text_sec"], False),
        ("└── 3d-models", c["text"], True),
        ("    Parametric CAD — SolidCraft, drone frames, fan adapters", c["text_sec"], False),
    ]
    
    for line, color, bold in tree_lines:
        weight = "bold" if bold else "normal"
        parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="12" font-weight="{weight}" fill="{color}">{esc(line)}</text>')
        y += 18
    
    parts.append('</svg>')
    return '\n'.join(parts)

def metrics_card(c, suffix):
    """Developer metrics as terminal stats output."""
    W, H = 800, 150
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    
    # Background
    parts.append(f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1"/>')
    
    # Prompt
    y = 28
    parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="14" fill="{c["accent"]}">❯</text>')
    parts.append(f'<text x="42" y="{y}" font-family="{FONT}" font-size="14" fill="{c["text"]}">git log --oneline --stat | head</text>')
    
    y += 28
    
    stats = [
        ("repositories", "1 public + private repos"),
        ("contributions", "growing..."),
        ("infra", "13+ Docker containers"),
        ("services", "26+ launchd daemons"),
        ("gpu", "RTX 4090 inference server"),
    ]
    
    for key, val in stats:
        parts.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="12" fill="{c["text_sec"]}">{key}:</text>')
        parts.append(f'<text x="130" y="{y}" font-family="{FONT}" font-size="12" fill="{c["text"]}">{esc(val)}</text>')
        y += 18
    
    parts.append('</svg>')
    return '\n'.join(parts)

def footer(c, suffix):
    """Minimal footer with social links."""
    W, H = 60
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">')
    parts.append('</svg>')
    return '\n'.join(parts)

# Generate all assets
generators = {
    "header": terminal_header,
    "about": neofetch_about,
    "techstack": tech_stack,
    "projects": projects_tree,
    "metrics": metrics_card,
}

for name, gen in generators.items():
    for colors, suffix in [(DARK, "dark"), (LIGHT, "light")]:
        svg = gen(colors, suffix)
        path = ASSETS_DIR / f"{name}-{suffix}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"Generated: {path}")

print("\nDone. All SVG assets generated.")
