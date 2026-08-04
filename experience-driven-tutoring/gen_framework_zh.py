# -*- coding: utf-8 -*-
"""Generate Chinese framework SVG with UTF-8 Chinese via unicode escapes."""
from pathlib import Path

def T(*codes):
    return "".join(chr(c) for c in codes)

# Common phrases as unicode codepoints to keep this file ASCII-safe
TITLE = "\u7ecf\u9a8c\u9a71\u52a8\u7684\u4e2a\u6027\u5316\u6559\u5b66\u5bf9\u8bdd\u7cfb\u7edf\u00b7\u6574\u4f53\u6846\u67b6"
SUB = "\u5728\u7ebf\u5e08\u751f\u4ea4\u4e92\u6821\u51c6\u00b7\u95e8\u63a7\u5206\u6d41\u8bad\u7ec3\u00b7\u79bb\u7ebf\u81ea\u535a\u5f08\u8865\u8bad"
SEC1 = "\u2460 \u4e09\u5927\u6838\u5fc3\u6a21\u5757"
SEC2 = "\u2461 A. \u5728\u7ebf\u5e08\u751f\u4ea4\u4e92\uff08Human-in-the-Loop\uff09"
SEC3 = "\u2462 C. \u79bb\u7ebf\u7ecf\u9a8c\u73af\uff08\u6821\u51c6\u540e\u542f\u7528\uff09"
SEC4 = "\u2463 B. \u5206\u6b67\u95e8\u63a7\uff1a\u56db\u79cd\u56de\u590d\u60c5\u5f62\u4e0e\u8bad\u7ec3\u624b\u6bb5"
FOOT = "\u539f\u5219\uff1a\u5148\u6821\u51c6\u6a21\u62df\u5668\uff0c\u518d\u81ea\u535a\u5f08\u8bad Tutor \u00b7 \u975e\u5bf9\u79f0\u66f4\u65b0 \u00b7 \u5b66\u4e60\u76f8\u5173\u5956\u52b1"

TUTOR = "\u5bf9\u8bdd\u7cfb\u7edf \u03c0_tutor"
TUTOR_D = "\u8f93\u5165\uff1a\u5386\u53f2 h \u00b7 \u95ee\u9898 q \u00b7 \u72b6\u6001 z\u0302  \u2192  \u8f93\u51fa\u6559\u5b66\u56de\u590d a_t"
SIM = "\u5b66\u751f\u6a21\u62df\u5668 \u03c0_sim(z)"
SIM_D = "\u753b\u50cf/\u72b6\u6001\u4f30\u8ba1 + \u6761\u4ef6\u751f\u6210  \u2192  \u6a21\u62df\u56de\u590d u\u0302"
QUERY = "\u67e5\u8be2\u751f\u6210\u7cfb\u7edf \u03c0_query"
QUERY_D = "\u6309\u72b6\u6001 z \u751f\u6210\u81ea\u535a\u5f08 query\uff08\u8584\u5f31\u70b9 / \u96be\u5ea6 / \u573a\u666f\uff09"

STU = "\u771f\u5b9e\u5b66\u751f"
STU_D = "\u63d0\u95ee q / \u56de\u590d u"
VIS = "\u5b66\u751f\u53ef\u89c1"
SYNC = "\u540c\u6b65\uff08\u4e0d\u53ef\u89c1\uff09"
CMP = "\u6bd4\u8f83\u5668 / \u95e8\u63a7"
CMP1 = "\u8ddd\u79bb d(u, u\u0302)"
CMP2 = "\u6001\u5ea6 a \u2208 {+, 0, \u2212}"
REAL_U = "\u771f\u5b9e u"
FLOW1 = "\u6d41\u7a0b\uff1aTutor \u56de\u590d \u2192 \u540c\u6b65\u6a21\u62df u\u0302 \u2192 \u7b49\u5f85\u771f\u5b9e u \u2192 \u8ba1\u7b97 d \u4e0e a \u2192 \u8fdb\u5165 Case \u95e8\u63a7 \u2192 \u5f02\u6b65\u8bad\u7ec3"
FLOW2 = "\u4fe1\u53f7\uff1ad \u4f4e = \u6a21\u62df\u63a5\u8fd1\u771f\u4eba\uff1ba=+ \u6ee1\u610f / a=\u2212 \u4e0d\u6ee1\u610f"

