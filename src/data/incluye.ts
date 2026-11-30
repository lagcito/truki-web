// Qué recibe quien compra cada juego (los archivos de la edición para imprimir).
// Tiene que coincidir con lo que sube truki-api/scripts/sembrar.ts.
const COLOR = "A color, lista para imprimir en A4";
const AHORRO = "Ahorro de tinta: fondos claros, ideal para la fotocopiadora";
const REGLAS = "Reglamento";
const IMPRENTA = "Para imprenta, con márgenes de corte (si lo querés en cartulina)";
const CASA = "Cartas de la casa en blanco, para sumar las tuyas";

export const INCLUYE: Record<string, string[]> = {
  lunfardo: [COLOR, AHORRO, CASA, REGLAS, IMPRENTA],
  pulseada: [COLOR, AHORRO, CASA, REGLAS, IMPRENTA],
  herencia: [COLOR, AHORRO, CASA, REGLAS, IMPRENTA],
  mudanza: [COLOR, AHORRO, CASA, REGLAS, IMPRENTA],
  consorcio: [COLOR, AHORRO, CASA, REGLAS, IMPRENTA],
  sabotaje: [COLOR, REGLAS, IMPRENTA],
  fogon: [COLOR + ", con las reglas", AHORRO, CASA],
  "fogon-expansion": ["100 cartas nuevas a color, para mezclar con Fogón", AHORRO, CASA],
  chusma: ["El expediente completo para imprimir en A4: chats, audios, tickets y mapa", "Sobres de pistas y la solución aparte", AHORRO],
  escape: ["El juego completo, listo para imprimir en A4"],
  faro: ["El libro para imprimir en A4"],
  salamanca: ["El libro para imprimir en A4"],
};
