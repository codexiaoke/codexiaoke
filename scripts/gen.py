#!/usr/bin/env python3
"""Generate the SVG assets for the GitHub profile README.

Style follows https://codexiaoke.com/: black canvas, 48px grid, cyan beam,
mono eyebrows, colored icon tiles.

    python3 scripts/gen.py            # header + project cards (+ stats if GITHUB_TOKEN is set)
"""
import json
import os
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
USER = os.environ.get("GH_USER", "codexiaoke")

FONT = ("-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Inter, "
        "'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', 'Microsoft YaHei', sans-serif")
MONO = "'SF Mono', ui-monospace, 'JetBrains Mono', Menlo, Consolas, monospace"

BG, PANEL, FG, MUTED, DIM = "#000000", "#0c0d11", "#f4f4f6", "#9898a3", "#656670"
LINE, LINE2 = "rgba(255,255,255,0.09)", "rgba(255,255,255,0.16)"
ACCENT, ACCENT2 = "#2f6bff", "#38bdf8"

# Icon paths copied from codexiaoke.com (24x24, stroke icons)
ICONS = {
    "code": ("#38bdf8", '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>'),
    "spark": ("#7dd3fc", '<path d="M12 3l1.9 5.3L19 10.2l-5.1 1.9L12 17.4l-1.9-5.3L5 10.2l5.1-1.9L12 3z"/><path d="M19 3v3M20.5 4.5h-3" opacity=".7"/>'),
    "video": ("#f5be65", '<rect x="3" y="5" width="18" height="14" rx="3"/><polygon points="10 9.5 15 12 10 14.5" fill="#f5be65" stroke="none"/>'),
    "nodes": ("#e4e6ee", '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><line x1="8.3" y1="10.8" x2="15.7" y2="6.3"/><line x1="8.3" y1="13.2" x2="15.7" y2="17.7"/>'),
    "term": ("#60dba9", '<polyline points="5 8 10 12 5 16"/><line x1="12" y1="16" x2="19" y2="16"/>'),
    "book": ("#7f95e8", '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/><line x1="8.5" y1="7.5" x2="15.5" y2="7.5"/><line x1="8.5" y1="11.5" x2="13.5" y2="11.5"/>'),
}

PROJECTS = [
    dict(slug="linetest", name="Linetest 线拍", icon="video", label="macOS App",
         desc="会说话，就会做视频。说出想讲的，画面、旁白、字幕和配乐一起做好；每处修改由你点头才生效，全部在 Mac 本地完成。",
         tech=["macOS", "AI Agent", "Video"], repo="codexiaoke/linetest-releases", wide=True),
    dict(slug="agentdown", name="Agentdown", icon="code", label="Open Source",
         desc="面向 Vue 3 的 Agent UI Runtime，把 SSE / JSON 事件流渲染成聊天、工具卡片、审批和流式 Markdown。",
         tech=["Vue 3", "TypeScript", "markdown-it"], repo="codexiaoke/agentdown"),
    dict(slug="nibferry", name="Nibferry", icon="nodes", label="Open Source",
         desc="面向 Agent 产品的 React UI 组件库，可搭建完整对话工作区，或嵌入侧边与悬浮助手。",
         tech=["React 19", "TypeScript", "Electron"], repo="codexiaoke/nibferry"),
    dict(slug="galley", name="Galley", icon="book", label="Open Source",
         desc="由 Agent 运营、站长把关的个人博客系统。自带 MCP 端点，能把文章生成带旁白的 4K 视频。",
         tech=["TypeScript", "MCP", "Docker"], repo="codexiaoke/galley"),
    dict(slug="telos", name="Telos", icon="spark", label="Open Source",
         desc="本地优先、持续存在、可审查的个人智能系统：长期记忆、多模态理解与可替换的 Agent 运行时。",
         tech=["JavaScript", "Desktop", "MCP"], repo="codexiaoke/telos"),
]

ROLES = ["AI Agent 产品开发者", "全栈工程师", "开源作者", "Linetest 作者"]


# ---------------------------------------------------------------- helpers
def text_width(s, size):
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += size
        elif ch in "ilj.,:;'|!":
            w += size * 0.3
        elif ch == " ":
            w += size * 0.3
        elif ch.isupper() or ch in "mwMW":
            w += size * 0.68
        else:
            w += size * 0.54
    return w