GEN_Q = "\u751f\u6210 query"
ROLL = "\u591a\u8f6e rollout"
PREF = "\u504f\u597d\u6784\u5efa"
PREF_D = "\u5b66\u4e60/\u53c2\u4e0e/\u89c4\u8303"
UPD = "\u66f4\u65b0\u7b56\u7565\uff08\u95e8\u63a7\u5141\u8bb8\u65f6\uff09"
UPD1 = "\u2022 \u7528\u504f\u597d\u5bf9 DPO / KTO / IPO \u66f4\u65b0 \u03c0_tutor"
UPD2 = "\u2022 \u03c0_sim \u4e3b\u8981\u4ee5\u771f\u5b9e\u7528\u6237\u7f13\u51b2\u66f4\u65b0\uff1breal/sim \u6df7\u6279"
PRE = "\u524d\u63d0\uff1a\u6a21\u62df\u5668\u5df2\u6821\u51c6\uff08\u6ed1\u52a8\u7a97\u53e3 d &lt; \u03c4_d\uff09\uff0c\u5426\u5219\u7981\u6b62\u5927\u89c4\u6a21\u81ea\u535a\u5f08\u8bad Tutor"

# Case cards
C1T = "Case 1\u3000d \u4f4e \u00b7 a = \u2212"
C1A = "\u8bca\u65ad\uff1aSim \u51c6\uff0cTutor \u5dee"
C1B = "\u4e3b\u66f4\u65b0\uff1a\u5bf9\u8bdd\u7cfb\u7edf Tutor"
C1C = "\u81ea\u535a\u5f08\u8bad Tutor\uff1a\u5141\u8bb8 \u2713"
C1H = "\u8bad\u7ec3\u624b\u6bb5"
C1D = [
    "\u2022 \u6784\u9020\u504f\u597d\u5bf9 (a_w, a_l)",
    "\u2022 DPO / KTO / IPO \u4f18\u5316 Tutor",
    "\u2022 \u5b66\u4e60\u76f8\u5173\u5956\u52b1\uff08\u7406\u89e3/\u53c2\u4e0e\uff09",
    "\u2022 \u771f\u5b9e\u8d1f\u53cd\u9988 + \u81ea\u535a\u5f08\u6df7\u6279",
    "\u2022 \u51bb\u7ed3\u6216\u6162\u66f4\u65b0 Sim",
]

C2T = "Case 2\u3000d \u9ad8 \u00b7 a = +"
C2A = "\u8bca\u65ad\uff1a\u7528\u6237\u6ee1\u610f\uff0cSim \u6f02"
C2B = "\u4e3b\u66f4\u65b0\uff1a\u6a21\u62df\u5668 Sim\uff08\u8f7b\u91cf\uff09"
C2C = "\u81ea\u535a\u5f08\u8bad Tutor\uff1a\u7981\u6b62 \u2717"
C2D = [
    "\u2022 SFT\uff1a\u771f\u5b9e u \u4f5c\u4e0b\u4e00\u53e5\u76ee\u6807",
    "\u2022 \u53ef\u9009 u \u227b u\u0302 \u7684 DPO \u6821\u6b63",
    "\u2022 \u7528\u771f\u5b9e\u56de\u590d\u4fee\u6b63\u72b6\u6001 z",
    "\u2022 \u66f4\u65b0\u753b\u50cf / \u72b6\u6001\u5bf9\u9f50",
    "\u2022 \u53ef\u9009\uff1a\u771f\u5b9e\u504f\u597d\u8f7b\u91cf\u66f4 Tutor",
]

