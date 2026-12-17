# Imagen oficial y liviana de Nginx para servir el sitio estático.
FROM nginx:1.27-alpine

# Copia los archivos del portal al directorio público de Nginx.
COPY index.html styles.css app.js verificacion.html /usr/share/nginx/html/

# Nginx escucha en el puerto 80 dentro del contenedor.
EXPOSE 80

# Comprueba que la ruta de verificación responda dentro del contenedor.
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -q -O /dev/null http://127.0.0.1/verificacion.html || exit 1
