// Datos de la tienda. Lo que dice PENDIENTE se completa cuando exista la cuenta.

/** Tienda de Tiendanube (plan Inicial). PENDIENTE: el subdominio real. */
export const TIENDA_URL = "https://truki.mitiendanube.com";

/** PENDIENTE: usuario de Instagram. */
export const INSTAGRAM = "";

/** PENDIENTE: ID del píxel de Meta. Mientras sea null, no se carga nada. */
export const META_PIXEL_ID: string | null = null;

/** Dirección pública de la web (Open Graph y canónica). Cambiar cuando esté truki.com.ar. */
export const SITIO = "https://existenciallag.github.io/truki-web";

/** La web puede vivir en una subcarpeta (GitHub Pages: /truki-web). Todo link interno pasa por acá. */
export const BASE = import.meta.env.BASE_URL.replace(/\/$/, "");
export const r = (ruta: string) => BASE + ruta;
