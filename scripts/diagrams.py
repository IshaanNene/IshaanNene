"""Tech stack strip and architecture diagrams. Icons: simple-icons (CC0), in assets/icons."""
import re
from theme import ASSETS, THEMES, line, rect, save, text

W = 880

def icon(name, x, y, size, fill):
    d = re.search(r'<path d="([^"]+)"', (ASSETS / "icons" / f"{name}.svg").read_text()).group(1)
    return f'<path transform="translate({x} {y}) scale({size / 24})" fill="{fill}" d="{d}"/>'

def arrow(c, *pts, col=None, dash=False):
    col = col or c["mut"]
    (x1, y1), (x2, y2) = pts[-2:]
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    a, b = (x2 - 9 * dx - 5 * dy, y2 - 9 * dy - 5 * dx), (x2 - 9 * dx + 5 * dy, y2 - 9 * dy + 5 * dx)
    path = " ".join(f"{x},{y}" for x, y in pts)
    extra = 'stroke-dasharray="5 5"' if dash else ""
    return (f'<polyline points="{path}" fill="none" stroke="{col}" stroke-width="2" {extra}/>'
            f'<polygon points="{x2},{y2} {a[0]},{a[1]} {b[0]},{b[1]}" fill="{col}"/>')

def node(c, x, y, w, h, title, sub="", col=None, ico=None):
    out = rect(x, y, w, h, c["bg"], col or c["mut"], 7, 'stroke-width="2"')
    tx = x + 14
    if ico:
        out += icon(ico, x + 14, y + h / 2 - 12, 24, col or c["ink"])
        tx += 36
    lines = [s for s in sub.split("|") if s]
    top = y + h / 2 + 6 - 10 * len(lines)
    out += text(tx, top, title, 17, c["ink"], weight=600)
    for i, s in enumerate(lines):
        out += text(tx, top + 21 * (i + 1), s, 15, c["mut"])
    return out

def label(c, x, y, s, col=None, anchor="start"):
    return text(x, y, s, 15, col or c["mut"], anchor=anchor)

# ---- tech stack
STACK = [
    ("Languages", [("go", "Go", "#00ADD8"), ("rust", "Rust", None), ("python", "Python", "#3776AB"),
                   ("typescript", "TypeScript", "#3178C6"), ("erlang", "Erlang", "#A90533"), ("c", "C", "#7A8FA6")]),
    ("Data", [("apachekafka", "Kafka", None), ("postgresql", "PostgreSQL", "#4169E1"), ("redis", "Redis", "#FF4438"),
              ("clickhouse", "ClickHouse", "#D9A400"), ("opensearch", "OpenSearch", "#0A84B5"), ("graphql", "GraphQL", "#E10098")]),
    ("Platform", [("kubernetes", "Kubernetes", "#326CE5"), ("docker", "Docker", "#2496ED"), ("helm", "Helm", "#4A6FD0"),
                  ("terraform", "Terraform", "#844FBA"), ("argo", "Argo CD", "#EF7B4D"), ("envoyproxy", "Envoy", "#AC6199")]),
    ("Observability", [("prometheus", "Prometheus", "#E6522C"), ("grafana", "Grafana", "#F46800"),
                       ("jaeger", "Jaeger", "#4FB0C6"), ("opentelemetry", "OpenTelemetry", "#7B7FE0")]),
]

def stack(c):
    out = ""
    for r, (group, items) in enumerate(STACK):
        y = 18 + r * 88
        if r:
            out += line(24, y - 6, W - 24, y - 6, c["line"], 1)
        out += text(28, y + 42, group, 16, c["mut"], weight=600)
        for i, (name, lab, col) in enumerate(items):
            x = 204 + i * 120
            out += icon(name, x - 17, y + 6, 34, col or c["ink"]) + text(x, y + 62, lab, 15, c["ink"], anchor="middle")
    return out

