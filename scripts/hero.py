"""Hero: a five-node Raft cluster that loses a follower, keeps committing, and catches it up."""
from math import cos, pi, sin
from theme import THEMES, dot, line, rect, save, text

LOOP, DOWN, UP, N = 14.0, 3.6, 7.6, 20
pct = lambda t: f"{t / LOOP * 100:.2f}%"

for theme, c in THEMES.items():
    frames, body = {}, []

    def appear(t):
        key = f"f{round(t * 100)}"
        frames[key] = (f"@keyframes {key}{{0%,{pct(t)}{{opacity:0}}{pct(t + .15)},95%{{opacity:1}}100%{{opacity:0}}}}"
                       f".{key}{{animation:{key} {LOOP}s linear infinite}}")
        return key

    body += [text(56, 128, "Ishaan Nene", 68, c["ink"], weight=700, extra='letter-spacing="-1.5"'),
             text(58, 186, "I build distributed systems,", 30, c["ink"]),
             text(58, 226, "then try to break them.", 30, c["ink"]),
             text(58, 286, "Go, Rust, Python, TypeScript, Erlang, C/C++", 20, c["mut"])]
    states = [("s1", "5/5 up, committing", c["ok"]), ("s2", "n4 down, 4/5 still a quorum", c["bad"]),
              ("s3", "n4 back, replaying its log", c["lead"])]
    for cls, s, col in states:
        body.append(f'<g class="{cls}">' + dot(66, 387, 6, col) + text(84, 394, s, 20, c["ink"], mono=True) + "</g>")

    cx, cy, r = 900, 158, 100
    pos = [(round(cx + r * 1.5 * sin(2 * pi * i / 5)), round(cy - r * cos(2 * pi * i / 5))) for i in range(5)]
    lx, ly = pos[0]
    css = ""
    for i, (x, y) in enumerate(pos[1:], 1):
        g = line(lx, ly, x, y, c["line"], 2)
        g += dot(lx, ly, 5, c["lead"], extra=f'class="p{i}"')
        css += (f"@keyframes p{i}{{0%{{transform:none;opacity:1}}45%{{transform:translate({x - lx}px,{y - ly}px);opacity:1}}"
                f"50%,100%{{transform:translate({x - lx}px,{y - ly}px);opacity:0}}}}.p{i}{{animation:p{i} 1s linear infinite}}")
        body.append(f'<g class="{"n4" if i == 3 else ""}">{g}</g>')
    for i, (x, y) in enumerate(pos):
        col = c["lead"] if i == 0 else c["ok"]
        body.append(f'<g class="{"n4" if i == 3 else ""}">' + dot(x, y, 25, c["bg"], col, 'stroke-width="3"')
                    + text(x, y + 6, f"n{i + 1}", 18, c["ink"], mono=True, anchor="middle") + "</g>")
    body.append(text(lx + 38, ly + 6, "leader", 17, c["lead"], mono=True))

    for row in range(5):
        y = 316 + row * 21
        body.append(text(640, y + 13, f"n{row + 1}", 16, c["mut"], mono=True))
        late = 0
        for k in range(N):
            t = .5 + k * .5
            if row:
                t += .15
            if row == 3 and t >= DOWN:  # replay in order: a Raft log never has gaps
                t = late = max(t, UP + .2, late + .13)
            x = 680 + k * 23
            body.append(rect(x, y, 19, 15, c["soft"]))
            body.append(rect(x, y, 19, 15, c["lead"] if row == 0 else c["ok"], extra=f'class="{appear(t)}"'))

    a, b, d = pct(DOWN), pct(UP), pct(UP + 1.5)
    step = lambda n, on, off: f"@keyframes {n}{{0%{{opacity:{int(on == 0)}}}{pct(on)}{{opacity:1}}{pct(off)}{{opacity:0}}100%{{opacity:0}}}}"
    css += (f"@keyframes n4{{0%,{a}{{opacity:1}}{pct(DOWN + .2)},{b}{{opacity:.2}}{pct(UP + .2)},100%{{opacity:1}}}}"
            f".n4{{animation:n4 {LOOP}s linear infinite}}.s2,.s3{{opacity:0}}"
            f"@keyframes s1{{0%{{opacity:1}}{a}{{opacity:0}}{d}{{opacity:1}}100%{{opacity:1}}}}"
            f"{step('s2', DOWN, UP)}{step('s3', UP, UP + 1.5)}"
            f"@keyframes s2z{{}}"
            f".s1,.s2,.s3{{animation-duration:{LOOP}s;animation-iteration-count:infinite;animation-timing-function:step-end}}"
            ".s1{animation-name:s1}.s2{animation-name:s2}.s3{animation-name:s3}")
    css = css.replace("@keyframes s2z{}", "") + "".join(frames.values())
    save("hero", theme, 1200, 450, "Ishaan Nene. A five-node Raft cluster loses a follower, keeps committing with a quorum, then catches it up.",
         "".join(body), css)
