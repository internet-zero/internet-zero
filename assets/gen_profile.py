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
    caveat_text = (
        "internet-zero"
        "Agentic Systems at Scale"
        "Akshay Reddy — Senior Staff AI Engineer @ ServiceNow · ex-Asato AI · ex-CNRS Paris"
        "Architecture & ownership"
        "Agent Orchestrator v2 — end-to-end multi-turn runtime"
        "ingress, sse & voice"
        "execution & agent loop"
        "state, routing & ops"
        "Production impact, measured"
        "Voice Ack Latency"
        "Agent Accuracy"
        "Response Time"
        "TensorRT Speed"
        "−48%"
        "+16 pts"
        "8× faster"
        "3.2× tput"
        "Career arc"
        "Patents, honors & education"
        "Design the runtime, measure the evals, ship at scale."
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,·—–−→%+<>€@/()&-×"
    )
    newsreader_text = (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        "0123456789.,·—–−→%+<>€@/()&-×:Éé'\"!?"
    )

    caveat_700 = fetch_subset_font_data_uri("Caveat", "wght@700", caveat_text)
    caveat_500 = fetch_subset_font_data_uri("Caveat", "wght@500", caveat_text)
    news_400 = fetch_subset_font_data_uri(
        "Newsreader", "opsz,wght@6..72,400", newsreader_text
    )
    news_600 = fetch_subset_font_data_uri(
        "Newsreader", "opsz,wght@6..72,600", newsreader_text
    )

    W, H = 960, 1700

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Akshay Reddy (internet-zero) — Senior Staff AI Software Engineer at ServiceNow, ex-Asato AI, ex-CNRS Paris. Agentic systems, real-time voice, LLM infra, evals, and 3 AI patents.">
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

    <!-- FreeHand diagonal hatch pattern for baseline bars -->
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
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="none" stroke="#d5d9df" stroke-width="1.5"/>

  <!-- ═══ TOP BAR ═══ -->
  <g transform="translate(52, 52)">
    <text x="0" y="0" class="hand" font-size="30" font-weight="700" fill="url(#spectrum)">internet-zero</text>
    <path d="M 0 7 Q 60 2 122 6" fill="none" stroke="url(#underline-grad)" stroke-width="3.5" stroke-linecap="round"/>
    <text x="{W - 104}" y="-4" text-anchor="end" class="ui muted" font-size="14.5">Bangalore · 8+ yrs AI Systems · Paris → India</text>
  </g>

  <!-- ═══ HERO ═══ -->
  <g transform="translate({W // 2}, 162)">
    <g transform="rotate(-1.6)">
      <text x="150" y="0" text-anchor="end" class="hand ink" font-size="80" font-weight="700">Agentic Systems at</text>
      <text x="174" y="0" text-anchor="start" class="hand accent" font-size="80" font-weight="700">Scale</text>
      <ellipse cx="246" cy="-22" rx="92" ry="42" fill="none" stroke="#e5383f" stroke-width="3.4" filter="url(#rough)"/>
    </g>

    <text x="0" y="54" text-anchor="middle" class="hand muted" font-size="28" font-weight="500">Akshay Reddy — Senior Staff AI Engineer @ ServiceNow · ex-Asato AI · ex-CNRS Paris</text>

    <path d="M -165 78 Q 0 71 165 79" fill="none" stroke="url(#underline-grad)" stroke-width="5.5" stroke-linecap="round"/>
  </g>

  <!-- ═══ HEADLINE METRICS STRIP (FreeHand .margin) ═══ -->
  <g transform="translate(0, 314)">
    <g transform="translate(116, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="34" font-weight="600">&lt;500 ms</text>
      <text x="0" y="23" class="ui muted" font-size="13.5">voice first-audio</text>
    </g>
    <g transform="translate(292, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="34" font-weight="600">20+</text>
      <text x="0" y="23" class="ui muted" font-size="13.5">prod agents · led 5 eng</text>
    </g>
    <g transform="translate(494, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="34" font-weight="600">80% → 96%+</text>
      <text x="0" y="23" class="ui muted" font-size="13.5">accuracy · 500+ evals</text>
    </g>
    <g transform="translate(698, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="34" font-weight="600">3.2×</text>
      <text x="0" y="23" class="ui muted" font-size="13.5">TensorRT · 150 ms</text>
    </g>
    <g transform="translate(852, 0)" text-anchor="middle">
      <text x="0" y="0" class="ui ink" font-size="34" font-weight="600">3</text>
      <text x="0" y="23" class="ui muted" font-size="13.5">AI patents filed</text>
    </g>
  </g>

  <!-- ═══ SECTION 1: ARCHITECTURE & OWNERSHIP — AGENT ORCHESTRATOR V2 END-TO-END ═══ -->
  <g transform="translate({W // 2}, 406)">
    <rect x="-182" y="-12" width="364" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">Architecture &amp; ownership</text>
    <text x="0" y="28" text-anchor="middle" class="hand muted" font-size="24" font-weight="500">Agent Orchestrator v2 — end-to-end multi-turn runtime</text>
  </g>

  <!-- Hand-drawn 5-layer end-to-end request flow diagram (FreeHand notebook sketch) -->
  <g transform="translate(52, 456)">
    <!-- Box 1: REST / SSE -->
    <rect x="0" y="0" width="144" height="60" rx="8" fill="#ffffff" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
    <text x="72" y="26" text-anchor="middle" class="hand ink" font-size="21" font-weight="700">REST / SSE</text>
    <text x="72" y="46" text-anchor="middle" class="ui muted" font-size="11.5">turn ingress</text>
    <path d="M 148 30 L 172 30 M 165 24 L 172 30 L 165 36" fill="none" stroke="#d92a5e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/>

    <!-- Box 2: Voice Queue -->
    <rect x="178" y="0" width="144" height="60" rx="8" fill="#ffffff" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
    <text x="250" y="26" text-anchor="middle" class="hand fh" font-size="21" font-weight="700">Voice Queue</text>
    <text x="250" y="46" text-anchor="middle" class="ui muted" font-size="11.5">&lt;500 ms · acks</text>
    <path d="M 326 30 L 350 30 M 343 24 L 350 30 L 343 36" fill="none" stroke="#d92a5e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/>

    <!-- Box 3: Agent Loop -->
    <rect x="356" y="0" width="144" height="60" rx="8" fill="#fff5f7" stroke="#d92a5e" stroke-width="2.2" filter="url(#rough)"/>
    <text x="428" y="26" text-anchor="middle" class="hand fh" font-size="21" font-weight="700">Agent Loop</text>
    <text x="428" y="46" text-anchor="middle" class="ui muted" font-size="11.5">AgentSpec · MCP</text>
    <path d="M 504 30 L 528 30 M 521 24 L 528 30 L 521 36" fill="none" stroke="#d92a5e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/>

    <!-- Box 4: State & Flow -->
    <rect x="534" y="0" width="144" height="60" rx="8" fill="#ffffff" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
    <text x="606" y="26" text-anchor="middle" class="hand ink" font-size="21" font-weight="700">State &amp; Flow</text>
    <text x="606" y="46" text-anchor="middle" class="ui muted" font-size="11.5">plans · cache</text>
    <path d="M 682 30 L 706 30 M 699 24 L 706 30 L 699 36" fill="none" stroke="#d92a5e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/>

    <!-- Box 5: Observability -->
    <rect x="712" y="0" width="144" height="60" rx="8" fill="#ffffff" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
    <text x="784" y="26" text-anchor="middle" class="hand ink" font-size="21" font-weight="700">Observability</text>
    <text x="784" y="46" text-anchor="middle" class="ui muted" font-size="11.5">TTFB · fault rate</text>
  </g>

  <g transform="translate(0, 554)">
    <!-- Column 1 -->
    <g transform="translate(174, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="28" font-weight="700">ingress, sse &amp; voice</text>
      <text x="0" y="26" class="ui ink" font-size="14">Multi-turn REST &amp; SSE streaming,</text>
      <text x="0" y="47" class="ui ink" font-size="14">request-scoped tiered voice queue,</text>
      <text x="0" y="68" class="ui ink" font-size="14">&lt;500 ms first audio, parallel acks,</text>
      <text x="0" y="89" class="ui ink" font-size="14">and interruption-aware cancellation.</text>
    </g>
    <!-- Column 2 -->
    <g transform="translate(480, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="28" font-weight="700">execution &amp; agent loop</text>
      <text x="0" y="26" class="ui ink" font-size="14">Pipeline &amp; loop runtime: unified</text>
      <text x="0" y="47" class="ui ink" font-size="14">immutable AgentSpec, pre/post</text>
      <text x="0" y="68" class="ui ink" font-size="14">LLM stages, MCP tool &amp; A2A</text>
      <text x="0" y="89" class="ui ink" font-size="14">sub-agents, and fallback citations.</text>
    </g>
    <!-- Column 3 -->
    <g transform="translate(786, 0)" text-anchor="middle">
      <text x="0" y="0" class="hand fh" font-size="28" font-weight="700">state, routing &amp; ops</text>
      <text x="0" y="26" class="ui ink" font-size="14">Flow orchestration, multi-turn</text>
      <text x="0" y="47" class="ui ink" font-size="14">plan/task cache, child workflow</text>
      <text x="0" y="68" class="ui ink" font-size="14">suspension, SSE TTFB histograms,</text>
      <text x="0" y="89" class="ui ink" font-size="14">and per-turn fault-rate metrics.</text>
    </g>
  </g>

  <!-- ═══ SECTION 2: PRODUCTION IMPACT, MEASURED (4 FreeHand wobbly bar charts) ═══ -->
  <g transform="translate({W // 2}, 726)">
    <rect x="-204" y="-12" width="408" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">Production impact, measured</text>
  </g>

  <!-- Legend -->
  <g transform="translate({W // 2 - 118}, 756)">
    <rect x="0" y="-11" width="13" height="13" fill="url(#hatch)" stroke="#25282e" stroke-width="1.4"/>
    <text x="20" y="0" class="ui muted" font-size="13.5">Baseline</text>
    <rect x="92" y="-11" width="13" height="13" fill="#f8436f" stroke="#25282e" stroke-width="1.4"/>
    <text x="112" y="0" class="ui muted" font-size="13.5">Shipped (prod)</text>
  </g>

  <!-- 4 Hand-Drawn Bar Charts (each 184px wide, baseline y=176) -->
  <g transform="translate(0, 782)">
    <!-- Chart 1: Voice Ack Latency (ServiceNow) -->
    <g transform="translate(56, 0)">
      <text x="92" y="16" text-anchor="middle" class="hand ink" font-size="24" font-weight="700">Voice Ack Latency</text>
      <text x="128" y="88" text-anchor="middle" class="hand fh" font-size="20" font-weight="700">−48%</text>
      <!-- 3.51 s -> h=116 -->
      <rect x="34" y="60" width="42" height="116" fill="url(#hatch)" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="55" y="52" text-anchor="middle" class="ui muted" font-size="12.5">3.51 s</text>
      <!-- 1.81 s -> h=60 -->
      <rect x="107" y="116" width="42" height="60" fill="#f8436f" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="128" y="108" text-anchor="middle" class="ui ink" font-size="12.5" font-weight="600">1.81 s</text>
      <line x1="14" y1="176" x2="170" y2="176" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="55" y="195" text-anchor="middle" class="ui muted" font-size="12">before</text>
      <text x="128" y="195" text-anchor="middle" class="ui ink" font-size="12" font-weight="600">now</text>
    </g>

    <!-- Chart 2: Agent Accuracy (Asato AI) -->
    <g transform="translate(274, 0)">
      <text x="92" y="16" text-anchor="middle" class="hand ink" font-size="24" font-weight="700">Agent Accuracy</text>
      <text x="128" y="42" text-anchor="middle" class="hand fh" font-size="20" font-weight="700">+16 pts</text>
      <!-- 80% -> h=96 -->
      <rect x="34" y="80" width="42" height="96" fill="url(#hatch)" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="55" y="72" text-anchor="middle" class="ui muted" font-size="12.5">80%</text>
      <!-- 96%+ -> h=116 -->
      <rect x="107" y="60" width="42" height="116" fill="#f8436f" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="128" y="96" text-anchor="middle" class="ui" font-size="13" font-weight="600" fill="#ffffff">96%+</text>
      <line x1="14" y1="176" x2="170" y2="176" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="55" y="195" text-anchor="middle" class="ui muted" font-size="12">before</text>
      <text x="128" y="195" text-anchor="middle" class="ui ink" font-size="12" font-weight="600">now</text>
    </g>

    <!-- Chart 3: Response Time (Asato AI) -->
    <g transform="translate(492, 0)">
      <text x="92" y="16" text-anchor="middle" class="hand ink" font-size="24" font-weight="700">Response Time</text>
      <text x="128" y="116" text-anchor="middle" class="hand fh" font-size="20" font-weight="700">8× faster</text>
      <!-- 3-5 min -> h=116 -->
      <rect x="34" y="60" width="42" height="116" fill="url(#hatch)" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="55" y="52" text-anchor="middle" class="ui muted" font-size="12.5">3–5 min</text>
      <!-- <30 s -> h=22 -->
      <rect x="107" y="154" width="42" height="22" fill="#f8436f" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="128" y="145" text-anchor="middle" class="ui ink" font-size="12.5" font-weight="600">&lt;30 s</text>
      <line x1="14" y1="176" x2="170" y2="176" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="55" y="195" text-anchor="middle" class="ui muted" font-size="12">before</text>
      <text x="128" y="195" text-anchor="middle" class="ui ink" font-size="12" font-weight="600">now</text>
    </g>

    <!-- Chart 4: TensorRT Throughput (CNRS / Uniris) -->
    <g transform="translate(710, 0)">
      <text x="92" y="16" text-anchor="middle" class="hand ink" font-size="24" font-weight="700">TensorRT Speed</text>
      <text x="128" y="42" text-anchor="middle" class="hand fh" font-size="20" font-weight="700">3.2× tput</text>
      <!-- 1.0x -> h=36 -->
      <rect x="34" y="140" width="42" height="36" fill="url(#hatch)" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="55" y="132" text-anchor="middle" class="ui muted" font-size="12.5">1.0×</text>
      <!-- 3.2x -> h=116 -->
      <rect x="107" y="60" width="42" height="116" fill="#f8436f" stroke="#25282e" stroke-width="1.7" filter="url(#rough)"/>
      <text x="128" y="96" text-anchor="middle" class="ui" font-size="13" font-weight="600" fill="#ffffff">3.2×</text>
      <line x1="14" y1="176" x2="170" y2="176" stroke="#25282e" stroke-width="2" filter="url(#rough)"/>
      <text x="55" y="195" text-anchor="middle" class="ui muted" font-size="12">base</text>
      <text x="128" y="195" text-anchor="middle" class="ui ink" font-size="12" font-weight="600">150 ms</text>
    </g>
  </g>

  <!-- ═══ SECTION 3: CAREER ARC (FreeHand academic table) ═══ -->
  <g transform="translate({W // 2}, 1046)">
    <rect x="-86" y="-12" width="172" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">Career arc</text>
  </g>

  <g transform="translate(52, 1078)">
    <rect x="0" y="0" width="856" height="190" fill="#ffffff"/>

    <line x1="0" y1="0" x2="856" y2="0" stroke="#25282e" stroke-width="1.6"/>
    <text x="8" y="23" class="ui muted" font-size="13">Organization</text>
    <text x="148" y="23" class="ui muted" font-size="13">Role &amp; Tenure</text>
    <text x="336" y="23" class="ui muted" font-size="13">Systems Shipped</text>
    <line x1="0" y1="34" x2="856" y2="34" stroke="#25282e" stroke-width="1.6"/>

    <!-- Row 1: ServiceNow -->
    <text x="8" y="59" class="ui ink" font-size="14.5" font-weight="600">ServiceNow</text>
    <text x="8" y="76" class="ui muted" font-size="12">Bangalore</text>
    <text x="148" y="59" class="ui fh" font-size="14" font-weight="600">Senior Staff AI Eng</text>
    <text x="148" y="76" class="ui muted" font-size="12">Aug 2026 – Present</text>
    <text x="336" y="59" class="ui ink" font-size="14">End-to-end owner of Agent Orchestrator v2 harness: SSE/voice queue</text>
    <text x="336" y="77" class="ui ink" font-size="14">(&lt;500 ms), AgentSpec loop, parallel acks (3.51 s → 1.81 s, 54.5% cov).</text>

    <line x1="0" y1="88" x2="856" y2="88" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 2: Asato AI -->
    <text x="8" y="111" class="ui ink" font-size="14.5" font-weight="600">Asato AI</text>
    <text x="8" y="128" class="ui muted" font-size="12">Bangalore</text>
    <text x="148" y="111" class="ui ink" font-size="14" font-weight="600">Staff AI Engineer</text>
    <text x="148" y="128" class="ui muted" font-size="12">Nov 2024 – Aug 2026</text>
    <text x="336" y="111" class="ui ink" font-size="14">0→1 owner of full agentic stack (led 5 eng): 20+ agents, short/long-term</text>
    <text x="336" y="129" class="ui ink" font-size="14">memory, guardrails, 500+ evals (−70% QA), 30+ data products, 30k KG.</text>

    <line x1="0" y1="140" x2="856" y2="140" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 3: CNRS (via Uniris) -->
    <text x="8" y="162" class="ui ink" font-size="14.5" font-weight="600">CNRS / Uniris</text>
    <text x="8" y="179" class="ui muted" font-size="12">Paris, France</text>
    <text x="148" y="162" class="ui ink" font-size="14" font-weight="600">Lead R&amp;D Engineer</text>
    <text x="148" y="179" class="ui muted" font-size="12">Oct 2018 – Nov 2024</text>
    <text x="336" y="162" class="ui ink" font-size="14">Llama 3 70B LoRA + GraphRAG, TensorRT (−65% lat, 3.2× tput,</text>
    <text x="336" y="180" class="ui ink" font-size="14">−75% size @ 98%), MCMC threat detection (90%), k-means geo (−75%).</text>

    <line x1="0" y1="190" x2="856" y2="190" stroke="#25282e" stroke-width="1.6"/>
  </g>

  <!-- ═══ SECTION 4: PATENTS, HONORS & EDUCATION ═══ -->
  <g transform="translate({W // 2}, 1340)">
    <rect x="-198" y="-12" width="396" height="17" rx="2" fill="#ffe872"/>
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">Patents, honors &amp; education</text>
  </g>

  <g transform="translate(52, 1372)">
    <rect x="0" y="0" width="856" height="204" fill="#ffffff"/>

    <line x1="0" y1="0" x2="856" y2="0" stroke="#25282e" stroke-width="1.6"/>
    <text x="8" y="23" class="ui muted" font-size="13">Category</text>
    <text x="148" y="23" class="ui muted" font-size="13">Highlight</text>
    <text x="272" y="23" class="ui muted" font-size="13">Details</text>
    <line x1="0" y1="34" x2="856" y2="34" stroke="#25282e" stroke-width="1.6"/>

    <!-- Row 1: Patents -->
    <text x="8" y="61" class="ui ink" font-size="14.5" font-weight="600">AI Patents</text>
    <text x="148" y="61" class="ui fh" font-size="14.5" font-weight="600">3 filed</text>
    <text x="272" y="61" class="ui ink" font-size="14">Agent Construction &amp; Mgmt · Data Product Mgmt · Patient Payment ML</text>

    <line x1="0" y1="76" x2="856" y2="76" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 2: Advisory & EIR -->
    <text x="8" y="103" class="ui ink" font-size="14.5" font-weight="600">Advisory &amp; EIR</text>
    <text x="148" y="103" class="ui fh" font-size="14.5" font-weight="600">EU &amp; India</text>
    <text x="272" y="103" class="ui ink" font-size="14">AI Tech Advisor (Byzantine.finance, theClassment.com) · Antler EIR (Amsterdam)</text>

    <line x1="0" y1="118" x2="856" y2="118" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 3: Honors -->
    <text x="8" y="145" class="ui ink" font-size="14.5" font-weight="600">Honors</text>
    <text x="148" y="145" class="ui fh" font-size="14.5" font-weight="600">3 awards</text>
    <text x="272" y="145" class="ui ink" font-size="14">Mistral AI Paris Hackathon <tspan class="fh" font-weight="600">1st</tspan> · TotalEnergies Scholar <tspan class="fh" font-weight="600">€32k</tspan> · EU Blue Horizon <tspan class="fh" font-weight="600">2020</tspan></text>

    <line x1="0" y1="160" x2="856" y2="160" stroke="#d5d9df" stroke-width="1"/>

    <!-- Row 4: Education -->
    <text x="8" y="187" class="ui ink" font-size="14.5" font-weight="600">Education</text>
    <text x="148" y="187" class="ui muted" font-size="14.5">MSc &amp; B.E.</text>
    <text x="272" y="187" class="ui ink" font-size="14">MSc Data Science, <tspan font-weight="600">École Polytechnique</tspan> (Paris) · B.E., NIE Mysuru</text>

    <line x1="0" y1="204" x2="856" y2="204" stroke="#25282e" stroke-width="1.6"/>
  </g>

  <!-- ═══ CLOSING NOTE (FreeHand .closing) ═══ -->
  <g transform="translate({W // 2}, 1646) rotate(-0.7)">
    <text x="0" y="0" text-anchor="middle" class="hand ink" font-size="38" font-weight="700">
      Design the <tspan class="accent">runtime</tspan>, measure the <tspan class="fh">evals</tspan>, ship at <tspan class="accent">scale</tspan>.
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