# ---- the missing fsync
def fsync(c):
    def cells(x, y, items):
        out = ""
        for s, w, col, dash in items:
            out += rect(x, y, w, 46, c["bg"], col, 5, 'stroke-width="2"' + (' stroke-dasharray="5 4"' if dash else ""))
            out += text(x + w / 2, y + 29, s, 16, col if dash else c["ink"], mono=True, anchor="middle")
            x += w + 6
        return out
    ok, bad = c["ok"], c["bad"]
    out = text(28, 42, "Before the crash", 18, c["ink"], weight=600) + label(c, 190, 42, "the node reports everything through 3855 as on disk")
    out += label(c, 28, 76, "Old file") + cells(28, 88, [("… 3399", 120, ok, 0), ("3400", 90, ok, 0), ("3401", 90, bad, 1)])
    out += label(c, 440, 76, "New file") + cells(440, 88, [("3402", 90, ok, 0), ("3403 … 3854", 220, ok, 0), ("3855", 90, ok, 0)])
    out += label(c, 340, 160, "never flushed", bad, "end") + label(c, 852, 160, "the only file flushed", ok, "end")
    out += line(28, 184, W - 28, 184, c["line"], 1)
    out += text(28, 220, "After the crash", 18, c["ink"], weight=600) + label(c, 190, 220, "recovery stops at the first gap, so it has to drop the rest")
    out += cells(28, 240, [("… 3399", 120, ok, 0), ("3400", 90, ok, 0), ("gap", 90, bad, 1)])
    out += cells(440, 240, [("3402 … 3855 thrown away", 412, bad, 1)])
    return out + text(28, 322, "One unflushed entry cost the node 455 of them.", 18, bad, weight=600)

# ---- Chronoscope
def chronoscope(c):
    out = node(c, 28, 28, 194, 70, "One seed", "0x8f3a2b1c", c["lead"]) + arrow(c, (222, 63), (262, 63))
    out += node(c, 262, 28, 590, 70, "Single-threaded scheduler", "run one ready task, or jump the clock to the next event", c["lead"])
    out += line(557, 98, 557, 112, c["mut"]) + line(125, 112, 755, 112, c["mut"])
    for i, (t, s) in enumerate([("Network", "drops, reorders,|splits"), ("Disk", "torn writes, lost|unflushed data"),
                                ("Clocks", "skew and drift|on every node"), ("Processes", "crash, freeze,|restart")]):
        x = 28 + i * 210
        out += arrow(c, (x + 97, 112), (x + 97, 134)) + node(c, x, 134, 194, 86, t, s, c["bad"]) + arrow(c, (x + 97, 220), (x + 97, 250))
    out += node(c, 28, 250, 824, 68, "Raft log", "the same code runs here and on real sockets and disks", c["ok"], "rust")
    for i, (t, s) in enumerate([("Clients", "do answers look|right from outside?"), ("Raft rules", "do the logs agree|inside?"),
                                ("Progress", "is anything|stuck?"), ("Durability", "is what was saved|still there?")]):
        x = 28 + i * 210
        out += arrow(c, (x + 97, 318), (x + 97, 348)) + node(c, x, 348, 194, 86, t, s)
    return out

# ---- Meridian
def meridian(c):
    out = node(c, 28, 28, 140, 64, "React app") + arrow(c, (168, 60), (212, 60))
    out += node(c, 212, 28, 262, 64, "Envoy gateway", "checks token, limits rate", c["lead"], "envoyproxy")
    out += arrow(c, (343, 92), (343, 124))
    out += node(c, 28, 124, 446, 96, "8 request-path services", "identity, tenant, user, permission, project,|workflow, issue, agile", c["ok"], "rust")
    out += arrow(c, (251, 220), (251, 256))
    out += rect(28, 256, 446, 142, c["soft"], c["lead"], 9, 'stroke-width="2"') + icon("postgresql", 44, 270, 24, c["ink"])
    out += text(80, 288, "PostgreSQL: one transaction", 17, c["ink"], weight=600)
    out += node(c, 44, 310, 198, 70, "The change", "isolated per tenant") + node(c, 260, 310, 198, 70, "Its event", "in the outbox table", c["lead"])
    out += arrow(c, (458, 345), (510, 345)) + node(c, 510, 313, 112, 64, "Kafka", "", c["lead"], "apachekafka")
    out += line(622, 345, 638, 345, c["mut"]) + line(638, 159, 638, 363, c["mut"])
    for i, (t, s, ic) in enumerate([("Search", "OpenSearch", "opensearch"), ("Live updates", "Redis Streams", "redis"),
                                    ("Analytics", "ClickHouse", "clickhouse"), ("Notifications", "", None)]):
        y = 128 + i * 68
        out += arrow(c, (638, y + 31), (662, y + 31)) + node(c, 662, y, 190, 60, t, s, c["ok"], ic)
    return out + arrow(c, (474, 60), (757, 60), (757, 128), dash=True) + label(c, 616, 48, "searches, dashboards", anchor="middle")

