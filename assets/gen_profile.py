"""Generate a FreeHand-inspired lab-notebook SVG for the GitHub profile README.

Self-contained: embeds subsetted Caveat & Newsreader WOFF2 fonts as data URIs
so GitHub's camo proxy renders the exact typography without external requests.
"""

from __future__ import annotations

import base64
import re
import urllib.parse
import urllib.request
from pathlib import Path

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
)


def fetch_subset_font_data_uri(family: str, weights: str, text: str) -> str:
    """Fetch a Google Fonts WOFF2 subsetted to `text` and return a data URI."""
    unique_chars = "".join(sorted(set(text)))
    params = urllib.parse.urlencode(
        {"family": f"{family}:{weights}", "text": unique_chars}
    )
    css_url = f"https://fonts.googleapis.com/css2?{params}"
    req = urllib.request.Request(css_url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        css = resp.read().decode("utf-8")

    # Find first woff2 URL (subsetted Google Fonts use /l/font?kit=... format('woff2'))
    match = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)\s*format\('woff2'\)", css)
    if not match:
        raise RuntimeError(f"Could not find woff2 URL for {family} in:\n{css}")
    woff2_url = match.group(1)

    req2 = urllib.request.Request(woff2_url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req2, timeout=20) as resp2:
        font_bytes = resp2.read()

    b64 = base64.b64encode(font_bytes).decode("ascii")
    return f"data:font/woff2;base64,{b64}"


