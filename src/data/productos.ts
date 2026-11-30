// Catálogo: juegos sueltos y combos. Precios revisados el 2026-11-30: el combo estrella es «Fiestas en familia» a $19.900.
// `varianteTN` es el ID de variante del producto en Tiendanube, para el cart-link
// (Productos → Más opciones → Compartir link del carrito). Mientras sea null, el link
// de compra se muestra como "todavía no está a la venta".
import { TIENDA_URL } from "../config";

export type Gondola = "rapidos" | "grupo" | "solo";
export type Forma = "mazo" | "libro" | "sobres";
export type Minijuego = "lunfardo" | "pulseada" | "faro" | "salamanca";

export interface Juego {
  id: string;
  nombre: string;
  gancho: string;
  descripcion: string[];
  trae: string;
  jugadores: string;
  duracion: string;
  edad?: string;
  precio: number;
  gondola: Gondola;
  forma: Forma;
  minijuego?: Minijuego;
  varianteTN: number | null;
  /** «pronto»: se muestra con «Avisame» y no se vende. «regalo»: gratis a cambio del mail. */
  estado?: "pronto" | "regalo";
  /** Para las expansiones: el juego que hace falta tener. */
  requiere?: string;
}

export interface Combo {
  id: string;
  nombre: string;
  para: string;
  descripcion: string;
  items: string[];
  precio: number;
  varianteTN: number | null;
}

export const GONDOLAS: { id: Gondola; nombre: string; detalle: string }[] = [
  { id: "rapidos", nombre: "Rápidos", detalle: "de cartas, para después de comer" },
  { id: "grupo", nombre: "Para la juntada grande", detalle: "una noche entera" },
  { id: "solo", nombre: "Para vos solo", detalle: "para escribir" },
];

