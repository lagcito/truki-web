// Utilidades compartidas entre el diccionario (/lunfardo), el bondi del día (/bondi) y el minijuego.

/** "Bulín" → "bulin", para anclas y direcciones. */
export const slug = (palabra: string) =>
  palabra.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

/** Fecha de hoy en Argentina (UTC-3, sin horario de verano), como "AAAA-MM-DD". */
export const hoyAR = (ahora = new Date()) => new Date(ahora.getTime() - 3 * 3600e3).toISOString().slice(0, 10);

/** El primer bondi del día fue el 2026-11-27. */
const INICIO = Date.UTC(2026, 10, 27);

/** Orden fijo y mezclado de las palabras, igual para todos: así cada día toca una distinta. */
function orden(n: number) {
  const idx = [...Array(n).keys()];
  let s = 20261127;
  for (let i = n - 1; i > 0; i--) {
    s = (s * 1103515245 + 12345) % 2147483648;
    const j = s % (i + 1);
    [idx[i], idx[j]] = [idx[j], idx[i]];
  }
  return idx;
}

/** Palabra del día y su número (#1 = 27/11/2026). */
export function palabraDelDia<T>(palabras: T[], fecha = hoyAR()) {
  const dias = Math.max(0, Math.round((Date.parse(fecha + "T00:00:00Z") - INICIO) / 86400e3));
  return { palabra: palabras[orden(palabras.length)[dias % palabras.length]], numero: dias + 1, fecha };
}

/** Milisegundos hasta la medianoche de Argentina. */
export const hastaMedianocheAR = (ahora = new Date()) => {
  const [a, m, d] = hoyAR(ahora).split("-").map(Number);
  return Date.UTC(a, m - 1, d + 1, 3) - ahora.getTime();
};