def build_svg() -> str:
    # Collect all text rendered in Caveat and Newsreader for minimal font subsets
    caveat_text = (
        "internet-zero"
        "Shipping Agentic Systems"
        "Akshay Reddy — agentic systems, LLM infra, and pre-deploy evals"
        "What I build"
        "agentic systems"
        "pre-deploy evals"
        "llm infra & graphs"
        "Impact, measured"
        "Accuracy"
        "Response Time"
        "Knowledge Graph"
        "+16 pts"
        "8× faster"
        "7.5× @ 99%"
        "Patents, honors & education"
        "Build agents that measure before they ship."
    )
    newsreader_text = (
        "Bangalore · Senior Staff AI Engineer @ ServiceNow"
        "20+ production agents"
        "80% → 96%+ accuracy lift"
        "<30 s down from 3–5 min"
        "150 ms TensorRT inference"
        "20+ production agents built for real workflows, tool use, and autonomous execution."
        "500+ eval cases gating every release — pushing accuracy from 80% to 96%+."
        "150 ms TensorRT inference and a 4k → 30k asset knowledge graph at 99%."
        "Before After (production)"
        "80% 96%+ 3–5 min <30 s 4k 30k"
        "Category Highlights Details"
        "AI Patents 3 filed agent-construction · data-products · payment-prediction-ml"
        "Honors 3 awards Mistral AI Hackathon 1st · TotalEnergies Scholar €32k · EU Blue Horizon 2020"
        "Education MSc & B.E. MSc Data Science, École Polytechnique (Paris) · B.E., National Institute of Engineering"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,·—–→%+<>€@/()&-:"
    )

    caveat_700 = fetch_subset_font_data_uri("Caveat", "wght@700", caveat_text)
    caveat_500 = fetch_subset_font_data_uri("Caveat", "wght@500", caveat_text)
    news_400 = fetch_subset_font_data_uri("Newsreader", "opsz,wght@6..72,400", newsreader_text)
    news_600 = fetch_subset_font_data_uri("Newsreader", "opsz,wght@6..72,600", newsreader_text)

    W, H = 960, 1280

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Akshay Reddy (internet-zero) — Senior Staff AI Engineer at ServiceNow. Agentic systems, LLM infra, and evals.">
  <defs>
    <style>
      @font-face {{
        font-family: 'Caveat';
        font-style: normal;
        font-weight: 500;
        src: url({caveat_500}) format('woff2');
      }}
      @font-face {{
        font-family: 'Caveat';
        font-style: normal;
        font-weight: 700;
        src: url({caveat_700}) format('woff2');
      }}
      @font-face {{
        font-family: 'Newsreader';
        font-style: normal;
        font-weight: 400;
        src: url({news_400}) format('woff2');
      }}
      @font-face {{
        font-family: 'Newsreader';
        font-style: normal;
        font-weight: 600;
        src: url({news_600}) format('woff2');
      }}
      .hand {{ font-family: 'Caveat', 'Bradley Hand', 'Comic Sans MS', cursive; }}
      .ui {{ font-family: 'Newsreader', 'Iowan Old Style', Georgia, serif; }}
      .mono {{ font-family: ui-monospace, 'SF Mono', Menlo, Consolas, monospace; }}
      .ink {{ fill: #25282e; }}
      .muted {{ fill: #636872; }}
      .fh {{ fill: #d92a5e; }}
      .accent {{ fill: #e5383f; }}
    </style>

    <!-- FreeHand squared lab-notebook grid (26x26px) -->
    <pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse">
      <path d="M 26 0 L 0 0 0 26" fill="none" stroke="#e3ebf6" stroke-width="1"/>
    </pattern>

    <!-- FreeHand spectrum gradient -->
    <linearGradient id="spectrum" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ff8a2a"/>
      <stop offset="22%" stop-color="#ff4a4a"/>
      <stop offset="42%" stop-color="#ff4d8d"/>
      <stop offset="58%" stop-color="#d43dd0"/>
      <stop offset="76%" stop-color="#7a4dff"/>
      <stop offset="100%" stop-color="#3a78ff"/>
    </linearGradient>

    <linearGradient id="underline-grad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffc42e"/>
      <stop offset="20%" stop-color="#ff8a2a"/>
      <stop offset="45%" stop-color="#ff4d8d"/>
      <stop offset="70%" stop-color="#7a4dff"/>
      <stop offset="100%" stop-color="#22c3f3"/>
    </linearGradient>

    <!-- FreeHand diagonal hatch pattern for "Before" bars -->
    <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
      <rect width="6" height="6" fill="#ffffff"/>
      <line x1="0" y1="0" x2="0" y2="6" stroke="#8b919b" stroke-width="2"/>
    </pattern>

    <!-- FreeHand pencil-wobble displacement filter -->
    <filter id="rough" x="-8%" y="-8%" width="116%" height="116%">
      <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="7" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.8"/>
    </filter>

    <clipPath id="page-clip">
      <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14"/>
    </clipPath>
  </defs>

  <!-- White lab-notebook paper + blue squared grid -->
  <g clip-path="url(#page-clip)">
    <rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#grid)"/>
  </g>
  <!-- Crisp border so white paper frames cleanly on both GitHub Light and Dark themes -->
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="none" stroke="#d5d9df" stroke-width="1.5"/>

  <!-- ═══ TOP BAR ═══ -->
  <g transform="translate(52, 54)">
    <text x="0" y="0" class="hand" font-size="30" font-weight="700" fill="url(#spectrum)">internet-zero</text>
    <path d="M 0 7 Q 60 2 122 6" fill="none" stroke="url(#underline-grad)" stroke-width="3.5" stroke-linecap="round"/>
    <text x="{W - 104}" y="-4" text-anchor="end" class="ui muted" font-size="15">Bangalore · Senior Staff AI Engineer @ ServiceNow</text>
  </g>

  <!-- ═══ HERO ═══ -->
  <g transform="translate({W // 2}, 168)">
    <!-- Slightly tilted handwritten title, FreeHand style -->
    <g transform="rotate(-1.8)">
      <text x="108" y="0" text-anchor="end" class="hand ink" font-size="78" font-weight="700">Shipping Agentic</text>
      <text x="132" y="0" text-anchor="start" class="hand accent" font-size="78" font-weight="700">Systems</text>
      <!-- Hand-drawn red rough ellipse circling "Systems" -->
      <ellipse cx="238" cy="-20" rx="124" ry="44" fill="none" stroke="#e5383f" stroke-width="3.4" filter="url(#rough)"/>
    </g>

    <!-- Subtitle -->
    <text x="0" y="56" text-anchor="middle" class="hand muted" font-size="30" font-weight="500">Akshay Reddy — agentic systems, LLM infra, and pre-deploy evals</text>

    <!-- Signature FreeHand spectrum brush stroke -->
    <path d="M -150 80 Q 0 73 150 81" fill="none" stroke="url(#underline-grad)" stroke-width="5.5" stroke-linecap="round"/>
  </g>

  <!-- ═══ MARGIN METRICS STRIP (FreeHand .margin) ═══ -->
  <g transform="translate(0, 326)">
    <g transform="translate(150, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="40" font-weight="600">20+</text>
      <text x="0" y="25" class="ui muted" font-size="14.5">production agents</text>
    </g>
    <g transform="translate(370, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="40" font-weight="600">80% → 96%+</text>
      <text x="0" y="25" class="ui muted" font-size="14.5">accuracy lift</text>
    </g>
    <g transform="translate(612, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="40" font-weight="600">&lt;30 s</text>
      <text x="0" y="25" class="ui muted" font-size="14.5">down from 3–5 min</text>
    </g>
    <g transform="translate(812, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="40" font-weight="600">150 ms</text>
      <text x="0" y="25" class="ui muted" font-size="14.5">TensorRT inference</text>
    </g>
  </g>

  <!-- ═══ SECTION 1: WHAT I BUILD (FreeHand .notes) ═══ -->
  <g transform="translate({W // 2}, 422)">
    <!-- Yellow highlighter stripe behind heading -->
    <rect x="-106" y="-12" width="212" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="40" font-weight="700">What I build</text>
  </g>

  <g transform="translate(0, 476)">
    <!-- Column 1 -->
    <g transform="translate(178, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="30" font-weight="700">agentic systems</text>
      <text x="0" y="26" class="ui ink" font-size="15">20+ production agents built for</text>
      <text x="0" y="48" class="ui ink" font-size="15">real workflows, tool use, and</text>
      <text x="0" y="70" class="ui ink" font-size="15">autonomous execution.</text>
    </g>
    <!-- Column 2 -->
    <g transform="translate(480, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="30" font-weight="700">pre-deploy evals</text>
      <text x="0" y="26" class="ui ink" font-size="15">500+ eval cases gating every</text>
      <text x="0" y="48" class="ui ink" font-size="15">release — pushing accuracy</text>
      <text x="0" y="70" class="ui ink" font-size="15">from 80% to 96%+.</text>
    </g>
    <!-- Column 3 -->
    <g transform="translate(782, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="30" font-weight="700">llm infra &amp; graphs</text>
      <text x="0" y="26" class="ui ink" font-size="15">150 ms TensorRT inference and</text>
      <text x="0" y="48" class="ui ink" font-size="15">a 4k → 30k asset knowledge</text>
      <text x="0" y="70" class="ui ink" font-size="15">graph at 99%.</text>
    </g>
  </g>

  <!-- ═══ SECTION 2: IMPACT, MEASURED (FreeHand wobbly bar charts) ═══ -->
  <g transform="translate({W // 2}, 626)">
    <rect x="-136" y="-12" width="272" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="40" font-weight="700">Impact, measured</text>
  </g>

  <!-- Legend -->
  <g transform="translate({W // 2 - 122}, 658)">
    <rect x="0" y="-11" width="13" height="13" fill="url(#hatch)" stroke="#25282e" stroke-width="1.4"/>
    <text x="20" y="0" class="ui muted" font-size="14">Before</text>
    <rect x="88" y="-11" width="13" height="13" fill="#f8436f" stroke="#25282e" stroke-width="1.4"/>
    <text x="108" y="0" class="ui muted" font-size="14">After (production)</text>
  </g>

  <!-- 3 Hand-Drawn Bar Charts (baseline y=858, max bar height=140) -->
  <g transform="translate(0, 686)">
    <!-- Chart 1: Accuracy -->
    <g transform="translate(92, 0)">
      <text x="100" y="18" text-anchor="middle" class="hand ink" font-size="26" font-weight="700">Accuracy</text>
      <text x="142" y="44" text-anchor="middle" class="hand fh" font-size="22" font-weight="700">+16 pts</text>
      <!-- Before bar: 80% -> height 106 -->
      <rect x="34" y="84" width="48" height="106" fill="url(#hatch)" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="58" y="76" text-anchor="middle" class="ui muted" font-size="13.5">80%</text>
      <!-- After bar: 96%+ -> height 130 -->
      <rect x="118" y="60" width="48" height="130" fill="#f8436f" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="142" y="102" text-anchor="middle" class="ui" font-size="14" font-weight="600" fill="#ffffff">96%+</text>
      <!-- Hand-drawn x-axis -->
      <line x1="12" y1="190" x2="188" y2="190" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="58" y="210" text-anchor="middle" class="ui muted" font-size="13">before</text>
      <text x="142" y="210" text-anchor="middle" class="ui ink" font-size="13" font-weight="600">now</text>
    </g>

    <!-- Chart 2: Response Time (lower is better) -->
    <g transform="translate(380, 0)">
      <text x="100" y="18" text-anchor="middle" class="hand ink" font-size="26" font-weight="700">Response Time</text>
      <text x="142" y="128" text-anchor="middle" class="hand fh" font-size="22" font-weight="700">8× faster</text>
      <!-- Before bar: 3-5 min -> height 130 -->
      <rect x="34" y="60" width="48" height="130" fill="url(#hatch)" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="58" y="51" text-anchor="middle" class="ui muted" font-size="13.5">3–5 min</text>
      <!-- After bar: <30 s -> height 24 -->
      <rect x="118" y="166" width="48" height="24" fill="#f8436f" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="142" y="157" text-anchor="middle" class="ui ink" font-size="13.5" font-weight="600">&lt;30 s</text>
      <!-- Hand-drawn x-axis -->
      <line x1="12" y1="190" x2="188" y2="190" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="58" y="210" text-anchor="middle" class="ui muted" font-size="13">before</text>
      <text x="142" y="210" text-anchor="middle" class="ui ink" font-size="13" font-weight="600">now</text>
    </g>

    <!-- Chart 3: Knowledge Graph -->
    <g transform="translate(668, 0)">
      <text x="100" y="18" text-anchor="middle" class="hand ink" font-size="26" font-weight="700">Knowledge Graph</text>
      <text x="142" y="44" text-anchor="middle" class="hand fh" font-size="22" font-weight="700">7.5× @ 99%</text>
      <!-- Before bar: 4k -> height 22 -->
      <rect x="34" y="168" width="48" height="22" fill="url(#hatch)" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="58" y="159" text-anchor="middle" class="ui muted" font-size="13.5">4k</text>
      <!-- After bar: 30k -> height 130 -->
      <rect x="118" y="60" width="48" height="130" fill="#f8436f" stroke="#25282e" stroke-width="1.8" filter="url(#rough)"/>
      <text x="142" y="102" text-anchor="middle" class="ui" font-size="14" font-weight="600" fill="#ffffff">30k</text>
      <!-- Hand-drawn x-axis -->
      <line x1="12" y1="190" x2="188" y2="190" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="58" y="210" text-anchor="middle" class="ui muted" font-size="13">before</text>
      <text x="142" y="210" text-anchor="middle" class="ui ink" font-size="13" font-weight="600">now</text>
    </g>
  </g>

  <!-- ═══ SECTION 3: PATENTS, HONORS & EDUCATION (FreeHand academic table) ═══ -->
  <g transform="translate({W // 2}, 968)">
    <rect x="-206" y="-12" width="412" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="40" font-weight="700">Patents, honors &amp; education</text>
  </g>

  <g transform="translate(52, 1002)">
    <!-- Solid white paper strip behind table for crisp readability (matches FreeHand table background) -->
    <rect x="0" y="0" width="856" height="162" fill="#ffffff"/>

    <!-- Header rules -->
    <line x1="0" y1="0" x2="856" y2="0" stroke="#25282e" stroke-width="1.6"/>
    <text x="8" y="24" class="ui muted" font-size="13.5">Category</text>
    <text x="132" y="24" class="ui muted" font-size="13.5">Summary</text>
    <text x="242" y="24" class="ui muted" font-size="13.5">Details</text>
    <line x1="0" y1="36" x2="856" y2="36" stroke="#25282e" stroke-width="1.6"/>

    <!-- Row 1: Patents -->
    <text x="8" y="64" class="ui ink" font-size="15" font-weight="600">AI Patents</text>
    <text x="132" y="64" class="ui fh" font-size="15" font-weight="600">3 filed</text>
    <text x="242" y="64" class="mono ink" font-size="13">agent-construction  ·  data-products  ·  payment-prediction-ml</text>

    <line x1="0" y1="78" x2="856" y2="78" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 2: Honors -->
    <text x="8" y="106" class="ui ink" font-size="15" font-weight="600">Honors</text>
    <text x="132" y="106" class="ui fh" font-size="15" font-weight="600">3 awards</text>
    <text x="242" y="106" class="ui ink" font-size="14.5">Mistral AI Hackathon <tspan class="fh" font-weight="600">1st</tspan>  ·  TotalEnergies Scholar <tspan class="fh" font-weight="600">€32k</tspan>  ·  EU Blue Horizon <tspan class="fh" font-weight="600">2020</tspan></text>

    <line x1="0" y1="120" x2="856" y2="120" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 3: Education -->
    <text x="8" y="148" class="ui ink" font-size="15" font-weight="600">Education</text>
    <text x="132" y="148" class="ui muted" font-size="15">MSc &amp; B.E.</text>
    <text x="242" y="148" class="ui ink" font-size="14.5">MSc Data Science, <tspan font-weight="600">École Polytechnique</tspan> (Paris)  ·  B.E., National Institute of Engineering</text>

    <line x1="0" y1="162" x2="856" y2="162" stroke="#25282e" stroke-width="1.6"/>
  </g>

  <!-- ═══ CLOSING NOTE (FreeHand .closing) ═══ -->
  <g transform="translate({W // 2}, 1228) rotate(-0.8)">
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">
      Build agents that <tspan class="accent">measure</tspan> before they <tspan class="fh">ship</tspan>.
    </text>
  </g>
</svg>
"""
    return svg


if __name__ == "__main__":
    out = Path(__file__).parent / "profile.svg"
    svg_xml = build_svg()
    out.write_text(svg_xml, encoding="utf-8")
    print(f"wrote {out} ({len(svg_xml):,} bytes)")
