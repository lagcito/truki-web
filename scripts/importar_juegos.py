"""
Importa a la web los datos reales de los juegos (truki-forge/games).

- src/data/juegos/*.json: contenido de los minijuegos (Lunfardo, Pulseada, Faro, Salamanca).
- public/img/*.webp: una carta o portada por juego para el estante.

Correr cada vez que cambie un juego en truki-forge:

    npm run importar
"""
import csv
import importlib.util
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

WEB = Path(__file__).resolve().parent.parent
GAMES = WEB.parent / "truki-forge" / "games"
IMG = WEB / "public" / "img"
DATOS = WEB / "src" / "data" / "juegos"


def cargar_modulo(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def formato_precio(precio, moneda):
    # Misma regla que truki-forge/games/pulseada/generar_pulseada.py
    p = float(precio)
    if moneda == "₳" or p >= 1000:
        txt = f"{p:,.0f}"
    elif p >= 100:
        txt = f"{p:,.2f}".rstrip("0").rstrip(".") if p != int(p) else f"{p:,.0f}"
    else:
        txt = f"{p:,.2f}"
    return txt.replace(",", "X").replace(".", ",").replace("X", ".")


def datos():
    lunfardo = [
        dict(p=r["palabra"], m=r["mazo"], d=r["definicion"], e=r["ejemplo"])
        for r in csv.DictReader(open(GAMES / "lunfardo" / "lunfardo_cartas.csv", encoding="utf-8"))
    ]
    pulseada = [
        dict(n=r["producto"], y=int(r["anio"]), m=r["moneda"],
             p=formato_precio(r["precio"], r["moneda"]), c=r["categoria"], era=r["era"])
        for r in csv.DictReader(open(GAMES / "pulseada" / "pulseada_cartas.csv", encoding="utf-8"))
    ]
    faro = cargar_modulo(GAMES / "faro" / "guardias.py", "faro_guardias")
    sal = cargar_modulo(GAMES / "salamanca" / "noches.py", "salamanca_noches")
    noches = [
        dict(palo=palo, n=num, t=v[0], txt=v[1], s=v[2], c=v[3], brava=(palo, num) in sal.BRAVAS)
        for (palo, num), v in sal.NOCHES.items()
    ]
    return dict(
        lunfardo=lunfardo,
        pulseada=pulseada,
        faro=dict(cielos={k: v["nombre"] for k, v in faro.CIELOS.items()},
                  guardias={k: [list(g) for g in v] for k, v in faro.GUARDIAS.items()}),
        salamanca=dict(palos={k: v["lugar"] for k, v in sal.PALOS.items()}, noches=noches),
    )


IMAGENES = {
    "lunfardo": "lunfardo/output/cartas/A01_chirimbolo.png",
    "pulseada": "pulseada/output/cartas/P012_frente.png",
    "herencia": "herencia/output/cartas/22_objeto.png",
    "mudanza": "mudanza/output/cartas/D01.png",
    "consorcio": "consorcio/output/cartas/P01.png",
    "sabotaje": "sabotaje/output/cartas/R_Saboteador.png",
    "fogon": "fogon/beta/output/B005_Historias.png",
}
PORTADAS = {  # primera página del PDF
    "escape": "escape/escape_imprimible.pdf",
    "faro": "faro/faro.pdf",
    "salamanca": "salamanca/salamanca.pdf",
}


def imagenes():
    IMG.mkdir(parents=True, exist_ok=True)
    fuentes = {k: GAMES / v for k, v in IMAGENES.items()}
    with tempfile.TemporaryDirectory() as tmp:
        for k, pdf in PORTADAS.items():
            base = Path(tmp) / k
            subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "150", "-png",
                            "-singlefile", str(GAMES / pdf), str(base)], check=True)
            fuentes[k] = base.with_suffix(".png")
        for k, src in fuentes.items():
            im = Image.open(src).convert("RGB")
            if k == "escape":  # la portada es una hoja A4: nos quedamos con la parte de arriba
                w, h = im.size
                im = im.crop((0, 0, w, int(w * 1.36)))
            for ancho, sufijo in ((440, ""), (880, "@2x")):
                copia = im.copy()
                copia.thumbnail((ancho, int(ancho * 1.4)), Image.LANCZOS)
                copia.save(IMG / f"{k}{sufijo}.webp", "WEBP", quality=82)