def wrap(s, size, max_w):
    lines, cur = [], ""
    for ch in s:
        if text_width(cur + ch, size) > max_w:
            # keep closing punctuation on the current line
            if ch in "，。、；：！？）" and cur:
                cur += ch
                lines.append(cur)
                cur = ""
                continue
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def grid_pattern(pid, step=48):
    return (f'<pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="rgba(255,255,255,0.055)" stroke-width="1"/></pattern>')


def icon_tile(x, y, key, size=52, rot=0, cls=""):
    color, body = ICONS[key]
    s = size / 24 * 0.5
    off = (size - 24 * s) / 2
    return (f'<g class="{cls}" transform="translate({x} {y}) rotate({rot} {size/2} {size/2})">'
            f'<rect width="{size}" height="{size}" rx="{size*0.27:.1f}" fill="#101116" stroke="{LINE2}"/>'
            f'<g transform="translate({off:.1f} {off:.1f}) scale({s:.3f})" fill="none" stroke="{color}" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</g></g>')


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n{body}\n</svg>\n')


# ---------------------------------------------------------------- header
def header():
    W, H = 1000, 340
    n = len(ROLES)
    period = n * 3
    role_css = []
    roles = []
    for i, r in enumerate(ROLES):
        start = i / n * 100
        end = (i + 1) / n * 100
        role_css.append(
            f"@keyframes r{i}{{0%,{max(start-0.01,0):.2f}%{{opacity:0}}"
            f"{start+1:.2f}%,{end-2:.2f}%{{opacity:1}}{end-1:.2f}%,100%{{opacity:0}}}}"
            f".r{i}{{opacity:0;animation:r{i} {period}s linear infinite}}")
        roles.append(f'<text class="r{i}" x="0" y="0">{escape(r)}<tspan class="caret" fill="{ACCENT2}">_</tspan></text>')

    tiles = [
        (74, 58, "code", -7, "f1"), (150, 246, "spark", 6, "f2"),
        (848, 52, "video", -5, "f3"), (874, 244, "nodes", 8, "f1"),
        (30, 160, "term", 5, "f3"), (920, 146, "book", -6, "f2"),
    ]
    tiles_svg = "".join(icon_tile(x, y, k, 50, r, c) for x, y, k, r, c in tiles)

    style = f"""<style>
text{{font-family:{FONT}}}
.mono{{font-family:{MONO}}}
.f1{{animation:fl 7s ease-in-out infinite}}
.f2{{animation:fl 8.5s ease-in-out infinite reverse}}
.f3{{animation:fl 6.5s ease-in-out infinite}}
@keyframes fl{{0%,100%{{translate:0 0}}50%{{translate:0 -8px}}}}
.caret{{animation:bl 1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
.beam{{animation:bm 6s ease-in-out infinite}}
@keyframes bm{{0%,100%{{opacity:.75}}50%{{opacity:1}}}}
{''.join(role_css)}
</style>"""
    defs = f"""<defs>
{grid_pattern("g")}
<radialGradient id="beam" cx="50%" cy="0%" r="75%" fx="50%" fy="0%">
  <stop offset="0" stop-color="{ACCENT2}" stop-opacity=".38"/>
  <stop offset=".45" stop-color="{ACCENT}" stop-opacity=".12"/>
  <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/>
</linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe9ff"/>
</linearGradient>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>"""
    body = f"""{style}{defs}
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <ellipse class="beam" cx="{W/2}" cy="-20" rx="520" ry="330" fill="url(#beam)"/>
  <rect width="{W}" height="{H}" fill="url(#fade)"/>
  {tiles_svg}
  <text class="mono" x="{W/2}" y="104" text-anchor="middle" fill="{MUTED}" font-size="15" letter-spacing="1">// 你好，世界</text>
  <text x="{W/2}" y="178" text-anchor="middle" fill="url(#name)" font-size="64" font-weight="700" letter-spacing="-1.5">小柯 <tspan fill="{FG}" font-weight="600">Xiaoke</tspan></text>
  <g class="mono" font-size="22" fill="{FG}" transform="translate({W/2 - 100} 226)">
    <text x="-22" y="0" fill="{ACCENT2}">&gt;</text>
    {''.join(roles)}
  </g>
  <text x="{W/2}" y="276" text-anchor="middle" fill="{MUTED}" font-size="15.5">专注 AI Agent 产品与工具链，打造本地优先的智能体与视频创作工具 Linetest。</text>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" stroke="{LINE2}"/>"""
    return svg(W, H, body, "小柯 Xiaoke — AI Agent 产品开发者")


