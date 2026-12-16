# Fit-Lab (producción)

Versión compilada de la web, lista para Vercel. No se edita a mano: se genera con `npm run build` en el repositorio `Fit-Lab`.

- **Generada desde:** `Fit-Lab`, commit `74ed79c`.
- **Desplegar:** en Vercel, *Add New → Project*, importar este repositorio y *Deploy*. `vercel.json` ya indica que no hay nada que compilar; no hacen falta variables de entorno.
- **Actualizar:** compilar de nuevo, reemplazar `index.html`, `favicon.png` y `assets/` por el contenido de `dist/` y subir el cambio. Vercel vuelve a desplegar solo.