# Tapas (2026-11-30): el frente de cada juego como caja de naipes o libro.
# Sale de la portada del manual (A5, la misma proporción que una caja de cartas). Se tapa
# la franja de abajo («Manual del jugador» y la marca vieja) y se pone el sello de Truki.
TAPA_PROPORCION = 210 / 148  # alto / ancho (A5)
TAPAS = {
    "lunfardo": "lunfardo/lunfardo_manual.pdf",
    "pulseada": "pulseada/pulseada_manual.pdf",
    "herencia": "herencia/tapa_web.png",     # tapa propia (arte humor, 2026-12-01); ya trae título y firma
    "mudanza": "mudanza/mudanza_manual.pdf",
    "consorcio": "consorcio/consorcio_manual.pdf",
    "sabotaje": "sabotaje/sabotaje_manual.pdf",
    "faro": "faro/faro.pdf",              # libros: la tapa entera, tal cual
    "salamanca": "salamanca/salamanca.pdf",
    "escape": "escape/escape_imprimible.pdf",
    "fogon": "fogon/assets-fuente/Archivos finales/Caja/Caja V3 normal.pdf",  # la versión clara
    "chusma": "chusma/portada/portada_caso1.png",       # ya viene en proporción A5 (render.py)
    "fogon-expansion": None,                            # sale de la tapa de Fogón con una banda
}
LIBROS = {"faro", "salamanca"}
SELLOS = WEB.parent / "marca-assets" / "logo-truki" / "png"


