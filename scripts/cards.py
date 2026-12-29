"""One card per project. Each diagram shows how that system works."""
from theme import THEMES, dot, line, rect, save, text

W, H = 600, 330

def flow(c, x1, y1, x2, y2, col=None):
    return line(x1, y1, x2, y2, col or c["mut"], 2, 'stroke-dasharray="5 5" class="fl"')

def box(c, x, y, w, s, col=None, h=34):
    return rect(x, y, w, h, c["bg"], col or c["mut"], 5, 'stroke-width="2"') + text(x + w / 2, y + h / 2 + 5, s, 15, c["ink"], mono=True, anchor="middle")

def chronoscope(c):
    out = ""
    for i in range(6):
        y, bad = 137 + i * 20, i == 3
        end = 372 if bad else 566
        out += line(112, y, 566, y, c["soft"], 4) + line(112, y, end, y, c["bad"] if bad else c["ok"], 4)
        out += text(34, y + 5, ["0x01", "0x02", "0x03", "0x89", "0x90", "0x91"][i], 15, c["mut"], mono=True)
        for k in range(5):
            x = 140 + (k * 97 + i * 41) % 420
            if x < end - 10:
                out += dot(x, y, 4, c["bg"], c["ok"], 'stroke-width="2"')
        if bad:
            out += dot(end, y, 8, c["bad"]) + text(end + 18, y + 5, "invariant violated", 15, c["bad"], mono=True)
    return out

def meridian(c):
    out = ""
    for i in range(8):
        out += rect(34 + i % 4 * 38, 148 + i // 4 * 38, 30, 30, c["bg"], c["ok"], 5, 'stroke-width="2"')
    out += text(105, 246, "8 request-path", 15, c["mut"], mono=True, anchor="middle")
    out += flow(c, 192, 182, 252, 182) + box(c, 252, 165, 104, "outbox", c["lead"])
    out += text(304, 222, "then Kafka", 15, c["mut"], mono=True, anchor="middle")
    for i, s in enumerate(["search", "realtime", "notification", "analytics"]):
        y = 128 + i * 32
        out += flow(c, 356, 182, 424, y + 13) + box(c, 424, y, 142, s, c["ok"], 26)
    return out

def kaas(c):
    out = ""
    for i, (end, at) in enumerate([(500, 480), (440, 425), (530, 330), (470, 455)]):
        y = 132 + i * 30
        out += text(34, y + 14, f"p{i}", 15, c["mut"], mono=True) + rect(70, y, end - 70, 18, c["soft"])
        out += rect(70, y, at - 70, 18, c["ok"]) + rect(at, y - 4, 4, 26, c["lead"], r=1)
        if i == 2:
            out += text(end + 10, y + 14, "lag", 15, c["lead"], mono=True)
    return out

def chess(c):
    out, s, bx, by = "", 17, 34, 122
    for r in range(8):
        for f in range(8):
            out += rect(bx + f * s, by + r * s, s, s, c["soft"] if (r + f) % 2 == 0 else c["line"], r=0)
    out += rect(bx + 4 * s, by + 4 * s, s, s, c["lead"], r=0) + rect(bx + 5 * s, by + 2 * s, s, s, c["ok"], r=0)
    out += flow(c, 180, 190, 220, 190) + box(c, 220, 173, 92, "gateway")
    out += flow(c, 312, 190, 372, 145) + flow(c, 312, 190, 372, 190) + flow(c, 312, 190, 372, 235)
    for y, s_, col in [(128, "Erlang sessions", c["lead"]), (173, "Stockfish pool", c["ok"]), (218, "Kafka analysis", c["ok"])]:
        out += box(c, 372, y, 194, s_, col)
    return out

def debugassist(c):
    out = ""
    steps = [("crash", c["bad"]), ("root cause", c["mut"]), ("failing test", c["bad"])]
    x = 34
    for i, (s, col) in enumerate(steps):
        w = [96, 142, 158][i]
        out += box(c, x, 138, w, s, col)
        if i < 2:
            out += flow(c, x + w, 155, x + w + 68, 155)
        x += w + 68
    out += flow(c, 487, 172, 487, 212)
    out += box(c, 408, 212, 158, "smallest fix", c["ok"]) + flow(c, 408, 229, 340, 229)
    out += box(c, 198, 212, 142, "policy gate", c["lead"]) + flow(c, 198, 229, 130, 229) + box(c, 34, 212, 96, "PR", c["ok"])
    return out

def streamops(c):
    out = box(c, 34, 150, 96, "topic") + flow(c, 130, 167, 176, 167) + box(c, 176, 150, 104, "validate", c["lead"])
    out += flow(c, 280, 167, 326, 167) + box(c, 326, 150, 80, "total", c["ok"]) + flow(c, 406, 167, 452, 167)
    out += box(c, 452, 150, 114, "Postgres", c["ok"])
    out += flow(c, 228, 184, 228, 222, c["bad"]) + box(c, 158, 222, 140, "dead letters", c["bad"])
    return out

CARDS = [
    ("chronoscope", "Chronoscope", "A Raft log inside a deterministic simulator.", "18 bugs found, 16 fixed. 3,282x faster than real time.", chronoscope),
    ("meridian", "Meridian", "A multi-tenant Jira-style tracker, end to end.", "12 Rust services. 2,959 reads/s on one laptop.", meridian),
    ("kaas", "KaaS", "See, change and move data through Kafka.", "One Go binary. Chaos-tested on every PR.", kaas),
    ("alekhine", "Alekhine's Counter-Gambit", "A distributed chess platform on Kubernetes.", "~18.8k reads/s. Moves at 15 ms p95.", chess),
    ("debugassist", "DebugAssist", "Crash report in, tested pull request out.", "Correct fix in 11 of 15 runs on real OSS bugs.", debugassist),
    ("streamops", "StreamOps", "Draw a Kafka pipeline, then run it on Flink.", "In progress: 2 of 7 milestones built.", streamops),
]

for theme, c in THEMES.items():
    for name, title, desc, fact, draw in CARDS:
        body = (text(34, 56, title, 31, c["ink"], weight=700) + text(34, 90, desc, 21, c["mut"]) + draw(c)
                + line(34, 272, 566, 272, c["line"], 1) + text(34, 303, fact, 19, c["ink"], weight=600))
        save(name, theme, W, H, f"{title}: {desc} {fact}", body,
             "@keyframes fl{to{stroke-dashoffset:-10}}.fl{animation:fl .8s linear infinite}", border=False)
