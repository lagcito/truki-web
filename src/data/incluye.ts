// Qué recibe quien compra cada juego (los archivos de la edición para imprimir).
// Tiene que coincidir con lo que sube truki-api/scripts/sembrar.ts.
const COLOR = "A color, lista para imprimir en A4";
const AHORRO = "Ahorro de tinta: fondos claros, ideal para la fotocopiadora";
const REGLAS = "Reglamento";
const IMPRENTA = "Para imprenta, con márgenes de corte (si lo querés en cartulina)";

export const INCLUYE: Record<string, string[]> = {
  lunfardo: [COLOR, AHORRO, REGLAS, IMPRENTA],
  pulseada: [COLOR, AHORRO, REGLAS, IMPRENTA],
  herencia: [COLOR, REGLAS, IMPRENTA],
  mudanza: [COLOR, REGLAS, IMPRENTA],
  consorcio: [COLOR, REGLAS, IMPRENTA],
  sabotaje: [COLOR, REGLAS, IMPRENTA],
  fogon: [COLOR + ", con las reglas", AHORRO],
  escape: ["El juego completo, listo para imprimir en A4"],
  faro: ["El libro para imprimir en A4"],
  salamanca: ["El libro para imprimir en A4"],
};
