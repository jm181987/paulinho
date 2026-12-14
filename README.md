# Paulinho AutoSom

Sitio estático basado en el HTML original, con imágenes JPEG originales extraídas sin recomprimir. El catálogo y el carrito funcionan en el navegador; el pedido se envía por WhatsApp. Los precios son de referencia. No requiere base de datos ni variables de entorno.

## Coolify

1. Crear un recurso **Public Repository** con `https://github.com/jm181987/paulinho` y rama `main`.
2. Elegir **Dockerfile** como build pack, directorio base `/` y Dockerfile `/Dockerfile`.
3. Configurar **Ports Exposes** en `80` y seleccionar un dominio propio o generado por Coolify.
4. Pulsar **Deploy**. Verificar que el contenedor esté healthy y abrir el dominio HTTPS.

## Prueba local

```sh
docker build -t paulinho-autosom .
docker run --rm -p 8080:80 paulinho-autosom
```

Abrir http://localhost:8080. También se puede servir `site/` con `python3 -m http.server 8080 --directory site`.

## Edición

`site/index.html` contiene el diseño y JavaScript, incluido el catálogo `TIENDA_PRODUCTOS`. `site/assets/` contiene las fotos originales. El sorteo conserva la fecha original (24/12/2026 10:30, Uruguay). Confirmar vigencia del sorteo, precios y stock antes de publicar.

## Redes sociales y favicon

El Dockerfile genera `assets/social-share.jpg` (1200 × 630), `favicon.ico`, `assets/icon-192.png` y `apple-touch-icon.png` a partir de las fotos originales. El servidor Nginx reemplaza el marcador `https://paulinho.invalid` en las etiquetas Open Graph, Twitter y canonical por el origen de la solicitud, respetando `X-Forwarded-Proto` de Coolify. Por eso no se necesita una variable de entorno ni un dominio codificado. Usar el dominio público HTTPS definitivo al compartir enlaces. Para verificar la vista previa completa, probar con Docker (el servidor estático Python no genera imágenes ni reemplaza el marcador).
