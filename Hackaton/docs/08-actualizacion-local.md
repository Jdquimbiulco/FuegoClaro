# Actualizar la interfaz local

`git pull origin main` actualiza los archivos, pero el frontend de Docker sirve una compilación incorporada a la imagen. Para publicar esos cambios en el entorno local, desde la raíz:

```bash
docker compose up -d --build --no-deps frontend
docker compose ps
```

Abrir http://localhost:5173 y recargar con Ctrl+Shift+R. Si también cambió el backend, reconstruir ambos con `docker compose up -d --build`.

En desarrollo con Vite, ejecutar `npm run dev` dentro de `frontend/` y abrir el puerto mostrado en la terminal. Si cambian dependencias, ejecutar primero `npm ci`.

En la revisión `f149770`, las pantallas principales son Dashboard, Mapa, Calendario, Comparador y Metodología. `/incendios` redirige a `/mapa`; `/hallazgos` y `/anomalias` redirigen al Dashboard. La presencia de archivos de páginas antiguas no implica una ruta activa.

Para comparar el código con la referencia local:

```bash
git status --short
git log -1 --oneline
git rev-list --left-right --count HEAD...origin/main
```

La referencia `origin/main` solo refleja el último fetch. No descartar cambios locales para solucionar una interfaz desactualizada.
