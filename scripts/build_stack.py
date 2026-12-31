"""Genera un icono animado por tecnología en assets/stack/ a partir de logos/.
Uso: pip install fonttools && python scripts/build_stack.py [carpeta de Inter]"""
import re
from build_cards import OUT, BG, FG, T, R, width

LOGOS = OUT.parent / "logos"
# archivo, nombre visible, color (solo para logos de un color)
STACK = [("python", "Python", ""), ("javascript", "JavaScript", ""), ("typescript", "TypeScript", ""), ("java", "Java", ""),
         ("pytorch", "PyTorch", ""), ("tensorflow", "TensorFlow", ""), ("huggingface", "Hugging Face", "#FFD21E"),
         ("langchain", "LangChain", "#8FE3CF"), ("langgraph", "LangGraph", "#8FE3CF"),
         ("fastapi", "FastAPI", ""), ("nestjs", "NestJS", ""), ("spring", "Spring Boot", ""), ("nextdotjs", "Next.js", "#FFFFFF"), ("vitejs", "Vite", ""),
         ("amazonwebservices", "AWS", ""), ("oracle", "OCI", ""), ("docker", "Docker", "")]
W = 100

for i, (f, name, color) in enumerate(STACK):
    s = (LOGOS / f"{f}.svg").read_text("utf-8")
    s = re.sub(r"<\?xml.*?\?>|<!DOCTYPE.*?>|<!--.*?-->|<title>.*?</title>", "", s, flags=re.S).strip()
    if f == "amazonwebservices":
        s = re.sub("#252f3e", "#FFFFFF", s, flags=re.I)  # el texto oscuro no se ve sobre la tarjeta
    L = 76 if f == "oracle" else 44  # el logo de Oracle es muy ancho
    root = re.sub(r'\s(?:x|y|width|height|role)="[^"]*"', "", s[:s.index(">")])
    s = f'{root} x="{(W - L) / 2:g}" y="{38 - L / 2:g}" width="{L}" height="{L}"' + (f' fill="{color}"' if color else "") + s[s.index(">"):]
    assert width(name, 13, "m") < W - 8, name
    (OUT / "stack").mkdir(exist_ok=True)
    (OUT / "stack" / f"{f}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {W}" width="{W}" height="{W}" role="img"><title>{name}</title>'
        '<style>@keyframes b{0%,24%,100%{transform:none}12%{transform:translateY(-6px)}}'
        f'.b{{animation:b 5.1s ease-in-out {i * .3:.1f}s infinite}}@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>'
        + R(2, 2, W - 4, W - 4, BG, 14) + f'<g class="b">{s}</g>' + T(W / 2, 84, name, 13, FG, "m", "m") + "</svg>", "utf-8")