# ---- chess
def alekhine(c):
    out = node(c, 28, 92, 110, 64, "Players") + arrow(c, (138, 124), (176, 124))
    out += node(c, 176, 92, 168, 64, "Gateway", "GraphQL", c["lead"], "go") + arrow(c, (344, 124), (382, 124))
    out += node(c, 382, 92, 178, 64, "Game service", "checks moves", c["ok"], "go") + line(560, 124, 584, 124, c["mut"]) + line(584, 58, 584, 190, c["mut"])
    for y, t, s, ic in [(28, "Engine workers", "Stockfish", "go"), (94, "PostgreSQL", "source of truth", "postgresql"), (160, "Kafka", "post-game analysis", "apachekafka")]:
        out += arrow(c, (584, y + 30), (612, y + 30)) + node(c, 612, y, 240, 60, t, s, None, ic)
    out += arrow(c, (471, 156), (471, 262))
    out += rect(28, 262, 532, 142, c["soft"], c["lead"], 9, 'stroke-width="2"') + icon("erlang", 44, 275, 24, c["ink"])
    out += text(80, 293, "Erlang cluster: one process per live game", 17, c["ink"], weight=600)
    out += node(c, 44, 316, 210, 70, "Node A", "dies mid-game", c["bad"]) + arrow(c, (254, 351), (334, 351), col=c["ok"], dash=True)
    out += node(c, 334, 316, 210, 70, "Node B", "resumes, clock intact", c["ok"])
    out += arrow(c, (612, 292), (560, 292)) + node(c, 612, 262, 240, 60, "Redis", "checkpoints, move stream", None, "redis")
    return out + arrow(c, (732, 322), (732, 344)) + node(c, 612, 344, 240, 60, "Spectators", "one reader per game", c["ok"])

# ---- DebugAssist
def debugassist(c):
    top = [("Bug report", "crash or user|complaint", c["bad"]), ("Evidence", "logs, traces,|flags, commits", None),
           ("Root cause", "every claim|cites evidence", c["lead"]), ("Failing test", "must fail on|the release", c["bad"])]
    bot = [("Pull request", "for a person|to review", c["ok"]), ("Policy gate", "no proof,|no pull request", c["lead"]),
           ("Prove it", "fails without the|fix, passes with", c["ok"]), ("Smallest fix", "the test can't|be edited", None)]
    out = ""
    for i in range(4):
        x = 28 + i * 216
        out += node(c, x, 28, 176, 90, *top[i]) + node(c, x, 178, 176, 90, *bot[i])
        if i < 3:
            out += arrow(c, (x + 176, 73), (x + 216, 73)) + arrow(c, (x + 216, 223), (x + 176, 223))
    out += arrow(c, (790, 118), (790, 178)) + arrow(c, (548, 178), (548, 148), (730, 148), (730, 118), col=c["bad"], dash=True)
    return out + label(c, 536, 153, "up to 3 tries", c["bad"], "end")

GRAPHICS = [
    ("stack", 370, "Tech stack", stack),
    ("fsync", 348, "One unflushed entry at a file boundary made recovery throw away 455 entries", fsync),
    ("arch-chronoscope", 462, "Chronoscope architecture", chronoscope),
    ("arch-meridian", 426, "Meridian architecture", meridian),
    ("arch-alekhine", 432, "Alekhine's Counter-Gambit architecture", alekhine),
    ("arch-debugassist", 296, "DebugAssist pipeline", debugassist),
]

for theme, c in THEMES.items():
    for name, h, title, draw in GRAPHICS:
        save(name, theme, W, h, title, draw(c))
