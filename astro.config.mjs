import { defineConfig } from "astro/config";

// GitHub Pages: https://existenciallag.github.io/truki-web
// Cuando esté el dominio propio: site "https://truki.com.ar" y sacar base (o poner BASE="/").
export default defineConfig({
  site: "https://existenciallag.github.io",
  base: process.env.BASE ?? "/truki-web",
  trailingSlash: "ignore",
});