export const JUEGOS: Juego[] = [
  {
    id: "lunfardo", nombre: "Lunfardo", gondola: "rapidos", forma: "mazo", minijuego: "lunfardo",
    gancho: "Inventá definiciones falsas para palabras reales del lunfardo.",
    descripcion: [
      "Uno lee una palabra real y poco conocida: bulín, metejón, chirimbolo. Los demás inventan una definición que suene creíble, y después se vota cuál es la verdadera.",
      "Son 54 palabras en seis mazos: tango y arrabal, plata y laburo, calle y cana, cuerpo y pilcha, del interior y de la abuela. Con fileteado porteño.",
    ],
    trae: "17 hojas A4: cartas, dorsos y reglamento.",
    jugadores: "4 a 10", duracion: "30 a 45 min", edad: "+12", precio: 5900, varianteTN: null,
  },
  {
    id: "pulseada", nombre: "Pulseada de Precios", gondola: "rapidos", forma: "mazo", minijuego: "pulseada",
    gancho: "Ordená en el tiempo precios reales de la Argentina.",
    descripcion: [
      "Cada carta tiene un producto y lo que costaba: un viaje en subte a $0,45, un litro de nafta en australes. Hay que ponerla en la línea de tiempo en el año correcto.",
      "Son 112 precios reales de 1990 a 2026, cada uno con su fuente. La inflación argentina hecha juego de mesa.",
    ],
    trae: "26 hojas A4: cartas doble faz y reglamento.",
    jugadores: "2 a 8", duracion: "20 min", edad: "+12", precio: 5900, varianteTN: null,
  },
  {
    id: "herencia", nombre: "Herencia", gondola: "rapidos", forma: "mazo",
    gancho: "Se murió el tío Tito y nadie quiere quedarse con sus cachivaches.",
    descripcion: [
      "Sale un cachivache: el perro que muerde a todos, el mate curado hace cuarenta años. Te lo quedás o pagás una ficha para pasárselo al siguiente. Gana el que menos carga.",
      "33 objetos numerados. Si juntás números seguidos, solo cuenta el más bajo.",
    ],
    trae: "11 hojas A4: cartas, 70 fichas y reglamento.",
    jugadores: "3 a 7", duracion: "15 min", edad: "+10", precio: 5900, varianteTN: null,
  },
  {
    id: "mudanza", nombre: "Mudanza", gondola: "rapidos", forma: "mazo",
    gancho: "Encastrá los muebles en el plano antes que los demás.",
    descripcion: [
      "Cada uno recibe el plano de un departamento y tiene que cubrir todo el piso con los muebles que pide la carta. El primero que termina, gana el punto.",
      "36 departamentos, todos con solución verificada. Los muebles se recortan.",
    ],
    trae: "13 hojas A4: cartas, muebles para recortar, soluciones y reglamento.",
    jugadores: "1 a 4", duracion: "20 min", edad: "+8", precio: 5900, varianteTN: null,
  },
  {
    id: "fogon", nombre: "Fogón", gondola: "grupo", forma: "mazo",
    gancho: "Preguntas para la ronda, de las livianas a las que cuestan.",
    descripcion: [
      "Un mazo para sentarse en ronda y contar cosas: historias, confesiones, desafíos. Cada carta marca con llamitas cuánto se anima a preguntar.",
      "102 cartas. Arranca liviano y se pone profundo cuando el grupo quiere.",
    ],
    trae: "24 hojas A4: cartas con dorsos y reglas.",
    jugadores: "3 o más", duracion: "lo que dure la charla", precio: 7900, varianteTN: null,
  },
  {
    id: "consorcio", nombre: "Reunión de Consorcio", gondola: "grupo", forma: "mazo",
    gancho: "Votá las expensas con un objetivo secreto.",
    descripcion: [
      "Cada vecino tiene una ficha oculta con los temas que quiere y el que odia. En ocho rondas, la asamblea vota propuestas que suben o bajan las expensas.",
      "Se vota en secreto y se discute a los gritos. Probado en un simulador antes de imprimirlo.",
    ],
    trae: "17 hojas A4: cartas, planilla y manual.",
    jugadores: "4 a 8", duracion: "30 a 40 min", edad: "+12", precio: 7900, varianteTN: null,
  },
  {
    id: "sabotaje", nombre: "Sabotaje", gondola: "grupo", forma: "mazo",
    gancho: "Roles ocultos en una nave rumbo a la colonia. Dos modos.",
    descripcion: [
      "Una nave retrofuturista va rumbo a la colonia y hay saboteadores entre la tripulación. En el modo Misiones nadie queda afuera; en el modo Nave hay noche, día y un Capitán que narra.",
      "72 cartas y un manual con el guion del Capitán.",
    ],
    trae: "17 hojas A4: cartas, bitácora y manual.",
    jugadores: "5 a 13", duracion: "20 a 45 min", edad: "+12", precio: 11900, varianteTN: null,
  },
  {
    id: "escape", nombre: "Escape del Departamento", gondola: "grupo", forma: "sobres",
    gancho: "Una sala de escape en 11 hojas A4. Se juega una vez.",
    descripcion: [
      "El tío Tito dejó la caja fuerte con la herencia y hay 60 minutos antes de que llegue el escribano. Cada sobre es una hoja que se dobla y se cierra con cinta.",
      "La cadena de acertijos está verificada de punta a punta.",
    ],
    trae: "11 hojas A4 para armar los sobres, y la solución aparte.",
    jugadores: "1 a 6", duracion: "60 min", edad: "+12", precio: 11900, varianteTN: null,
  },
  {
    id: "faro", nombre: "Faro", gondola: "solo", forma: "libro", minijuego: "faro",
    gancho: "Un diario con forma de juego para quien mantiene una luz prendida.",
    descripcion: [
      "Sos quien cuida un faro en el fin del mundo. Cada noche mirás el cielo por tu ventana y el reloj: eso elige la guardia. La ficción ocupa dos líneas; lo que escribís es tu vida.",
      "50 guardias. No hace falta nada más que el libro y algo para escribir.",
    ],
    trae: "Libro A5 de 18 páginas.",
    jugadores: "1", duracion: "un rato por noche", precio: 6900, varianteTN: null, estado: "regalo",
  },
  {
    id: "salamanca", nombre: "Salamanca", gondola: "solo", forma: "libro", minijuego: "salamanca",
    gancho: "Rol gauchesco en solitario. El pacto se cobra en siete inviernos.",
    descripcion: [
      "Hiciste un pacto en la Salamanca y en siete inviernos vienen a cobrarte. Mientras tanto andás por la pampa y cada noche escribís en tu libreta.",
      "40 noches, una por carta del mazo español. Hace falta un mazo, una taba o una moneda, y siete porotos.",
    ],
    trae: "Libro A5 de 26 páginas.",
    jugadores: "1", duracion: "40 noches", precio: 6900, varianteTN: null,
  },
  {
    id: "fogon-expansion", nombre: "Fogón: sobre de expansión", gondola: "grupo", forma: "sobres", requiere: "fogon",
    gancho: "100 preguntas nuevas para Fogón: el mazo pasa de 100 a 200 cartas.",
    descripcion: [
      "Para cuando la ronda ya se sabe todas las preguntas. Cien cartas nuevas en las mismas categorías, de las livianas a las que cuestan, que se mezclan con el mazo de Fogón.",
      "Hace falta tener Fogón. Si todavía no lo tenés, llevate «Fogón completo»: el mazo y la expansión juntos.",
    ],
    trae: "100 cartas nuevas para mezclar con Fogón.",
    jugadores: "3 o más", duracion: "lo que dure la charla", precio: 5900, varianteTN: null,
  },
  {
    id: "chusma", nombre: "Chusma · Caso 1", gondola: "grupo", forma: "sobres", estado: "pronto",
    gancho: "Crímenes tontos, investigados en serio. Caso 1: el tupper que nunca volvió.",
    descripcion: [
      "En el barrio no hay asesinatos: hay tuppers que no vuelven, tortas mordidas y enanitos de jardín que desaparecen. Chusma es un expediente para resolver en la mesa, con evidencia de verdad: el grupo de WhatsApp de la familia, audios, tickets y un mapa.",
      "La deducción es seria aunque el crimen sea ridículo. Y la que más sabe es Pocha, la chusma del barrio, que exagera todo: su testimonio ayuda y confunde a la vez.",
    ],
    trae: "Expediente para imprimir: chats, audios transcriptos, tickets, mapa, sobres de pistas y la solución aparte.",
    jugadores: "1 a 5", duracion: "60 a 90 min", edad: "+12", precio: 12900, varianteTN: null,
  },
];

