"""Shared colours and helpers for the SVGs in assets/. Standard library only."""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
THEMES = {
    "dark": dict(bg="#0d1117", line="#30363d", ink="#e6edf3", mut="#9aa4af",
                 lead="#f0b34a", ok="#3fb6a8", bad="#f0716a", soft="#1b222b"),
    "light": dict(bg="#ffffff", line="#d1d9e0", ink="#1b2128", mut="#59636e",
                  lead="#b06a00", ok="#11786c", bad="#c23b33", soft="#eef1f3"),
}

def text(x, y, s, size, fill, *, mono=False, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

def rect(x, y, w, h, fill="none", stroke="none", r=3, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'

def line(x1, y1, x2, y2, stroke, w=2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}" {extra}/>'

def dot(x, y, r, fill, stroke="none", extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'

def save(name, theme, w, h, title, body, css="", border=True):
    c = THEMES[theme]
    css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f'<title>{escape(title)}</title><style>{css}</style>'
        + rect(1, 1, w - 2, h - 2, c["bg"] if border else "none", c["line"] if border else "none", 12) + body + "</svg>\n")
