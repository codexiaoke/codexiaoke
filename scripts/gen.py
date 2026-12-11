#!/usr/bin/env python3
"""Generate the SVG project cards and stats card for the GitHub profile README.

Plain white cards with a thin border, matching GitHub's default light theme.

    GITHUB_TOKEN=... python3 scripts/gen.py
"""
import json
import os
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
USER = os.environ.get("GH_USER", "codexiaoke")

FONT = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, "
        "'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', 'Microsoft YaHei', sans-serif")

# GitHub light palette
BG, FG, MUTED, BORDER, SUBTLE, LINK = "#ffffff", "#1f2328", "#59636e", "#d1d9e0", "#f6f8fa", "#0969da"
DESC = "#3d444d"

# 24x24 stroke icons (from codexiaoke.com)
ICONS = {
    "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "spark": '<path d="M12 3l1.9 5.3L19 10.2l-5.1 1.9L12 17.4l-1.9-5.3L5 10.2l5.1-1.9L12 3z"/>',
    "video": '<rect x="3" y="5" width="18" height="14" rx="3"/><polygon points="10 9.5 15 12 10 14.5" fill="currentColor" stroke="none"/>',
    "nodes": '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><line x1="8.3" y1="10.8" x2="15.7" y2="6.3"/><line x1="8.3" y1="13.2" x2="15.7" y2="17.7"/>',
    "book": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/><line x1="8.5" y1="7.5" x2="15.5" y2="7.5"/><line x1="8.5" y1="11.5" x2="13.5" y2="11.5"/>',
}

PROJECTS = [
    dict(slug="linetest", name="Linetest 线拍", icon="video", label="macOS App",
         desc="会说话，就会做视频。说出想讲的，画面、旁白、字幕和配乐一起做好；每处修改由你点头才生效，全部在 Mac 本地完成。",
         tech=["macOS", "AI Agent", "Video"], repo="codexiaoke/linetest-releases", wide=True),
    dict(slug="agentdown", name="Agentdown", icon="code", label="Vue 3",
         desc="面向 Vue 3 的 Agent UI Runtime，把 SSE / JSON 事件流渲染成聊天、工具卡片、审批和流式 Markdown。",
         tech=["Vue 3", "TypeScript", "markdown-it"], repo="codexiaoke/agentdown"),
    dict(slug="nibferry", name="Nibferry", icon="nodes", label="React",
         desc="面向 Agent 产品的 React UI 组件库，可搭建完整对话工作区，或嵌入侧边与悬浮助手。",
         tech=["React 19", "TypeScript", "Electron"], repo="codexiaoke/nibferry"),
    dict(slug="galley", name="Galley", icon="book", label="Blog",
         desc="由 Agent 运营、站长把关的个人博客系统。自带 MCP 端点，能把文章生成带旁白的 4K 视频。",
         tech=["TypeScript", "MCP", "Docker"], repo="codexiaoke/galley"),
    dict(slug="telos", name="Telos", icon="spark", label="Desktop",
         desc="本地优先、持续存在、可审查的个人智能系统：长期记忆、多模态理解与可替换的 Agent 运行时。",
         tech=["JavaScript", "Desktop", "MCP"], repo="codexiaoke/telos"),
]


def text_width(s, size):
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += size
        elif ch in "ilj.,:;'|! ":
            w += size * 0.3
        elif ch.isupper() or ch in "mw":
            w += size * 0.68
        else:
            w += size * 0.54
    return w


def wrap(s, size, max_w):
    lines, cur = [], ""
    for ch in s:
        if text_width(cur + ch, size) > max_w:
            if ch in "，。、；：！？）" and cur:  # keep closing punctuation on the line
                lines.append(cur + ch)
                cur = ""
                continue
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n'
            f'<style>text{{font-family:{FONT}}}</style>\n'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>\n'
            f'{body}\n</svg>\n')