# ---------------------------------------------------------------- project cards
def card(p, stars=None):
    wide = p.get("wide")
    W, H = (1000, 214) if wide else (490, 236)
    pad = 28
    color = ICONS[p["icon"]][0]
    desc_size = 15
    max_w = (W - pad * 2 - (250 if wide else 0))
    lines = wrap(p["desc"], desc_size, max_w)[:3]
    tags_x = pad
    tags = []
    for t in p["tech"]:
        tw = text_width(t, 12.5) + 22
        tags.append(f'<rect x="{tags_x}" y="{H-pad-26}" width="{tw:.0f}" height="26" rx="13" fill="rgba(255,255,255,0.04)" stroke="{LINE2}"/>'
                    f'<text class="mono" x="{tags_x + tw/2:.0f}" y="{H-pad-8.5}" text-anchor="middle" font-size="12.5" fill="{MUTED}">{escape(t)}</text>')
        tags_x += tw + 8
    star_txt = ""
    if stars is not None and stars > 0:
        star_txt = (f'<text class="mono" x="{W-pad}" y="{pad+30}" text-anchor="end" font-size="14" fill="{MUTED}">'
                    f'<tspan fill="#f5be65">★</tspan> {stars}</text>')
    else:
        star_txt = (f'<text class="mono" x="{W-pad}" y="{pad+30}" text-anchor="end" font-size="18" fill="{DIM}">↗</text>')
    desc_svg = "".join(
        f'<text x="{pad}" y="{pad + 84 + i*24}" font-size="{desc_size}" fill="#c4c4cc">{escape(l)}</text>'
        for i, l in enumerate(lines))
    glow = ""
    if wide:
        glow = (f'<radialGradient id="gl" cx="100%" cy="0%" r="80%"><stop offset="0" stop-color="{color}" stop-opacity=".22"/>'
                f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
    body = f"""<style>text{{font-family:{FONT}}}.mono{{font-family:{MONO}}}</style>
<defs>{grid_pattern("g")}
<radialGradient id="sp" cx="0%" cy="0%" r="70%"><stop offset="0" stop-color="{color}" stop-opacity=".16"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>
{glow}<clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <rect width="{W}" height="{H}" fill="url(#g)" opacity=".7"/>
  <rect width="{W}" height="{H}" fill="url(#sp)"/>
  {'<rect width="%d" height="%d" fill="url(#gl)"/>' % (W, H) if wide else ''}
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="15.5" fill="none" stroke="{LINE2}"/>
{icon_tile(pad, pad, p["icon"], 44)}
<text x="{pad + 60}" y="{pad + 20}" font-size="21" font-weight="650" fill="{FG}">{escape(p["name"])}</text>
<text class="mono" x="{pad + 60}" y="{pad + 40}" font-size="12" fill="{color}" letter-spacing=".5">{escape(p["label"].upper())}</text>
{star_txt}
{desc_svg}
{''.join(tags)}"""
    if wide:
        # decorative mini "timeline" on the right, echoing a video editor
        tx, ty = W - pad - 220, 70
        bars = [(0, 0, 130, "#f5be65"), (138, 0, 82, "#f5be65"), (0, 22, 70, ACCENT2), (78, 22, 142, ACCENT2),
                (0, 44, 190, "#60dba9"), (0, 66, 104, "#7f95e8"), (112, 66, 60, "#7f95e8")]
        b = "".join(f'<rect x="{tx+x}" y="{ty+y}" width="{w}" height="14" rx="4" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-opacity=".55"/>'
                    for x, y, w, c in bars)
        b += f'<line x1="{tx+96}" y1="{ty-10}" x2="{tx+96}" y2="{ty+92}" stroke="{FG}" stroke-width="1.5"/><circle cx="{tx+96}" cy="{ty-10}" r="4" fill="{FG}"/>'
        body += b
    return svg(W, H, body, p["name"])


# ---------------------------------------------------------------- stats
def gql(query, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-gen"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]


def fetch_stats(token):
    q = """{ user(login: "%s") {
      followers { totalCount }
      contributionsCollection { contributionCalendar { totalContributions } restrictedContributionsCount }
      repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
        totalCount
        nodes { name isFork stargazerCount
          languages(first: 8, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } } }
      } } }""" % USER
    u = gql(q, token)["user"]
    repos = u["repositories"]["nodes"]
    langs = {}
    for r in repos:
        if r["isFork"]:
            continue
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or "#888"])
            langs[n][0] += e["size"]
    cc = u["contributionsCollection"]
    return dict(
        stars=sum(r["stargazerCount"] for r in repos if not r["isFork"]),
        repos=sum(1 for r in repos if not r["isFork"]),
        followers=u["followers"]["totalCount"],
        contributions=cc["contributionCalendar"]["totalContributions"] + cc["restrictedContributionsCount"],
        langs=sorted(langs.items(), key=lambda kv: -kv[1][0]),
        repo_stars={r["name"]: r["stargazerCount"] for r in repos},
    )


