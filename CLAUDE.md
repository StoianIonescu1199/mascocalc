# MascoCalc – instrucciones para Claude

Web estática de calculadoras para perros y gatos, en español de España (tú, no vos).
Dueño: Mihai. Se publica sola en Cloudflare (Worker con assets) en cada push a `main`:
https://mascocalc.hola-mimopetshop.workers.dev

## Cómo funciona
- Cada calculadora es un archivo `pages/<nombre>.py` con un dict `PAGE` (ver los existentes como plantilla).
- `python3 build.py` genera `dist/` (páginas, índice, sitemap, robots). `dist/` SE SUBE al repo (Cloudflare no compila).
- La URL base está en `site.json`.
- `static/` se copia tal cual a la raíz de `dist/` (ahí va el archivo de verificación de Google: NO borrarlo). `worker.js` sirve ese archivo sin redirección: NO tocarlo.

## Reglas de calidad (Google penaliza el contenido en masa de poco valor)
- Pocas páginas y buenas: 1–2 calculadoras nuevas por ejecución como máximo.
- Cada calculadora debe ser útil de verdad, con fórmula fiable (veterinaria) y guía propia de 300+ palabras, tabla y FAQ.
- Nada de páginas casi iguales ni variaciones de palabra clave de una que ya existe.
- Nunca inventar datos, estudios, testimonios ni cifras presentadas como hechos. Precios = "estimaciones orientativas", indicado en la página.
- Nada de consejos médicos concretos (dosis de medicamentos, diagnósticos): siempre remitir al veterinario.
- Antes de subir: `python3 build.py`, comprobar que el JS no da errores (playwright/headless) y que los resultados tienen sentido.
- Apuntar lo hecho en `REGISTRO.md` (fecha + qué se añadió) e ir tachando de `IDEAS.md`.

## Monetización (pendiente)
- Amazon Afiliados y AdSense aún no están dados de alta: NO poner enlaces de afiliado inventados.

## SEO
- Cada página tiene `"related"` (5 slugs de calculadoras relacionadas de verdad): rellénalo en las nuevas.
- La fecha de "Última revisión" y el `lastmod` del sitemap salen del último commit de cada `pages/*.py`: haz commit de pages/ antes de compilar dist/ (o vuelve a compilar tras el commit).
- Tras publicar páginas nuevas: `python3 tools/indexnow.py` (avisa a Bing/Yandex; el archivo de clave está en `static/`, NO borrarlo). Google no usa IndexNow: el sitemap se envía en Search Console.