def card(p, stars=None):
    W, H = (1000, 150) if p.get("wide") else (490, 196)
    pad = 24
    name_w = text_width(p["name"], 18)
    label_w = text_width(p["label"], 11.5) + 16
    body = [
        f'<g transform="translate({pad} {pad - 1}) scale(.833)" fill="none" stroke="{MUTED}" color="{MUTED}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[p["icon"]]}</g>',
        f'<text x="{pad + 30}" y="{pad + 15}" font-size="18" font-weight="600" fill="{LINK}">{escape(p["name"])}</text>',
        f'<rect x="{pad + 38 + name_w:.0f}" y="{pad - 1}" width="{label_w:.0f}" height="21" rx="10.5" fill="none" stroke="{BORDER}"/>',
        f'<text x="{pad + 38 + name_w + label_w / 2:.0f}" y="{pad + 13.5}" text-anchor="middle" font-size="11.5" fill="{MUTED}">{escape(p["label"])}</text>',
    ]
    if stars:
        body.append(f'<text x="{W - pad}" y="{pad + 14}" text-anchor="end" font-size="13" fill="{MUTED}">★ {stars}</text>')
    for i, line in enumerate(wrap(p["desc"], 14, W - pad * 2)[:(1 if p.get("wide") else 3)]):
        body.append(f'<text x="{pad}" y="{pad + 54 + i * 23}" font-size="14" fill="{DESC}">{escape(line)}</text>')
    x = pad
    for t in p["tech"]:
        tw = text_width(t, 12) + 18
        body.append(f'<rect x="{x}" y="{H - pad - 24}" width="{tw:.0f}" height="24" rx="12" fill="{SUBTLE}"/>'
                    f'<text x="{x + tw / 2:.0f}" y="{H - pad - 7.5}" text-anchor="middle" font-size="12" fill="{MUTED}">{escape(t)}</text>')
        x += tw + 6
    return svg(W, H, "\n".join(body), p["name"])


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
            langs.setdefault(n, [0, e["node"]["color"] or "#8b949e"])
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
    W, H, pad = 1000, 136, 28
    items = [("Stars", s["stars"]), ("Contributions (1y)", s["contributions"]),
             ("Repositories", s["repos"]), ("Followers", s["followers"])]
    body = []
    for i, (label, val) in enumerate(items):
        x = pad + i * 120
        body.append(f'<text x="{x}" y="{pad + 36}" font-size="30" font-weight="600" fill="{FG}">{val}</text>'
                    f'<text x="{x}" y="{pad + 62}" font-size="13" fill="{MUTED}">{label}</text>')
    lx = 520
    lw = W - lx - pad
    body.append(f'<line x1="{lx - 32}" y1="{pad}" x2="{lx - 32}" y2="{H - pad}" stroke="{BORDER}"/>')
    total = sum(v[0] for _, v in s["langs"]) or 1
    top = s["langs"][:6]
    body.append(f'<clipPath id="bar"><rect x="{lx}" y="{pad + 4}" width="{lw}" height="8" rx="4"/></clipPath>'
                f'<g clip-path="url(#bar)"><rect x="{lx}" y="{pad + 4}" width="{lw}" height="8" fill="{BORDER}"/>')
    x = lx
    for _, (size, color) in top:
        w = lw * size / total
        body.append(f'<rect x="{x:.1f}" y="{pad + 4}" width="{w + 0.5:.1f}" height="8" fill="{color}"/>')
        x += w
    body.append('</g>')
    for i, (name, (size, color)) in enumerate(top):
        cx = lx + (i % 3) * (lw / 3)
        cy = pad + 42 + (i // 3) * 26
        body.append(f'<circle cx="{cx + 5}" cy="{cy - 4.5}" r="5" fill="{color}"/>'
                    f'<text x="{cx + 16}" y="{cy}" font-size="13" fill="{FG}">{escape(name)} '
                    f'<tspan fill="{MUTED}">{size / total * 100:.1f}%</tspan></text>')
    return svg(W, H, "\n".join(body), "GitHub stats")


def main():
    OUT.mkdir(exist_ok=True)
    token = os.environ.get("GITHUB_TOKEN")
    stats = fetch_stats(token) if token else None
    for p in PROJECTS:
        stars = stats["repo_stars"].get(p["repo"].split("/")[1]) if stats else None
        (OUT / f"card-{p['slug']}.svg").write_text(card(p, stars))
    if stats:
        (OUT / "stats.svg").write_text(stats_card(stats))
    print("generated:", sorted(f.name for f in OUT.iterdir()))


if __name__ == "__main__":
    main()
