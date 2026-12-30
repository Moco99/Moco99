"""Envuelve los PNG de imgs/ en SVG animados (brillo y flotación) en assets/badges/.
Uso: pip install pillow && python scripts/build_badges.py"""
import base64, io
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "badges"
OUT.mkdir(parents=True, exist_ok=True)
ORDER = ["aws-certified-cloud-practitioner", "aws-certified-ai-practitioner", "OCI26AICFA", "badge-rag-agente-ia",
         "aws-microcredential-mlops", "aws-microcredential-agentic-ai",
         "aws-sbg-leader-badge", "aws-sbg-spark-badge", "aws-sbg-ignite-badge", "aws-sbg-surge-badge"]
S, M = 280, 12  # lienzo y margen para flotar

for i, n in enumerate(ORDER):
    im = Image.open(ROOT / "imgs" / f"{n}.png").convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
    im.thumbnail((S - 2 * M, S - 2 * M), Image.LANCZOS)
    k = (S - 2 * M) / max(im.size)  # todos ocupan lo mismo aunque el PNG sea chico
    w, h = round(im.width * k), round(im.height * k)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    src = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    x, y = (S - w) / 2, (S - h) / 2
    pos = f'x="{x:g}" y="{y:g}" width="{w}" height="{h}"'
    d = i * .35
    (OUT / f"{n}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}"><style>'
        '@keyframes f{50%{transform:translateY(-9px)}}@keyframes s{0%,55%{transform:translateX(-340px)}85%,100%{transform:translateX(340px)}}'
        f'.f{{animation:f 4.5s ease-in-out -{d:.2f}s infinite}}.s{{transform:translateX(-340px);animation:s 5s ease-in-out {d:.2f}s infinite}}'
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
        '<defs><linearGradient id="g"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<image id="i" {pos} href="{src}"/><mask id="m" style="mask-type:alpha"><use href="#i"/></mask></defs>'
        f'<g class="f"><use href="#i"/><g mask="url(#m)"><g class="s"><rect x="90" y="-60" width="100" height="400" fill="url(#g)" transform="rotate(20 140 140)"/></g></g></g></svg>', "utf-8")