C3T = "Case 3\u3000d \u9ad8 \u00b7 a = \u2212"
C3A = "\u8bca\u65ad\uff1aSim\u2013User \u9519\u4f4d + \u7b56\u7565\u5dee"
C3B = "\u4e3b\u66f4\u65b0\uff1a\u5148 Sim\uff0c\u518d Tutor"
C3C = "\u81ea\u535a\u5f08\uff1a\u4ec5\u6821\u51c6\u540e \u23f3"
C3H = "\u8bad\u7ec3\u624b\u6bb5\uff08\u6821\u51c6\u534f\u8bae\uff09"
C3D = [
    "\u2022 I \u79bb\u7ebf\u53cd\u601d\u5199\u5165\u8bb0\u5fc6 M",
    "\u2022 II \u6709\u9650\u4e3b\u52a8\u63d0\u95ee\uff08\u9884\u7b97 k\uff09",
    "\u2022 III \u9ad8\u6743\u91cd\u6821\u51c6 Sim\uff08SFT/DPO\uff09",
    "\u2022 IV d \u56de\u843d\u540e\u518d\u5f00\u81ea\u535a\u5f08",
    "\u2022 \u771f\u5b9e\u8d1f\u53cd\u9988\u5e76\u5165 Tutor \u504f\u597d",
]

C4T = "Case 4\u3000d \u4f4e \u00b7 a = +"
C4A = "\u8bca\u65ad\uff1a\u5bf9\u9f50\u4e14\u6ee1\u610f"
C4B = "\u4e3b\u66f4\u65b0\uff1a\u8f7b\u91cf\u5de9\u56fa / \u8df3\u8fc7"
C4C = "\u81ea\u535a\u5f08\u8bad Tutor\uff1a\u901a\u5e38\u5426"
C4D = [
    "\u2022 \u7528 u \u8f7b\u5fae\u66f4\u65b0\u72b6\u6001 z",
    "\u2022 \u53ef\u9009\uff1a\u5f31\u6b63\u4f8b\u6781\u4f4e\u9891 KTO",
    "\u2022 \u4e0d\u89e6\u53d1\u5927\u89c4\u6a21\u81ea\u535a\u5f08",
    "\u2022 \u907f\u514d\u8fc7\u62df\u5408\u5c40\u90e8\u504f\u597d",
    "\u2022 \u4fdd\u6301\u95e8\u63a7\u4e0e\u4f4e\u5b66\u4e60\u7387",
]

def case_block(x, fill, stroke, title, a, b, c, items, hlabel=None):
    hl = hlabel or C1H
    lines = [
        f'<rect x="{x}" y="580" width="280" height="280" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>',
        f'<rect x="{x}" y="580" width="280" height="42" rx="10" fill="{stroke}"/>',
        f'<rect x="{x}" y="608" width="280" height="14" fill="{stroke}"/>',
        f'<text x="{x+140}" y="606" text-anchor="middle" class="tw">{title}</text>',
        f'<text x="{x+14}" y="648" class="h">{a}</text>',
        f'<text x="{x+14}" y="672" class="ts">{b}</text>',
        f'<text x="{x+14}" y="696" class="ts">{c}</text>',
        f'<line x1="{x+14}" y1="710" x2="{x+264}" y2="710" stroke="{stroke}" stroke-opacity="0.25" stroke-width="1"/>',
        f'<text x="{x+14}" y="734" class="h">{hl}</text>',
    ]
    y = 756
    for item in items:
        lines.append(f'<text x="{x+14}" y="{y}" class="ts">{item}</text>')
        y += 20
    return "\n".join(lines)

svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 920" width="1280" height="920">
  <defs>
    <style>
      .title {{ font: 700 26px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #1a2332; }}
      .subtitle {{ font: 400 13px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #5a6577; }}
      .sec {{ font: 700 14px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #1a2332; }}
      .h {{ font: 700 12px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #1a2332; }}
      .ts {{ font: 400 11px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #4a5568; }}
      .tw {{ font: 700 12px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #ffffff; }}
      .tm {{ font: 600 11px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #ffffff; }}
      .arrow {{ font: 400 11px "Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif; fill: #5a6577; }}
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#5a6577"/>
    </marker>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#2b6cb0"/>
    </marker>
    <marker id="arrow-teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#0d7377"/>
    </marker>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7f9fc"/>
      <stop offset="100%" stop-color="#eef2f7"/>
    </linearGradient>
    <linearGradient id="g-tutor" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2b6cb0"/>
      <stop offset="100%" stop-color="#1a4f8a"/>
    </linearGradient>
    <linearGradient id="g-sim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d7377"/>
      <stop offset="100%" stop-color="#095456"/>
    </linearGradient>
    <linearGradient id="g-query" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#b45309"/>
      <stop offset="100%" stop-color="#92400e"/>
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#1a2332" flood-opacity="0.08"/>
    </filter>
  </defs>

  <rect width="1280" height="920" fill="url(#bg)"/>

  <text x="640" y="42" text-anchor="middle" class="title">{TITLE}</text>
  <text x="640" y="66" text-anchor="middle" class="subtitle">{SUB}</text>

  <rect x="40" y="88" width="1200" height="118" rx="12" fill="#ffffff" stroke="#d0d7e2" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="56" y="112" class="sec">{SEC1}</text>

  <rect x="56" y="126" width="360" height="64" rx="10" fill="url(#g-tutor)"/>
  <text x="236" y="150" text-anchor="middle" class="tw">{TUTOR}</text>
  <text x="236" y="172" text-anchor="middle" class="tm">{TUTOR_D}</text>

  <rect x="440" y="126" width="360" height="64" rx="10" fill="url(#g-sim)"/>
  <text x="620" y="150" text-anchor="middle" class="tw">{SIM}</text>
  <text x="620" y="172" text-anchor="middle" class="tm">{SIM_D}</text>

  <rect x="824" y="126" width="396" height="64" rx="10" fill="url(#g-query)"/>
  <text x="1022" y="150" text-anchor="middle" class="tw">{QUERY}</text>
  <text x="1022" y="172" text-anchor="middle" class="tm">{QUERY_D}</text>

  <rect x="40" y="226" width="620" height="280" rx="12" fill="#ffffff" stroke="#d0d7e2" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="40" y="226" width="620" height="36" rx="12" fill="#e8f0fe"/>
  <rect x="40" y="248" width="620" height="14" fill="#e8f0fe"/>
  <text x="56" y="250" class="sec">{SEC2}</text>

  <rect x="70" y="290" width="100" height="48" rx="8" fill="#edf2f7" stroke="#a0aec0" stroke-width="1.5"/>
  <text x="120" y="310" text-anchor="middle" class="h">{STU}</text>
  <text x="120" y="328" text-anchor="middle" class="ts">{STU_D}</text>

  <rect x="250" y="280" width="130" height="44" rx="8" fill="#2b6cb0"/>
  <text x="315" y="307" text-anchor="middle" class="tw">\u03c0_tutor \u2192 a_t</text>

  <rect x="460" y="280" width="110" height="44" rx="8" fill="#edf2f7" stroke="#a0aec0" stroke-width="1.5"/>
  <text x="515" y="307" text-anchor="middle" class="h">{VIS}</text>

  <line x1="170" y1="314" x2="248" y2="302" stroke="#5a6577" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="200" y="295" class="arrow">query</text>
  <line x1="380" y1="302" x2="458" y2="302" stroke="#2b6cb0" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <text x="410" y="295" class="arrow">a_t</text>

  <rect x="250" y="360" width="130" height="44" rx="8" fill="#0d7377"/>
  <text x="315" y="387" text-anchor="middle" class="tw">\u03c0_sim \u2192 u\u0302</text>
  <text x="188" y="355" class="arrow">{SYNC}</text>
  <line x1="315" y1="324" x2="315" y2="358" stroke="#0d7377" stroke-width="1.5" marker-end="url(#arrow-teal)"/>

  <rect x="430" y="355" width="170" height="70" rx="8" fill="#fff7ed" stroke="#c2410c" stroke-width="1.5"/>
  <text x="515" y="378" text-anchor="middle" class="h">{CMP}</text>
  <text x="515" y="396" text-anchor="middle" class="ts">{CMP1}</text>
  <text x="515" y="412" text-anchor="middle" class="ts">{CMP2}</text>

  <line x1="380" y1="382" x2="428" y2="382" stroke="#0d7377" stroke-width="1.5" marker-end="url(#arrow-teal)"/>
  <path d="M 515 324 L 515 353" fill="none" stroke="#5a6577" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="545" y="340" class="arrow">{REAL_U}</text>

  <text x="70" y="460" class="ts">{FLOW1}</text>
  <text x="70" y="480" class="ts">{FLOW2}</text>

  <rect x="680" y="226" width="560" height="280" rx="12" fill="#ffffff" stroke="#d0d7e2" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="680" y="226" width="560" height="36" rx="12" fill="#fef3c7"/>
  <rect x="680" y="248" width="560" height="14" fill="#fef3c7"/>
  <text x="696" y="250" class="sec">{SEC3}</text>

  <rect x="710" y="290" width="120" height="52" rx="8" fill="#b45309"/>
  <text x="770" y="312" text-anchor="middle" class="tw">\u03c0_query(z)</text>
  <text x="770" y="330" text-anchor="middle" class="tm">{GEN_Q}</text>

  <rect x="880" y="290" width="140" height="52" rx="8" fill="#2b6cb0"/>
  <text x="950" y="312" text-anchor="middle" class="tw">Tutor \u2194 Sim</text>
  <text x="950" y="330" text-anchor="middle" class="tm">{ROLL}</text>

  <rect x="1070" y="290" width="140" height="52" rx="8" fill="#7c3aed"/>
  <text x="1140" y="312" text-anchor="middle" class="tw">{PREF}</text>
  <text x="1140" y="330" text-anchor="middle" class="tm">{PREF_D}</text>

  <line x1="830" y1="316" x2="878" y2="316" stroke="#5a6577" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="1020" y1="316" x2="1068" y2="316" stroke="#5a6577" stroke-width="1.5" marker-end="url(#arrow)"/>

  <rect x="760" y="380" width="400" height="90" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>
  <text x="960" y="408" text-anchor="middle" class="h">{UPD}</text>
  <text x="960" y="430" text-anchor="middle" class="ts">{UPD1}</text>
  <text x="960" y="450" text-anchor="middle" class="ts">{UPD2}</text>

  <text x="700" y="492" class="ts">{PRE}</text>

  <path d="M 660 366 L 680 366" stroke="#b45309" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#arrow)"/>

  <rect x="40" y="526" width="1200" height="360" rx="12" fill="#ffffff" stroke="#d0d7e2" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="40" y="526" width="1200" height="36" rx="12" fill="#ecfdf5"/>
  <rect x="40" y="548" width="1200" height="14" fill="#ecfdf5"/>
  <text x="56" y="550" class="sec">{SEC4}</text>

  {case_block(56, "#fef2f2", "#dc2626", C1T, C1A, C1B, C1C, C1D)}
  {case_block(352, "#eff6ff", "#2563eb", C2T, C2A, C2B, C2C, C2D)}
  {case_block(648, "#fff7ed", "#ea580c", C3T, C3A, C3B, C3C, C3D, C3H)}
  {case_block(944, "#f0fdf4", "#16a34a", C4T, C4A, C4B, C4C, C4D)}

  <text x="640" y="908" text-anchor="middle" class="subtitle">{FOOT}</text>
</svg>
'''

out = Path(__file__).resolve().parent / "assets" / "framework_zh.svg"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(svg, encoding="utf-8")
# verify
raw = out.read_bytes()
text = raw.decode("utf-8")
assert TITLE in text
print("wrote", out)
print("bytes", len(raw))
print("title ok:", TITLE[:8])
