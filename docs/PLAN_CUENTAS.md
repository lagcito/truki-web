# Cuentas, base de datos y panel: plan (2026-11-30)

Pedido de Gonzalo: base de datos y usuarios en la web.
- **Socios:** un panel con las ventas y los usuarios.
- **Clientes:** una cuenta para descargar lo que compraron, con contenido especial y bien
  gamificada.

## Por qué ahora sí

`truki-market/docs/FIDELIZACION.md` recomendaba no hacer cuentas propias al principio. Lo que
cambia: si se cobra con **Mercado Pago directo** (el plan de lanzamiento), igual hace falta un
servidor que reciba el aviso de pago y entregue el PDF. Ese mismo servidor puede guardar el
pedido, crear la cuenta y alimentar el panel. Son una sola pieza, no dos.

## Arquitectura elegida (2026-11-30)

Actualizada el 2026-11-30: la web en **Cloudflare Pages** (con Cloudflare delante del dominio), la API en **Railway** (`../truki-api`) con su Postgres y un volumen para los PDF, y los mails con **Resend**. Gonzalo pidió usar esa infraestructura en lugar de Supabase. Se hizo en `truki-api` y en las páginas `/entrar`, `/cuenta`, `/panel` y `/gracias`. Entran con clave o con link por mail.

## Arquitectura propuesta al principio (descartada: Supabase)

**Supabase** (plan gratis): base de datos Postgres, usuarios con login, archivos privados y
funciones en el servidor. La web sigue estática en GitHub Pages y habla con Supabase desde el
navegador.

```
Web (Astro, estática)
  ├─ Login (mail con link mágico o Google) ─────────────► Supabase Auth
  ├─ «Comprar» ─► función crear_pago ─► Mercado Pago Checkout Pro
  │                                         │ (aviso de pago, webhook)
  │                                         ▼
  │                              función mp_webhook ─► pedidos, biblioteca, puntos
  │                                         └─► mail con el link (Resend)
  ├─ «Mis juegos» ─► función descargar ─► link firmado de 10 min al PDF (archivo privado)
  └─ /panel (solo socios) ─► vistas de ventas y usuarios (protegidas por rol)
```

- **Seguridad:** cada tabla tiene reglas por fila (RLS). Un cliente solo ve lo suyo y el
  panel solo lo ve el rol `socio`. Los PDF no son públicos: se bajan con un link que vence.
- **Costo:** $0 hasta unos 50.000 usuarios activos por mes y 1 GB de archivos. El dominio y
  Resend (gratis hasta 3.000 mails por mes) son aparte.
- **Alternativas:**
  - **Firebase:** parecido, pero la base no es SQL y el panel de ventas cuesta más.
  - **Cuentas de Tiendanube:** sin programar, pero sin gamificación ni panel propio, y con
    Pago Nube, que no acepta dinero en cuenta de Mercado Pago.

## Tablas

| Tabla | Qué guarda |
|---|---|
| `perfiles` | Usuario: nombre, alias, rol (`cliente` o `socio`), porotos, nivel, código para invitar, origen (UTM) |
| `productos` | Juegos y combos: precio, archivo, si está activo |
| `pedidos` y `pedido_items` | Cada compra: estado, total, medio, id de Mercado Pago, origen del anuncio |
| `biblioteca` | Qué tiene cada usuario y cómo lo consiguió (compra, regalo, canje) |
| `descargas` | Cada descarga (para el panel y para detectar abuso) |
| `porotos` | Cada suma o resta de porotos, con el motivo; el saldo es la suma |
| `insignias` y `insignias_usuario` | Logros y quién los tiene |
| `contenido_especial` | Expansiones, cartas extra, fondos y betas, con su requisito (nivel, insignia o compra) |
| `cupones` y `referidos` | Descuentos e invitaciones |
| `lista_espera` | La edición en caja (hoy va a un formulario de Google) |
| `gasto_pauta` | Lo que se gastó en Meta por día, cargado a mano, para medir el costo por venta |

## Panel de socios (`/panel`)

- **Ventas:** hoy, la semana y el mes; por juego y por combo; ticket promedio.
- **De dónde vienen:** ventas por campaña de Meta (UTM) y **costo por venta** (gasto ÷ ventas),
  el número que decide la pauta (meta: $4.000 o menos).
- **Usuarios:** nuevos, los que vuelven a comprar, los que descargan, y la lista de espera.
- **Gamificación:** porotos dados y canjeados, insignias más comunes, invitaciones.
- **Exportar a CSV** (para el contador: facturas del mes).

## Gamificación para clientes [propuesta para discutir]

En lugar de un tablero genérico, con objetos del mundo Truki:

- **Porotos** (los puntos, como los tantos del truco):
  - por compra, por ejemplo $100 = 1 poroto;
  - por subir una foto jugando;
  - por invitar a alguien que compra;
  - por la racha del Bondi del día.

  Se canjean por juegos o por contenido especial.
- **La libreta de sellos:** un sello por cada juego que tenés y otro por cada uno que marcás
  «jugado». Completar una fila destraba algo.
- **Insignias:** «Primer mazo», «Coleccionista» (5 juegos), «Lunfardista» (7 días seguidos
  del Bondi), «Anfitrión» (invitaste a 3), «Fundador» (los primeros 100 que compraron).
- **Niveles:** Invitado → De la casa → Anfitrión → Leyenda de la mesa. Con cada nivel se
  destraba contenido.
- **Contenido especial:**
  - cartas extra y mini expansiones;
  - fondos de pantalla;
  - acceso anticipado a juegos nuevos (por ejemplo, el próximo caso de Chusma);
  - descuento de cumpleaños.

## Fases [recomendación]

**Antes del 10/12 (lanzamiento):**
1. Supabase, las tablas y el login.
2. Compra con Mercado Pago, entrega automática por mail y «Mis juegos».
3. El panel de socios básico (ventas y usuarios).

**Enero:**

4. Porotos, insignias y libreta.
5. Contenido especial.
6. Invitaciones con código.
7. Canjes.

## Qué tienen que hacer los socios

- Crear la cuenta de Supabase (gratis) y pasarme las claves del proyecto, nunca por chat
  público. Va a un archivo `.env` que no se sube al repo.
- Crear la cuenta de **Mercado Pago Developers** para Checkout Pro (credenciales de prueba y
  de producción).
- Crear la cuenta de **Resend** y verificar el dominio cuando esté `truki.com.ar`.
- Decir qué mails de los socios tienen rol `socio`.
