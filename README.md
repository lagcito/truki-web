# truki-web

La web de Truki Games, en el estilo **«La mesa»** (elegido el 2026-11-27): minimalista, con las cartas reales que se abren en abanico y se inclinan en 3D. Es un sitio estático hecho con Astro. Se cobra con
Tiendanube: cada juego y cada combo tiene un link que lo agrega al carrito de la tienda.
Decisiones en `../truki-market/docs/VENTA_ARGENTINA.md`. Estilos comparados: https://claude.ai/artifact/Dh8UFGWKoFDUhLuMcSw5hE (el 4, «Colectivo», queda como posible variación).

**En línea:** https://lagcito.github.io/truki-web/ (GitHub Pages, se publica sola con cada push a `main`).

## Correr

    npm install
    npm run importar   # trae datos e imágenes de ../truki-forge/games (Python + Pillow + pdftoppm)
    npm run dev        # http://localhost:4321
    npm run build      # genera dist/, listo para subir

Requiere Node 22.12 o más nuevo (Astro 6).

## Qué hay

| Ruta | Qué es |
|---|---|
| `/` | Portada con la mano de cartas, los 10 juegos con filtros, 4 minijuegos, combos, cómo se compra y Herencia de regalo |
| `/juegos/<id>` | Un juego: descripción, qué trae, link para llevarlo, minijuego si tiene, combos. Es el destino de los anuncios |
| `/combos/<id>` | Un combo, con todos sus juegos |
| `/lunfardo` | «Palabras en lunfardo y su significado»: las 54 palabras del juego, por tema, y «cómo se dice ___ en lunfardo». Página para SEO |
| `/bondi` | El bondi del día: una palabra por día (igual para todos, hora argentina), con resultado para compartir |

- `src/data/productos.ts`: catálogo, precios y combos. **Acá se cargan los ID de variante de Tiendanube** (`varianteTN`).
- `src/config.ts`: URL de la tienda, Instagram, píxel de Meta, dominio.
- `src/components/minijuegos/`: Lunfardo (se te va el bondi), Pulseada (¿en qué año?), Faro (la guardia de hoy) y Salamanca (tirá la taba). Cada uno tiene el estilo de su juego.
- `src/data/juegos/*.json` y `public/img/`: los genera `npm run importar`. No editarlos a mano.

## SEO

- `sitemap-index.xml` lo genera `@astrojs/sitemap` en cada build.
- `public/robots.txt` sirve recién con dominio propio (Google solo lo lee en la raíz).
- Datos estructurados (schema.org) en `src/data/seo.ts`: Organization y WebSite en la portada, Product en juegos y combos (el precio aparece cuando el producto tiene `varianteTN`), DefinedTermSet en `/lunfardo`.
- Estrategia y datos de búsqueda: `../truki-market/docs/SEO_Y_PUBLICIDAD.md`.

## Pendiente para salir

1. Crear la tienda en Tiendanube (plan Inicial), cargar los 10 juegos y los 4 combos como productos digitales, y poner la URL en `src/config.ts`.
2. Copiar el ID de variante de cada producto en `src/data/productos.ts`. Está en Productos → Más opciones → Compartir link del carrito: es el número al final del link. Mientras falte, el link "llevalo" avisa que todavía no está a la venta.
3. Configurar el 10% de descuento por transferencia en Tiendanube (el ticket de ejemplo lo muestra).
4. Dominio `truki.com.ar`: conectarlo a GitHub Pages (o pasar a Cloudflare Pages). Al cambiar de dirección, actualizar `SITIO` en `src/config.ts` y `site`/`base` en `astro.config.mjs`.
5. Píxel de Meta: poner el ID en `src/config.ts`. La web ya manda `PageView` y `AddToCart`.
6. La yapa: conectar el formulario a un servicio de mails. Hoy no manda nada y lo avisa.
7. Usuario de Instagram en `src/config.ts`.
8. **Lista de espera de la versión impresa** («¿Lo querés en caja?»): crear un Formulario de Google con 4 preguntas de respuesta corta (Mail, Juego, Precio, Página) y cargar su dirección y sus `entry.XXXX` en `LISTA_ESPERA` de `src/config.ts`. Las respuestas caen en la planilla del formulario. Mientras no esté, la ventana avisa que todavía no guarda el mail.
