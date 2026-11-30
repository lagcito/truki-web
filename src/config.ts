// Datos de la tienda. Lo que dice PENDIENTE se completa cuando exista la cuenta.

/** Tienda de Tiendanube (plan Inicial). PENDIENTE: el subdominio real. */
export const TIENDA_URL = "https://truki.mitiendanube.com";

/** PENDIENTE: usuario de Instagram. */
export const INSTAGRAM = "";

/** PENDIENTE: ID del píxel de Meta. Mientras sea null, no se carga nada. */
export const META_PIXEL_ID: string | null = null;

/** Dirección pública de la web (Open Graph y canónica). Cambiar cuando esté truki.com.ar. */
export const SITIO = "https://lagcito.github.io/truki-web";

/** La web puede vivir en una subcarpeta (GitHub Pages: /truki-web). Todo link interno pasa por acá. */
export const BASE = import.meta.env.BASE_URL.replace(/\/$/, "");
export const r = (ruta: string) => BASE + ruta;

/**
 * Lista de espera para la versión impresa (prueba de demanda del físico).
 * Las respuestas van a un Formulario de Google y caen en una planilla de los socios.
 * PENDIENTE: crear el formulario con 4 preguntas de respuesta corta (Mail, Juego, Precio, Página),
 * abrir "Obtener enlace prellenado", completar con cualquier cosa y copiar acá:
 *   - accion: la URL del formulario cambiando "/viewform" por "/formResponse"
 *   - campos: el número "entry.XXXX" de cada pregunta
 * Mientras `accion` sea null, el formulario muestra el aviso de que todavía no guarda nada.
 */
export const LISTA_ESPERA: {
  accion: string | null;
  campos: { mail: string; juego: string; precio: string; pagina: string };
} = {
  accion: null,
  campos: { mail: "entry.0", juego: "entry.0", precio: "entry.0", pagina: "entry.0" },
};

/**
 * API de Truki (cuentas, compra con Mercado Pago, «Mis juegos» y panel): ver ../truki-api.
 * - En Cloudflare Pages, con functions/api reenviando a Railway: PUBLIC_API="" (mismo origen).
 * - Si la API está en otro dominio: PUBLIC_API="https://api.truki.com.ar".
 * Sin PUBLIC_API, la web funciona como antes (sin cuentas y comprando por Tiendanube).
 */
export const API: string | null = import.meta.env.PUBLIC_API ?? null;
export const CUENTAS = API !== null;
