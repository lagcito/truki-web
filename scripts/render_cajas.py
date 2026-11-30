"""
Fotos de producto de cada juego: la caja de naipes (o el libro) renderizada en 3D, en alta
resolución, con luz, brillo, lomo con el nombre y sombra. Sale como imagen fija con fondo
transparente, así la web muestra una foto nítida en vez de armar el 3D en el navegador.

Lee las tapas de public/img/tapas (las arma importar_juegos.py) y los colores de
src/data/tapas.json. Escribe public/img/cajas/<id>.webp (600 px) y <id>@2x.webp (1200 px).

Uso: python3 scripts/render_cajas.py      (necesita playwright con chromium)
"""
import json
import re
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

WEB = Path(__file__).resolve().parent.parent
TAPAS = WEB / "public" / "img" / "tapas"
SALIDA = WEB / "public" / "img" / "cajas"
COLORES = json.loads((WEB / "src" / "data" / "tapas.json").read_text())
LOGOS = WEB.parent / "marca-assets" / "logo-truki" / "svg"
FUENTE = WEB / "node_modules" / "@fontsource-variable" / "fraunces" / "files" / "fraunces-latin-full-normal.woff2"

PRODUCTOS = (WEB / "src" / "data" / "productos.ts").read_text()
JUEGOS = {m[0]: {"nombre": m[1], "forma": m[2]} for m in
          re.findall(r'id: "([^"]+)", nombre: "([^"]+)",[^\n]*?forma: "([^"]+)"', PRODUCTOS)}

# Productos con foto propia (no son una caja): se usa esa imagen tal cual.
PROPIAS = {"fogon-expansion": WEB.parent / "truki-forge/games/fogon/beta/sobre/sobre_producto.png"}  # el sobre, estilo booster
ANCHO = 520          # ancho del frente en la escena (px CSS); se captura a 3x
PROPORCION = 210 / 148


def claro(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) for i in (1, 3, 5))
    return (0.299 * r + 0.587 * g + 0.114 * b) < 140


