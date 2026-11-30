import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

// GitHub Pages: https://lagcito.github.io/truki-web
// Cuando esté el dominio propio: site "https://truki.com.ar" y sacar base (o poner BASE="/").
export default defineConfig({
  site: "https://lagcito.github.io",
  base: process.env.BASE ?? "/truki-web",
  trailingSlash: "ignore",
  integrations: [sitemap({ filter: (pagina) => !/\/(404|entrar|cuenta|panel|gracias)/.test(pagina) })],
});
