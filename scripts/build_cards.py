"""Genera las tarjetas SVG del README en assets/.
Uso: pip install fonttools && python scripts/build_cards.py [carpeta de Inter]
El texto se convierte a trazos: GitHub no carga fuentes externas dentro de un SVG."""
import sys
from html import escape
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FD = Path(sys.argv[1] if len(sys.argv) > 1 else "/usr/share/fonts/opentype/inter")
OUT = Path(__file__).resolve().parent.parent / "assets"
F = {}
for k, n in dict(r="Inter-Regular", m="Inter-Medium", b="Inter-SemiBold", d="InterDisplay-Bold").items():
    f = TTFont(FD / f"{n}.otf")
    F[k] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)

BG, FG, MUT = "#171D26", "#F4F6F8", "#A3ADB9"

def width(s, size, w="r"):
    gs, cm, u = F[w]
    return sum(gs[cm[ord(c)]].width for c in s) * size / u

def T(x, y, s, size, fill=FG, w="r", anchor="l", cls=""):
    gs, cm, u = F[w]
    k = size / u
    if anchor == "m": x -= width(s, size, w) / 2
    if anchor == "r": x -= width(s, size, w)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    for c in s:
        g = gs[cm[ord(c)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return f'<path fill="{fill}" {f"class={chr(34)}{cls}{chr(34)}" if cls else ""} d="{pen.getCommands()}"/>'

def R(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'

def chips(x, y, items, fill, fg):
    o = ""
    for s in items:
        w = width(s, 14, "m") + 22
        o += R(round(x, 1), y, round(w, 1), 30, fill, 7) + T(x + 11, y + 20, s, 14, fg, "m")
        x += w + 8
    return o

def save(name, w, h, title, body, css=""):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f'<title>{escape(title)}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
        f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath><g clip-path="url(#c)">{body}</g></svg>', "utf-8")

# ---------- portada ----------
W = 860
dots = ""
for i in range(22):
    for j in range(15):
        r = max(0, (i - 5 + abs(j - 7) * .75) / 21) * 6.2
        if r > .6:
            dots += f'<circle class="d" style="animation-delay:-{(i + j) % 12 * .35:.2f}s" cx="{560 + i * 14}" cy="{12 + j * 17}" r="{r:.1f}"/>'
save("hero.svg", W, 260, "Arturo Báez Solano, IA/ML y Cloud",
     R(0, 0, W, 260, BG) + f'<g fill="{FG}">{dots}</g>' + T(40, 98, "Arturo Báez Solano", 46, FG, "d")
     + T(40, 142, "IA/ML, Cloud y System Design", 22, FG, "m")
     + T(40, 186, "AWS Student Builder Group Leader @ ITVER", 18, MUT)
     + T(40, 213, "Ingeniería en Sistemas Computacionales", 18, MUT),
     "@keyframes p{50%{opacity:.25}}.d{animation:p 4.2s ease-in-out infinite}")

save("links.svg", W, 60, "Mis links: beacons.ai/moco99dev",
     R(0, 0, W, 60, BG) + T(24, 37, "beacons.ai/moco99dev", 18, FG, "b") + T(240, 37, "Todos mis links", 16, MUT) + T(836, 38, "↗", 20, FG, "m", "r"))

# ---------- IRIS ----------
def car(x, y, c, cls, vert=False):
    w, h = (24, 42) if vert else (42, 24)
    return (f'<g class="{cls}">' + R(x, y, w, h, c, 6)
            + f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" fill="none" stroke="#FFD84D" stroke-width="2.5"/></g>')
def light(x, y, a, b):
    return R(x, y, 20, 40, "#11151A", 6) + f'<circle class="{a}" cx="{x+10}" cy="{y+11}" r="6" fill="#FF4D4D"/><circle class="{b}" cx="{x+10}" cy="{y+29}" r="6" fill="#3DDC84"/>'
road = "#2B3038"
iris = (R(0, 0, W, 390, BG) + R(0, 0, W, 300, "#F2542D") + '<g><clipPath id="m"><rect x="500" width="360" height="300"/></clipPath><g clip-path="url(#m)">'
        + R(500, 0, 360, 300, "#C93E1B") + R(500, 110, 360, 80, road) + R(640, 0, 80, 300, road)
        + '<path d="M500 150H640M720 150H860M680 0V110M680 190V300" stroke="#fff" stroke-width="2.5" stroke-dasharray="12 10" opacity=".6"/>'
        + car(560, 158, "#fff", "h") + car(505, 158, "#7CC4FF", "h") + car(688, 215, "#fff", "v", True) + car(688, 275, "#FFB199", "v", True)
        + light(612, 62, "a", "z") + light(728, 198, "z", "a") + '</g></g>'
        + T(36, 82, "Semáforos que ven", 40, "#fff", "d") + T(36, 128, "el tráfico y deciden", 40, "#fff", "d")
        + T(36, 172, "YOLO11m cuenta autos y peatones.", 18, "#fff", "m") + T(36, 197, "Un agente PPO elige la fase del semáforo.", 18, "#fff", "m")
        + chips(36, 236, ["PyTorch", "YOLO11m", "PPO", "CARLA", "CityFlow"], "#fff", "#8F2409")
        + T(24, 336, "IRIS", 22, FG, "b") + T(24, 366, "Sistema inteligente de tráfico con visión por computadora y reinforcement learning", 16, MUT)
        + T(836, 336, "Ver en GitHub ↗", 16, FG, "m", "r"))
save("iris.svg", W, 390, "IRIS: semáforos con visión por computadora y reinforcement learning", iris,
     "@keyframes h{0%{transform:translateX(-120px)}22%,50%{transform:none}80%,100%{transform:translateX(420px)}}"
     "@keyframes v{0%{transform:none}38%,75%{transform:translateY(-360px)}75.1%{transform:translateY(130px)}100%{transform:none}}"
     "@keyframes r{0%,48%{opacity:1}50%,98%{opacity:.18}}@keyframes g{0%,48%{opacity:.18}50%,98%{opacity:1}}"
     ".h{animation:h 8s ease-in-out infinite}.v{animation:v 8s ease-in-out infinite}.a{animation:r 8s infinite}.z{opacity:.18;animation:g 8s infinite}")

# ---------- tarjetas medianas ----------
H = 420
def half(name, title, color, art, desc, css):
    b = R(0, 0, H, 400, BG) + R(0, 0, H, 250, color) + art + R(0, 250, H, 150, BG) + T(22, 290, title, 23, FG, "b")
    for i, l in enumerate(desc):
        assert width(l, 17) < H - 40, l
        b += T(22, 319 + i * 24, l, 17, MUT)
    save(name, H, 400, title + ": " + " ".join(desc), b + T(22, 382, "Ver en GitHub ↗", 16, FG, "m"), css)

pal = ["#C9E265", "#8CC63F", "#4FA23A", "#E8D36A", "#2F7D32"]
cells = "".join(R(24 + i * 47, 24 + j * 41, 43, 37, pal[(i * 3 + j * 2 + i * j) % 5], 5, f'class="c" style="animation-delay:-{(i + j) * .45:.2f}s"') for i in range(8) for j in range(5))
half("agrox.svg", "agroX", "#123D22",
     cells + R(88, 88, 244, 74, "#fff", 12) + T(210, 120, "Gemelo digital", 24, "#123D22", "d", "m") + T(210, 146, "agua, clima y rotaciones", 16, "#123D22", "m", "m"),
     ["Parcelas agrícolas con datos abiertos", "de NASA. FastAPI, React y MapLibre."],
     "@keyframes c{50%{opacity:.35}}.c{animation:c 5s ease-in-out infinite}")

def node(x, y, s, w=136):
    return R(x, y, w, 50, "#fff", 12) + T(x + w / 2, y + 32, s, 19, "#35208F", "b", "m")
agents = ["Claude Code", "Gemini CLI", "Codex", "OpenCode"]
half("openrelay.svg", "OpenRelay", "#5B3DF5",
     '<path d="M160 72H260M328 97V150M328 150H67V172M328 150H163V172M328 150H259V172M328 150H353V172" fill="none" stroke="#C9BEFF" stroke-width="2.5"/>'
     + node(24, 47, "Planner") + node(260, 47, "Executor")
     + '<circle class="q" cx="165" cy="72" r="7" fill="#FFD84D"/>'
     + "".join(R(20 + i * 96, 172, 92, 38, "#35208F", 9, f'class="n" style="animation-delay:{i * .9}s"') + T(66 + i * 96, 196, s, 13.5, "#fff", "m", "m") for i, s in enumerate(agents)),
     ["CLI que coordina agentes de código:", "uno planea, otro ejecuta. TypeScript."],
     "@keyframes q{0%{transform:none}60%,100%{transform:translateX(90px)}}.q{animation:q 1.8s ease-in-out infinite}"
     "@keyframes n{0%,30%,100%{fill:#35208F}12%{fill:#7E63FF}}.n{animation:n 3.6s infinite}")

# La activación (blanca) pierde su componente en la dirección de rechazo (roja)
half("evil-twin.svg", "evil-twin", "#D7DCE2",
     R(24, 24, 372, 202, "#0B0E12", 12) + T(380, 50, "Qwen4-35B-A3B", 14, MUT, "m", "r")
     + '<path d="M80 190H376" stroke="#4A535F" stroke-width="2" stroke-dasharray="5 6"/>'
     + '<g class="x"><path d="M80 190V66" stroke="#FF5C5C" stroke-width="5"/><path d="M80 46l-11 22h22z" fill="#FF5C5C"/>' + T(102, 84, "Dirección de rechazo", 17, "#FF8A8A", "m") + "</g>"
     + '<path class="l" d="M80 190L290 120" stroke="#fff" stroke-width="5" vector-effect="non-scaling-stroke"/><circle class="k" cx="290" cy="120" r="9" fill="#fff"/>'
     + '<path class="o" d="M80 190H290" stroke="#fff" stroke-width="5"/><circle cx="80" cy="190" r="6" fill="#fff"/>' + T(376, 214, "Dirección anulada", 15, "#3DDC84", "m", "r", "o"),
     ["Calculé la dirección de rechazo de", "Qwen4 y la anulé. Local con llama.cpp."],
     "@keyframes x{0%,30%{opacity:1}50%,92%{opacity:.35}100%{opacity:1}}@keyframes l{0%,30%{transform:none}50%,92%{transform:scaleY(0)}100%{transform:none}}"
     "@keyframes k{0%,30%{transform:none}50%,92%{transform:translateY(70px)}100%{transform:none}}@keyframes o{0%,45%{opacity:0}52%,92%{opacity:1}100%{opacity:0}}"
     ".x{animation:x 7s ease-in-out infinite}.l{transform-origin:80px 190px;animation:l 7s ease-in-out infinite}.k{animation:k 7s ease-in-out infinite}.o{animation:o 7s infinite}")

wave = "M-420 0" + "q52.5 -22 105 0t105 0" * 5 + "V80H-420Z"
half("deriva.svg", "Deriva", "#FFC53D",
     f'<g transform="translate(0 200)"><path class="w" d="{wave}" fill="#1479C9"/></g><g transform="translate(0 216)"><path class="w2" d="{wave}" fill="#0B4F8A"/></g>'
     + '<g class="b1">' + R(24, 32, 268, 54, "#fff", 16) + T(44, 66, "¿Quién sabe de Cálculo?", 19, "#2A2000", "m") + "</g>"
     + '<g class="b2">' + R(172, 104, 224, 54, "#2A2000", 16) + T(192, 138, "Yo te explico hoy", 19, "#fff", "m") + "</g>",
     ["Red de apoyo entre estudiantes del", "ITVER. React, NestJS y Supabase."],
     "@keyframes w{to{transform:translateX(420px)}}.w{animation:w 14s linear infinite}.w2{animation:w 9s linear infinite}"
     "@keyframes b1{0%{opacity:0;transform:translateY(10px)}6%,95%{opacity:1;transform:none}100%{opacity:0}}"
     "@keyframes b2{0%,18%{opacity:0;transform:translateY(10px)}25%,95%{opacity:1;transform:none}100%{opacity:0}}"
     ".b1{animation:b1 8s infinite}.b2{animation:b2 8s infinite}")

# ---------- filas ----------
for f, t, d, l in [("claudlings", "ninety9-claudlings", "Mascotas pixel art para tus sesiones de Claude Code", "Rust"),
                   ("pegasus", "Pegasus Agente", "Agente RAG con LangChain, FAISS y Gemini", "Python"),
                   ("usage-bars", "claude-usage-bars", "Barras de uso y contexto en la terminal", "JavaScript"),
                   ("sounds", "claude-sounds", "Un sonido cuando Claude Code termina o te necesita", "JavaScript")]:
    save(f"row-{f}.svg", W, 78, f"{t}: {d}", R(0, 0, W, 78, BG) + T(24, 33, t, 18, FG, "b") + T(24, 59, d, 16, MUT) + T(836, 45, l, 16, MUT, "m", "r"))
