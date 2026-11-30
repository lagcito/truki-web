// Cloudflare Pages Function: todo /api/* se reenvía a la API en Railway.
// - Web y API quedan en el mismo dominio (truki.com.ar), así la cookie de sesión no sale de ahí.
// - Agrega x-truki-origen con ORIGEN_SECRETO: Railway rechaza lo que no pase por acá.
// - Pone la IP real (CF-Connecting-IP) en x-truki-ip, pisando lo que mande el navegador.
// Variables en Cloudflare Pages → Settings → Variables (como secretos):
//   API_ORIGEN      https://<servicio>.up.railway.app (o el dominio interno que tenga la API)
//   ORIGEN_SECRETO  el mismo valor que en Railway (openssl rand -hex 32)

/** @param {{ request: Request, env: { API_ORIGEN?: string, ORIGEN_SECRETO?: string } }} ctx */
export async function onRequest({ request, env }) {
  if (!env.API_ORIGEN || !env.ORIGEN_SECRETO) {
    return Response.json({ error: "Las cuentas todavía no están activas." }, { status: 503 });
  }
  const url = new URL(request.url);
  const destino = new URL(url.pathname + url.search, env.API_ORIGEN);

  const headers = new Headers(request.headers);
  headers.delete("host");
  headers.delete("x-truki-origen");
  headers.set("x-truki-origen", env.ORIGEN_SECRETO);
  headers.set("x-truki-ip", request.headers.get("cf-connecting-ip") ?? "");

  const conCuerpo = request.method !== "GET" && request.method !== "HEAD";
  return fetch(destino, {
    method: request.method,
    headers,
    body: conCuerpo ? request.body : undefined,
    redirect: "manual",
  });
}