def tapas():
    """public/img/tapas/<id>.webp (y @2x) + src/data/tapas.json con el color del lomo."""
    dest = IMG / "tapas"
    dest.mkdir(parents=True, exist_ok=True)
    colores = {}
    with tempfile.TemporaryDirectory() as tmp:
        for k, src in TAPAS.items():
            if src is None:
                continue
            src = GAMES / src
            if src.suffix == ".pdf":
                base = Path(tmp) / k
                subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "200", "-png",
                                "-singlefile", str(src), str(base)], check=True)
                src = base.with_suffix(".png")
            im = Image.open(src).convert("RGB")
            if k in ("chusma", "herencia"):  # ya vienen terminadas, con la firma puesta
                pass
            elif k == "fogon":
                im = tapa_fogon(im)
            elif k == "escape":
                im = tapa_escape(im)
            elif k not in LIBROS:
                im = tapa_manual(im)
            borde = im.crop((0, 0, max(4, im.width // 40), im.height)).resize((1, 1), Image.LANCZOS)
            colores[k] = "#%02X%02X%02X" % borde.getpixel((0, 0))
            for ancho, sufijo in ((440, ""), (880, "@2x")):
                copia = im.resize((ancho, round(ancho * TAPA_PROPORCION)), Image.LANCZOS)
                copia.save(dest / f"{k}{sufijo}.webp", "WEBP", quality=86)
        # Sobre de expansión de Fogón: la tapa de Fogón con una banda «+100 preguntas».
        base = Image.open(dest / "fogon@2x.webp").convert("RGB")
        im = tapa_expansion(base)
        colores["fogon-expansion"] = colores["fogon"]
        for ancho, sufijo in ((440, ""), (880, "@2x")):
            im.resize((ancho, round(ancho * TAPA_PROPORCION)), Image.LANCZOS).save(dest / f"fogon-expansion{sufijo}.webp", "WEBP", quality=86)
    (WEB / "src" / "data" / "tapas.json").write_text(json.dumps(colores, indent=1), encoding="utf-8")
    print("tapas:", ", ".join(sorted(colores)))


def sello(tapa, alto_mm=6.0, desde_abajo_mm=15.0):
    """Pega el logo de Truki chico, centrado abajo, claro u oscuro según el fondo."""
    w, h = tapa.size
    mm = h / 210
    fondo = tapa.getpixel((w // 2, int(h - 22 * mm)))
    claro = sum(fondo[:3]) / 3 < 128
    logo = Image.open(SELLOS / ("truki_horizontal_claro.png" if claro else "truki_horizontal.png"))
    alto = int(alto_mm * mm)
    logo = logo.resize((int(logo.width * alto / logo.height), alto), Image.LANCZOS)
    tapa.paste(logo, ((w - logo.width) // 2, int(h - desde_abajo_mm * mm - alto)), logo)
    return tapa


def tapa_manual(im):
    """Portada A5 del manual: se borra la franja de «Manual del jugador» y la marca, y va el sello."""
    from PIL import ImageDraw
    w, h = im.size
    mm = h / 210
    fondo = im.getpixel((w // 2, int(h - 22.5 * mm)))
    ImageDraw.Draw(im).rectangle((int(14 * mm), int(h - 34.8 * mm), int(w - 14 * mm), int(h - 9 * mm)), fill=fondo)
    return sello(im)


def tapa_fogon(im):
    """Fogón tiene caja real (versión clara, «Caja V3 normal.pdf», A3 a 200 dpi). Se recorta el
    frente del troquel, se endereza y se lleva a la proporción de caja de naipes: el marco
    dibujado se estira por los costados y el fuego con el título se agranda al centro."""
    from PIL import ImageChops
    p = im.crop((975, 500, 1490, 1215)).rotate(-90, expand=True)
    p = p.crop((1, 0, p.width - 3, p.height))  # afuera la línea roja del troquel
    w, h = p.size
    crema = p.getpixel((w // 2, 8))
    alto = round(w * TAPA_PROPORCION)
    esq, arriba, abajo = 90, 28, 40
    t = Image.new("RGB", (w, alto), crema)
    adentro = p.crop((95, 36, w - 95, h - abajo))
    caja = ImageChops.difference(adentro, Image.new("RGB", adentro.size, crema)).convert("L").point(lambda v: 255 if v > 40 else 0).getbbox()
    arte = adentro.crop(caja)
    esc = w * 0.66 / arte.width
    arte = arte.resize((round(arte.width * esc), round(arte.height * esc)), Image.LANCZOS)
    t.paste(arte, ((w - arte.width) // 2, (alto - arte.height) // 2))
    for x0, x1 in ((0, 45), (w - 45, w)):  # costados del marco, estirados
        t.paste(p.crop((x0, 84, x1, 85)).resize((x1 - x0, alto)), (x0, 0))
    t.paste(p.crop((esq, 0, w - esq, arriba)), (esq, 0))
    t.paste(p.crop((esq, h - abajo, w - esq, h)), (esq, alto - abajo))
    for x in (0, w - esq):
        t.paste(p.crop((x, 0, x + esq, esq)), (x, 0))
        t.paste(p.crop((x, h - esq, x + esq, h)), (x, alto - esq))
    return t


def tapa_expansion(base):
    """Fogón + sello redondo «+100 preguntas» y la palabra EXPANSIÓN debajo del título."""
    from PIL import ImageDraw, ImageFont
    w, h = base.size
    ruta = WEB / "node_modules/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2"

    def fuente(tam):
        fo = ImageFont.truetype(str(ruta), tam)
        try:
            fo.set_variation_by_axes([144, 900, 100, 0])
        except Exception:
            pass
        return fo
    naranja, crema = (232, 96, 60), (255, 249, 234)
    lienzo = base.copy()
    d = ImageDraw.Draw(lienzo)
    # sello
    r = int(w * 0.17)
    cx, cy = int(w * 0.76), int(h * 0.23)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=naranja)
    d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], outline=crema, width=4)
    d.text((cx, cy - r * 0.12), "+100", font=fuente(int(r * 0.62)), fill=crema, anchor="mm")
    d.text((cx, cy + r * 0.42), "preguntas", font=fuente(int(r * 0.24)), fill=crema, anchor="mm")
    # banda abajo
    by = int(h * 0.855)
    d.rectangle([int(w * 0.12), by, int(w * 0.88), by + int(h * 0.06)], fill=naranja)
    d.text((w // 2, by + int(h * 0.03)), "SOBRE DE EXPANSIÓN", font=fuente(int(h * 0.034)), fill=crema, anchor="mm")
    return lienzo


def tapa_escape(im):
    """Encabezado bordó de la portada + una caja fuerte dibujada, en el tamaño de tapa."""
    from PIL import ImageDraw
    w, h = im.size
    # El encabezado ocupa la franja de color de arriba: se busca dónde termina.
    fondo = im.getpixel((w // 2, 10))
    y = 10
    while y < h and sum(abs(a - b) for a, b in zip(im.getpixel((5, y)), fondo)) < 40:
        y += 1
    cabeza = im.crop((0, 0, w, y))
    alto = int(w * TAPA_PROPORCION)
    tapa = Image.new("RGB", (w, alto), fondo)
    tapa.paste(cabeza, (0, int(alto * 0.04)))
    d = ImageDraw.Draw(tapa)
    crema = (242, 233, 214)
    lado = int(w * 0.5)
    x0 = (w - lado) // 2
    y0 = int(alto * 0.04) + y + (alto - int(alto * 0.04) - y - lado) // 2 - int(alto * 0.05)
    g = max(4, w // 120)
    d.rounded_rectangle((x0, y0, x0 + lado, y0 + lado), radius=lado // 12, outline=crema, width=g)
    d.rounded_rectangle((x0 + lado // 10, y0 + lado // 10, x0 + lado * 9 // 10, y0 + lado * 9 // 10), radius=lado // 18, outline=crema, width=g // 2 + 1)
    cx, cy, r = x0 + lado // 2, y0 + lado // 2, lado // 5
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=crema, width=g)
    for i in range(12):
        import math
        a = i * math.pi / 6
        d.line((cx + math.cos(a) * r * .7, cy + math.sin(a) * r * .7, cx + math.cos(a) * r * .9, cy + math.sin(a) * r * .9), fill=crema, width=max(2, g // 2))
    d.line((cx, cy, cx, cy - r * .55), fill=crema, width=g)
    d.rectangle((x0 + lado * 8 // 10 - g, cy - lado // 8, x0 + lado * 8 // 10 + g, cy + lado // 8), fill=crema)
    return sello(tapa)


def main():
    imagenes()
    tapas()
    DATOS.mkdir(parents=True, exist_ok=True)
    for nombre, contenido in datos().items():
        (DATOS / f"{nombre}.json").write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
        print("datos:", nombre)
    print("imágenes:", ", ".join(sorted(p.stem for p in IMG.glob("*.webp"))))


if __name__ == "__main__":
    main()