export const COMBOS: Combo[] = [
  {
    id: "fiestas-en-familia", nombre: "Fiestas en familia", para: "Navidad y Año Nuevo, con la familia",
    descripcion: "Cuatro juegos cortos para después de comer y Fogón para la ronda de la madrugada, cuando nadie se quiere levantar de la mesa.",
    items: ["pulseada", "herencia", "lunfardo", "mudanza", "fogon"], precio: 19900, varianteTN: null,
  },
  {
    id: "fogon-completo", nombre: "Fogón completo", para: "rondas largas y grupos que repiten",
    descripcion: "El mazo de Fogón y el sobre de expansión: 200 preguntas para la ronda.",
    items: ["fogon", "fogon-expansion"], precio: 11900, varianteTN: null,
  },
  {
    id: "noche-de-grupo-grande", nombre: "Noche de grupo grande", para: "cumpleaños y juntadas de 6 a 12",
    descripcion: "Para cuando son muchos y la noche es larga.",
    items: ["sabotaje", "consorcio", "escape"], precio: 21900, varianteTN: null,
  },
  {
    id: "noche-de-misterio", nombre: "Noche de misterio", para: "para resolver en la mesa",
    descripcion: "Un crimen tonto y una caja fuerte: Chusma y Escape del Departamento.",
    items: ["chusma", "escape"], precio: 19900, varianteTN: null,
  },
  {
    id: "todos-los-juegos", nombre: "Todos los juegos", para: "todo el estante",
    descripcion: "Todo el estante, de una (Faro te lo regalamos igual).",
    items: JUEGOS.filter((j) => !j.estado).map((j) => j.id), precio: 39900, varianteTN: null,
  },
];

export const juego = (id: string) => JUEGOS.find((j) => j.id === id)!;
/** Un combo se vende recién cuando todo lo que trae está a la venta. */
export const comboPronto = (c: Combo) => c.items.some((id) => juego(id).estado === "pronto");
export const plata = (n: number) => "$" + n.toLocaleString("es-AR");
export const precioSuelto = (c: Combo) => c.items.reduce((s, id) => s + juego(id).precio, 0);
export const combosDe = (id: string) => COMBOS.filter((c) => c.id !== "todos-los-juegos" && c.items.includes(id));

/** Link al carrito de Tiendanube, o null si el producto todavía no está cargado. */
export const linkCompra = (item: { varianteTN: number | null }) =>
  item.varianteTN ? `${TIENDA_URL}/cart-link/${item.varianteTN}` : null;
