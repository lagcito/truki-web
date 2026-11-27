import { defineConfig } from "astro/config";

// GitHub Pages: https://lagcito.github.io/truki-web
// Cuando esté el dominio propio: site "https://truki.com.ar" y sacar base (o poner BASE="/").
export default defineConfig({
  site: "https://lagcito.github.io",
  base: process.env.BASE ?? "/truki-web",
  trailingSlash: "ignore",
});
