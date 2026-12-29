# Publicación de FútbolMX V8.5

El ZIP contiene el proyecto en su raíz. Sirve como estático. Mantener la extensión .html y las cinco redirecciones de vercel.json. Los documentos anteriores corresponden a versiones históricas. El informe de consolas queda fuera de la carpeta pública.

## Antes del despliegue

1. Compara contra el código activo y conserva una versión de reversión. Producción difería de V8.4 al auditar. Comprueba los cambios en un preview.
2. Ejecuta `node tools/import-snapshot.cjs --check`, `node tools/export-data.cjs`, `node audit-seo.js` y `python tools/indexnow-submit.py`. El último sólo simula.
3. Revisa la portada, partidos, tabla, resultados, agenda de León, calendario y simulador. Verifica HTML con y sin JavaScript y anuncios en vista previa de AdSense. La publicidad automática se administra en la cuenta.
4. Tras desplegar, revisa estado HTTP 200 de robots.txt, los dos sitemaps, ads.txt y la clave de IndexNow. Comprueba la respuesta de portada y rutas prioritarias. Verifica que una ruta inexistente responde 404. Si todo coincide, la opción manual `python tools/indexnow-submit.py --submit` valida los HTML y envía el manifiesto una vez. Una aceptación no prueba indexación. No publicar recibos ni informes privados.
5. Si Git transforma los saltos de línea puede fallar la comparación binaria. Verifica la versión y la integridad del contenido antes de cualquier reintento.

## Actualizaciones

El corte del 25 dic 2026 separa los 167 resultados del Apertura y los 153 juegos programados del Clausura. Antes de cada jornada comprueba en la Liga y el club local los posibles cambios, incluidas suspensiones, zona horaria y televisión. No hay proveedor conectado. No usar los scripts históricos de generación masiva ni render-snapshot.cjs sobre esta versión.

Conserva una copia del sitio. Importa sólo un snapshot completo y revisado con `node tools/import-snapshot.cjs archivo.json`. Para esta estructura de temporada usa `node tools/export-data.cjs --write`. Este paso actualiza sólo los paquetes JS locales. Ejecuta después el mismo comando sin --write para comprobar que coinciden. El validador de V8.5 espera las dos temporadas actuales y verifica la clasificación del Apertura. Antes de sustituir la tabla por la del Clausura se debe separar el histórico y adaptar la validación.

Sincroniza manualmente el HTML inicial de portada, agenda, calendario, resultados, fichas y páginas afectadas, incluidos sus títulos, fuentes y marcado. No cambies la fecha de una estadística sin verificarla. Guarda los penales aparte. Actualiza lastmod sólo en las URL editadas y reconstruye el manifiesto IndexNow con esas URL. Repite las pruebas antes de cada publicación.
