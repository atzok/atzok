import { defineConfig } from "vite";
// base relativa: o build funciona em qualquer hospedagem ou subpasta
export default defineConfig({ base: "./", build: { assetsInlineLimit: 0 } });
