// Cliente de la API de Truki para el navegador. Manda la cookie de sesión en cada pedido.
import { API } from "../config";

export class ErrorApi extends Error { constructor(msg: string, public status: number) { super(msg); } }

export async function api<T = any>(ruta: string, opts: { metodo?: string; datos?: unknown } = {}): Promise<T> {
  if (API === null) throw new ErrorApi("Las cuentas todavía no están activas.", 0);
  let r: Response;
  try {
    r = await fetch(`${API}${ruta}`, {
      method: opts.metodo ?? (opts.datos === undefined ? "GET" : "POST"),
      credentials: "include",
      headers: opts.datos === undefined ? undefined : { "Content-Type": "application/json" },
      body: opts.datos === undefined ? undefined : JSON.stringify(opts.datos),
    });
  } catch {
    throw new ErrorApi("No pudimos conectarnos. Revisá tu conexión y probá de nuevo.", 0);
  }
  const cuerpo = await r.json().catch(() => ({}));
  if (!r.ok) throw new ErrorApi(cuerpo.error ?? "Algo salió mal.", r.status);
  return cuerpo as T;
}

/** UTM del primer ingreso de esta visita, para saber qué anuncio trajo la venta. */
export function origenVisita(): Record<string, string> | undefined {
  try {
    const guardado = sessionStorage.getItem("truki_origen");
    if (guardado) return JSON.parse(guardado);
    const q = new URLSearchParams(location.search);
    const o: Record<string, string> = {};
    for (const k of ["utm_source", "utm_medium", "utm_campaign", "utm_content"]) { const v = q.get(k); if (v) o[k] = v.slice(0, 80); }
    if (Object.keys(o).length) { sessionStorage.setItem("truki_origen", JSON.stringify(o)); return o; }
  } catch {}
  return undefined;
}

export const plata = (n: number) => "$" + n.toLocaleString("es-AR");