def escena(id_, j):
    w, h = ANCHO, round(ANCHO * PROPORCION)
    forma = j["forma"]
    p = round(w * (0.09 if forma == "libro" else 0.18 if forma == "sobres" else 0.34))
    lomo = COLORES.get(id_, "#17171A")
    tinta_lomo = "#F4F1EA" if claro(lomo) else "#17171A"
    logo = (LOGOS / ("truki_horizontal_claro.svg" if claro(lomo) else "truki_horizontal.svg")).as_uri()
    if forma == "libro":
        lado = f"""<div class="cara lado libro"></div>"""
        arriba = """<div class="cara arriba libro"></div>"""
    else:
        lado = f"""<div class="cara lado"><div class="solapa"></div>
          <div class="lomo-txt" style="color:{tinta_lomo}">{j['nombre']}</div>
          <img class="lomo-logo" src="{logo}"></div>"""
        arriba = """<div class="cara arriba"><div class="pliegue"></div></div>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: F; src: url({FUENTE.as_uri()}); font-weight: 100 900; }}
html, body {{ margin: 0; background: transparent; }}
.escena {{ width: {w * 1.9:.0f}px; height: {h * 1.45:.0f}px; display: grid; place-items: center; perspective: 2400px; perspective-origin: 45% -10%; position: relative; }}
.piso {{ position: absolute; left: 50%; top: 50%; width: {w * 1.25:.0f}px; height: {w * .22:.0f}px; transform: translate(-46%, {h * .47:.0f}px); border-radius: 50%;
  background: radial-gradient(closest-side, rgba(0,0,0,.42), rgba(0,0,0,.12) 60%, transparent); filter: blur(10px); }}
.contacto {{ position: absolute; left: 50%; top: 50%; width: {w * 1.02:.0f}px; height: {w * .05:.0f}px; transform: translate(-52%, {h * .495:.0f}px); border-radius: 50%;
  background: radial-gradient(closest-side, rgba(0,0,0,.55), transparent); filter: blur(3px); }}
.caja {{ position: relative; width: {w}px; height: {h}px; transform-style: preserve-3d; transform: rotateX(0deg) rotateY(-28deg); }}
.cara {{ position: absolute; left: 0; top: 0; }}
.frente {{ width: {w}px; height: {h}px; transform: translateZ({p / 2}px); border-radius: 3px; overflow: hidden; }}
.frente img {{ width: 100%; height: 100%; display: block; }}
/* Luz: un brillo diagonal suave, el borde un poco más oscuro y textura de cartulina. */
.frente::after {{ content: ""; position: absolute; inset: 0; border-radius: 3px;
  background: linear-gradient(112deg, rgba(255,255,255,.22) 0%, rgba(255,255,255,.06) 28%, transparent 46%, rgba(0,0,0,.05) 100%);
  box-shadow: inset 0 0 0 1px rgba(0,0,0,.10), inset -10px 0 18px -12px rgba(0,0,0,.35), inset 0 2px 3px rgba(255,255,255,.25); }}
.frente::before {{ content: ""; position: absolute; inset: 0; z-index: 1; opacity: .07; mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E"); }}
.lado {{ width: {p}px; height: {h}px; left: {(w - p) / 2}px; transform: rotateY(90deg) translateZ({w / 2 - .5}px); overflow: hidden;
  background: linear-gradient(90deg, rgba(0,0,0,.42), rgba(0,0,0,.30) 70%, rgba(0,0,0,.38)), {lomo}; border-radius: 2px; }}
.lado .solapa {{ position: absolute; left: 0; right: 0; top: {h * .085:.0f}px; height: 1px; background: rgba(0,0,0,.35); box-shadow: 0 1px 0 rgba(255,255,255,.12); }}
.lomo-txt {{ position: absolute; left: 50%; top: {h * .16:.0f}px; transform: translateX(-50%); white-space: nowrap;
  font-family: F; font-weight: 800; font-variation-settings: "SOFT" 100, "opsz" 72; font-size: {min(p * .3, h * .6 / (len(j['nombre']) * .58)):.0f}px; letter-spacing: .02em; writing-mode: vertical-rl; }}
.lomo-logo {{ position: absolute; left: 50%; bottom: {h * .09:.0f}px; height: {p * .22:.0f}px; transform: translateX(-50%) rotate(90deg); transform-origin: center; opacity: .9; }}
.arriba {{ width: {w}px; height: {p}px; top: {(h - p) / 2}px; transform: rotateX(90deg) translateZ({h / 2 - .5}px);
  background: linear-gradient(rgba(255,255,255,.30), rgba(255,255,255,.14)), {lomo}; border-radius: 2px; }}
.arriba .pliegue {{ position: absolute; left: 0; right: 0; top: 55%; height: 1px; background: rgba(0,0,0,.25); }}
.libro.lado {{ background: linear-gradient(90deg, rgba(0,0,0,.22), rgba(0,0,0,.12)), repeating-linear-gradient(90deg, #F1ECE0 0 1.5px, #DDD5C4 1.5px 2.4px); }}
.libro.arriba {{ background: repeating-linear-gradient(0deg, #F4EFE4 0 1.5px, #E2DACA 1.5px 2.4px); }}
</style></head><body><div class="escena"><div class="piso"></div><div class="contacto"></div>
<div class="caja">{arriba}{lado}<div class="cara frente"><img src="{(TAPAS / f'{id_}@2x.webp').as_uri()}"></div></div>
</div></body></html>"""


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
        nav = pw.chromium.launch(args=["--allow-file-access-from-files"])
        pagina = nav.new_page(device_scale_factor=3, viewport={"width": 1100, "height": 1200})
        for id_, j in JUEGOS.items():
            if id_ in PROPIAS:
                im = Image.open(PROPIAS[id_])
                im = im.crop(im.getbbox())
                for ancho, sufijo in ((600, ""), (1200, "@2x")):
                    im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS).save(SALIDA / f"{id_}{sufijo}.webp", "WEBP", quality=90)
                print(id_, "(foto propia)", im.size)
                continue
            html = Path(tmp) / f"{id_}.html"
            html.write_text(escena(id_, j), encoding="utf-8")
            pagina.goto(html.as_uri())
            pagina.wait_for_timeout(400)
            png = Path(tmp) / f"{id_}.png"
            pagina.locator(".escena").screenshot(path=str(png), omit_background=True)
            im = Image.open(png)
            im = im.crop(im.getbbox())
            for ancho, sufijo in ((600, ""), (1200, "@2x")):
                copia = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
                copia.save(SALIDA / f"{id_}{sufijo}.webp", "WEBP", quality=90)
            print(id_, im.size)
        nav.close()
    tamanos = {p.stem: Image.open(p).size for p in SALIDA.glob("*@2x.webp")}
    (WEB / "src" / "data" / "cajas.json").write_text(json.dumps(
        {k.replace("@2x", ""): {"w": v[0] // 2, "h": v[1] // 2} for k, v in tamanos.items()}, indent=1))


if __name__ == "__main__":
    main()
