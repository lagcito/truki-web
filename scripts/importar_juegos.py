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


def main():
    imagenes()
    DATOS.mkdir(parents=True, exist_ok=True)
    for nombre, contenido in datos().items():
        (DATOS / f"{nombre}.json").write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
        print("datos:", nombre)
    print("imágenes:", ", ".join(sorted(p.stem for p in IMG.glob("*.webp"))))


if __name__ == "__main__":
    main()
