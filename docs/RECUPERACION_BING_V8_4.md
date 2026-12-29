# FutbolMX V8.4 — Recuperación de visibilidad en Bing

Fecha: 2026-12-09. Base: V8.3. Esta entrega no publica el sitio ni envía URLs automáticamente.

## Evidencia y alcance
Los dos CSV de Bing terminan el 7 de diciembre, y muestran cero clics e impresiones desde el 14 de noviembre (24 días). No prueban una desindexación ni una sanción. La versión local previa permitía el rastreo, tenía 224 URLs canónicas en el sitemap y no tenía páginas huérfanas. No se detectó un bloqueo local que explique la desaparición. La inspección de robots y sitemap de producción a través de la herramienta web no fue posible; pendiente verificar respuesta real y Bingbot en Webmaster Tools.

## Cambios
- 20 HTML: 8 páginas de Liguilla y navegación principal, 8 fichas/agenda de clubes semifinalistas, 4 páginas sin viewport móvil.
- 3 marcadores de semifinal incorporados y 2 encuentros de final programados. Archivo de 79 marcadores, no exhaustivo. El campeón no se conoce. Los cortes de clasificación, goleo, Femenil y Expansión anteriores no fueron actualizados.
- Fechas de modificación coherentes en ambos sitemaps; sin actualizar fechas de URLs sin cambios editoriales. 224 URLs principales y 15 prioritarias.
- IndexNow: clave pública en raíz, manifiesto de 20 URLs cambiadas y script manual con verificación del despliegue exacto. No se han enviado notificaciones.
- Se conservaron CSS, ads.txt, robots.txt, configuración Vercel, URLs canónicas y etiquetas AdSense. Cambian tres JS de datos/presentación; no es un rediseño.

## Fuentes deportivas
- https://ncache.chivasdecorazon.com.mx/es/noticias/41917/As-jugarn-las-Chivas-la-Gran-Final-del-Apertura-2026 (horarios oficiales publicados por Chivas).
- https://www.tolucafc.com/noticias/con-garra-hasta-el-final (Cruz Azul 2–0 Toluca, global 3–2).
- https://mexico.as.com/futbol/futbol-mexicano/chivas-vs-monterrey-en-vivo-goles-y-resultado-del-guadalajara-en-semifinal-liga-mx-2026-online-f202612-d/ (Chivas 1–1 Monterrey).
- https://www.tudn.com/futbol/liga-mx/cruz-azul-vs-toluca-en-vivo-vuelta-semifinales-liga-mx-apertura-2026-minuto-a-minuto-partido (ida Monterrey–Chivas 0–0 y resultado Cruz Azul–Toluca).

## Pruebas locales
`node audit-seo.js`: 224 URLs indexables localmente, 5,171 enlaces internos, cero incidencias del script y cero huérfanas. Comprobación adicional: canonical y viewport únicos/presentes en las 224 URLs (viewport presente), ausencia de noindex, cero destinos de enlaces internos inexistentes, fechas coincidentes en ambos sitemaps, 79 fichas de resultados estáticas, dos fichas de final en portada y partidos. Comparación con ZIP previo: CSS, ads.txt, configuración Vercel, robots y marcado AdSense preservados. `node tools/import-snapshot.cjs --check` pasa. Validación sintáctica JS y simulación IndexNow pasan. No se ha ejecutado prueba visual ni rastreo de Bingbot de producción.

## Publicación y recuperación
1. Extraer el ZIP, subir el contenido de la carpeta del proyecto a GitHub y desplegar en Vercel.
2. Verificar que la portada, partidos, resultados, tabla, final, robots.txt y ambos sitemaps responden correctamente. Comprobar el ads.txt.
3. En la raíz local del proyecto, ejecutar `python tools/indexnow-submit.py` (solo vista previa). Una vez desplegado exactamente este código, ejecutar `python tools/indexnow-submit.py --submit`. El script comprueba la clave publicada y el hash de cada HTML; ante diferencia detiene el envío. HTTP 200/202 confirma recepción, no indexación. No ejecutar repetidamente sobre contenido sin cambios. El script deja un recibo local al aceptar el envío.
4. En https://www.bing.com/webmasters/ comprobar Inspección de URL y URL activa para portada, tabla, partidos, final y resultados; confirmar rastreo permitido, canonical y estado de indexación. Revisar Explorador de sitios y notificaciones. Reenviar sitemap si hay error o versión anterior. Si Bing informa exclusión por calidad o error persistente, seguir el motivo específico y solicitar asistencia, sin cambios masivos.
5. Comparar impresiones/clics en ventanas de 7 y 28 días después de la publicación, además del estado de indexación. No se garantiza recuperación.

Documentación oficial: https://www.indexnow.org/documentation y https://www.bing.com/webmasters/help/url-inspection-55a30305.

## Mantenimiento del snapshot
La fecha global ahora representa el corte más reciente de partidos, y los conjuntos de estadísticas conservan sus fechas originales. El importador permite cortes de fuentes anteriores a la fecha global. El renderizador histórico contiene textos de semifinales y supuestos de fecha única; se agregó un guard de seguridad que detiene su ejecución en este snapshot mixto para evitar que deshaga las mejoras y atribuya datos antiguos a una fecha nueva. Debe adaptarse antes de utilizarlo otra vez con este formato. No existe actualización automática ni API conectada. Para este release se actualizaron HTML y JS de forma dirigida y se validaron sus datos.