def stats_card(s):
    W, H = 1000, 210
    pad = 32
    items = [("STARS", s["stars"], "#f5be65"), ("CONTRIBUTIONS", s["contributions"], ACCENT2),
             ("REPOS", s["repos"], "#60dba9"), ("FOLLOWERS", s["followers"], "#7f95e8")]
    colw = 140
    nums = ""
    for i, (label, val, c) in enumerate(items):
        x = pad + i * colw
        nums += (f'<text class="mono" x="{x}" y="{pad+70}" font-size="11.5" fill="{DIM}" letter-spacing=".6">{label}</text>'
                 f'<text x="{x}" y="{pad+50}" font-size="38" font-weight="700" fill="{FG}" letter-spacing="-1">{val}</text>'
                 f'<rect x="{x}" y="{pad+86}" width="28" height="3" rx="1.5" fill="{c}"/>')
    # languages
    total = sum(v[0] for _, v in s["langs"]) or 1
    top = s["langs"][:6]
    lx, ly, lw = 610, pad + 14, W - 610 - pad
    bar = ""
    x = lx
    for name, (size, color) in top:
        w = lw * size / total
        bar += f'<rect x="{x:.1f}" y="{ly}" width="{max(w-2,1):.1f}" height="10" rx="3" fill="{color}"/>'
        x += w
    legend = ""
    for i, (name, (size, color)) in enumerate(top):
        cx = lx + (i % 2) * (lw / 2)
        cy = ly + 42 + (i // 2) * 26
        legend += (f'<circle cx="{cx+5}" cy="{cy-4}" r="5" fill="{color}"/>'
                   f'<text x="{cx+18}" y="{cy}" font-size="14" fill="{FG}">{escape(name)}</text>'
                   f'<text class="mono" x="{cx + lw/2 - 16}" y="{cy}" text-anchor="end" font-size="12.5" fill="{MUTED}">{size/total*100:.1f}%</text>')
    body = f"""<style>text{{font-family:{FONT}}}.mono{{font-family:{MONO}}}</style>
<defs>{grid_pattern("g")}
<radialGradient id="sp" cx="0%" cy="0%" r="60%"><stop offset="0" stop-color="{ACCENT2}" stop-opacity=".14"/><stop offset="1" stop-color="{ACCENT2}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PANEL}"/><rect width="{W}" height="{H}" fill="url(#g)" opacity=".7"/><rect width="{W}" height="{H}" fill="url(#sp)"/></g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="15.5" fill="none" stroke="{LINE2}"/>
{nums}
<text class="mono" x="{pad}" y="{H-pad+4}" font-size="12" fill="{DIM}">// contributions in the last year · stars &amp; languages from public, non-fork repos</text>
<line x1="{lx-36}" y1="{pad}" x2="{lx-36}" y2="{H-pad}" stroke="{LINE}"/>
<text class="mono" x="{lx}" y="{ly-8}" font-size="11.5" fill="{DIM}" letter-spacing=".6">LANGUAGES</text>
{bar}{legend}"""
    return svg(W, H, body, "GitHub stats")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header())
    token = os.environ.get("GITHUB_TOKEN")
    stats = fetch_stats(token) if token else None
    for p in PROJECTS:
        name = p["repo"].split("/")[1]
        stars = stats["repo_stars"].get(name) if stats else None
        (OUT / f"card-{p['slug']}.svg").write_text(card(p, stars))
    if stats:
        (OUT / "stats.svg").write_text(stats_card(stats))
    print("generated:", sorted(f.name for f in OUT.iterdir()))


if __name__ == "__main__":
    main()
