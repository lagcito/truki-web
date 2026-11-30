// Datos estructurados (schema.org) para que Google entienda qué es cada página.
import { SITIO, r } from "../config";
import type { Combo, Juego } from "./productos";
import { juego, linkCompra } from "./productos";

const origen = new URL(SITIO).origin;
export const abs = (ruta: string) => new URL(r(ruta), origen).toString();

export const organizacion = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "Truki",
  alternateName: ["Truki Juegos", "Truqui"],
  slogan: "¿Sale una partidita?",
  url: abs("/"),
  logo: abs("/logo.png"),
  description: "Juegos de mesa y de cartas para imprimir en casa.",
  // Cuando existan las cuentas: sameAs: ["https://instagram.com/trukijuegos", …]
};

export const sitio = {
  "@context": "https://schema.org",
  "@type": "WebSite",
  name: "Truki",
  url: abs("/"),
  inLanguage: "es-AR",
};

/** Producto. La oferta (precio) va solo si ya se puede comprar en Tiendanube. */
export function producto(p: Juego | Combo, ruta: string, imagen: string, descripcion: string) {
  const datos: Record<string, unknown> = {
    "@context": "https://schema.org",
    "@type": "Product",
    name: p.nombre,
    description: descripcion,
    image: abs(imagen),
    url: abs(ruta),
    brand: { "@type": "Brand", name: "Truki" },
    category: "Juegos de mesa para imprimir",
  };
  const compra = linkCompra(p);
  if (compra) {
    datos.offers = {
      "@type": "Offer",
      price: p.precio,
      priceCurrency: "ARS",
      availability: "https://schema.org/InStock",
      url: abs(ruta),
    };
  }
  return datos;
}

export const juegosDeCombo = (c: Combo) => c.items.map(juego);
