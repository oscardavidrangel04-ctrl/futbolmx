# FutbolMX: optimización aplicada y comprobaciones

Trabajo realizado en la carpeta principal **C:/Users/Casa/Documents/Proyectos de google/FutbolMX_V6_8_BRECHA_SEMRUSH/FutbolMX_V6_8_BRECHA_SEMRUSH**. No se desplegó a producción. Corte deportivo solicitado: **27 de octubre de 2026**; revisión del proyecto: **28 de octubre de 2026**.

Se conserva el respaldo anterior a los cambios en la carpeta superior: \respaldo-integral-20261028.zip. Las URLs, redirecciones existentes, verificación Mitgo, código AdSense y enlace CPA de AliExpress se conservaron.

## Cambios aplicados

- Eliminado el cargador del popunder de common.js y sus dominios de la política de seguridad. La búsqueda final en código activo no devuelve referencias al identificador ni a sus dominios.
- Implementados los tres códigos de Adsterra proporcionados, sin alterar sus claves: banner móvil 320×50, banner de escritorio 300×250 y native. Cada formato usa su documento aislado; las variables atOptions no se pisan.
- Banner entre bloques de contenido en **200 páginas**. Native, separado y antes del bloque de afiliado, en **28 páginas** con contenido suficiente. Se evitó añadir ambos formatos a páginas muy cortas. Nunca se colocan encima de tablas, marcadores o controles.
- Carga al acercarse a 300 px del área visible mediante IntersectionObserver; alternativa con scroll/resize cuando no existe. Espacio reservado, una carga por espacio y mensaje de recuperación ante error del script. Sin popups propios ni navegación automática. No se añadió preconnect sin una mejora demostrada.
- Quince imágenes de contenido convertidas a WebP conservando texto alternativo y dimensiones. Peso conjunto: **28,334,704 → 3,130,804 bytes**, reducción **89.0%**. Se mantienen los originales y la imagen PNG social para compatibilidad; sus dimensiones Open Graph ahora reflejan 1730×909.
- Cabeceras de caché moderadas: HTML se revalida, recursos sin nombre versionado tienen caché de un día y los documentos publicitarios de una hora. No se aplica immutable a archivos que pueden cambiar conservando nombre.
- Exclusión de herramientas, notas, respaldos y caché de mantenimiento del despliegue mediante .vercelignore.
- Títulos y descripciones de tabla y partidos ajustados a sus consultas e intención real. Se conserva su URL, canonical y H1. Calendario actualizado a la programación siguiente sin eliminar los anclajes del archivo de la Jornada 11.
- Clasificación principal antes de los desgloses de local y visitante. Tablas con cabeceras semánticas, regiones desplazables con teclado, filtros por club y estados coherentes. Los alias Guadalajara/Chivas funcionan.
- Corregidas referencias a cortes antiguos, el alcance de los últimos 20 torneos (19 campeones proclamados por Clausura 2020 sin campeón) y el estado EventScheduled de eventos pasados no confirmados. No se inventó un estado final.

## Datos deportivos

La clasificación varonil reúne 18 clubes, con PJ/G/E/P/GF/GC/DG/Pts y desgloses de local/visitante. Se verificaron las sumas por fila y entre ambos desgloses; los goles globales a favor y en contra coinciden. La fuente es [Liga MX](https://ligamx.net/).

El sitio contiene **38 resultados confirmados**: jornadas 8, 9, 10 y 14 completas, más dos encuentros de la Jornada 11. La Jornada 14 se contrastó con las crónicas y el [resumen oficial](https://ligamx.net/cancha/detallenoticia/48093/lo-que-dejo-la-jornada-14). Los marcadores anteriores conservan su procedencia de archivo. **No es el archivo completo del torneo**: los registros sin confirmación siguen identificados como pendientes.

Se incorporaron **11 próximos encuentros al corte**: nueve de la Jornada 15 y dos reprogramados de la Jornada 7. Se conserva la fecha de origen de la jornada. La hora de Cruz Azul–León y la sede de Pachuca–Tigres se señalan por confirmar porque las publicaciones oficiales consultadas difieren; no se escogió una versión arbitrariamente. Contraste: [previa oficial J15](https://ligamx.net/cancha/detallenoticia/48094/donde-ver-los-partidos-de-la-jornada-15-del-apertura-2026).

Las páginas de clubes y agendas existentes reciben posición, puntos, balance y próximos encuentros del mismo conjunto de datos. Portada, tabla, partidos y resultados comparten ese corte. El simulador mantiene su carácter hipotético y ahora parte de la clasificación actualizada.

Goleo varonil y femenil muestran 20 registros de cada competencia, con goles y minutos. La tabla de [Liga MX Femenil](https://ligafemenil.mx/) incluye 18 clubes en dos grupos con posición, PJ, DG y puntos; los demás campos no se completan con cifras de septiembre. [Liga de Expansión MX](https://ligabbvaexpansion.mx/) incorpora 16 clubes con la clasificación completa disponible y ocho próximos partidos.

Las páginas de resultados y agenda femenil, así como resultados de Expansión, mantienen aviso explícito de cobertura incompleta. Las guías de Liguilla y Play-in conservan el formato de ocho clasificados y la final con tiempos extra/penales en caso de empate global, contrastado con la [guía del Apertura 2026 de FOX Deportes](https://www.foxdeportes.com/liga-mx/nota/todo-lo-que-debes-saber-del-apertura-2026-de-la-liga-mx). El historial no adjudica un campeón al Apertura en curso. Las capacidades de estadios no se alteraron sin una comprobación nueva; no se afirma que todas las sedes estén recertificadas al corte.

## Actualización y HTML

data/snapshot.json es la fuente revisada; tools/import-snapshot.cjs valida los campos, aritmética, fechas, estados, identificadores y corte. Puede importar un JSON local o una URL HTTPS expresamente autorizada; tiene timeout, ETag/304 y conserva la última versión válida. Una entrada inválida no reemplaza los datos ni el HTML publicado.

tools/render-snapshot.cjs valida de nuevo y genera demo.js y los bloques HTML. Es repetible: ejecutar de nuevo sin cambiar el corte produce cero cambios. No depende de peticiones externas del navegador para mostrar las tablas o los partidos principales. Las fechas sin hora confirmada se muestran como fecha, sin fabricar una hora.

No hay proveedor de datos autorizado configurado, API key ni tarea automática activa. La herramienta prepara la actualización desde una fuente licenciada/revisada; **no realiza scraping periódico ni publica sola**. Un corte nuevo exige revisar también los párrafos editoriales de contexto antes de desplegar.

## Bing: decisiones basadas en los cinco CSV

Periodo real de los datos: 9 de septiembre–24 de octubre de 2026, exportado el 27. El resumen suma **48,677 impresiones, 274 clics y CTR 0.563%**. El detalle de páginas y consultas es parcial y no se suma al resumen.

La clasificación es A: **2 URLs**, B: **47**, C: **0**, D: **0**. Otras **176 URLs del sitemap no aparecen en el export**: se documentan en E como ausentes, no como prueba de cero impresiones o de falta de indexación. Los dos registros A apenas tienen dos y una impresiones; se conservan, sin tratarlos como evidencia suficiente de rendimiento estable.

| URL | Impresiones | Clics | CTR | Posición Bing | Grupo |
|---|---:|---:|---:|---:|---|
| [/tabla.html](https://futbolmx.vercel.app/tabla.html) | 33885 | 160 | 0.47% | 6.94 | B |
| [/partidos.html](https://futbolmx.vercel.app/partidos.html) | 12708 | 78 | 0.61% | 6.76 | B |
| [/jornada-9-liga-mx-2026.html](https://futbolmx.vercel.app/jornada-9-liga-mx-2026.html) | 225 | 5 | 2.22% | 6.72 | B |
| [/simulador.html](https://futbolmx.vercel.app/simulador.html) | 126 | 7 | 5.56% | 4.65 | B |
| [/jornada-7-liga-mx-2026.html](https://futbolmx.vercel.app/jornada-7-liga-mx-2026.html) | 115 | 2 | 1.74% | 7.72 | B |
| [/cuantos-partidos-tiene-liga-mx.html](https://futbolmx.vercel.app/cuantos-partidos-tiene-liga-mx.html) | 111 | 6 | 5.41% | 3.32 | B |
| [/jornada-14-liga-mx-2026.html](https://futbolmx.vercel.app/jornada-14-liga-mx-2026.html) | 92 | 0 | 0.00% | 6.97 | B |
| [/](https://futbolmx.vercel.app/) | 87 | 0 | 0.00% | 7.25 | B |
| [/cuando-juega-leon.html](https://futbolmx.vercel.app/cuando-juega-leon.html) | 80 | 2 | 2.50% | 7.11 | B |
| [/jornada-12-liga-mx-2026.html](https://futbolmx.vercel.app/jornada-12-liga-mx-2026.html) | 75 | 4 | 5.33% | 6.59 | B |
| [/jornada-13-liga-mx-2026.html](https://futbolmx.vercel.app/jornada-13-liga-mx-2026.html) | 72 | 1 | 1.39% | 7.46 | B |

Prioridad principal: tabla.html y partidos.html, que concentran 46,593 impresiones del detalle. Se reforzaron las consultas tabla general Liga MX 2026, tabla de posiciones y partidos Liga MX con contenido que responde a ellas: datos actuales, calendario, filtros y explicación de los cortes. Jornada 9 conserva sus resultados y URL; Jornada 14 ahora aporta sus nueve marcadores; las agendas de clubes enlazan la información pertinente.

Escritorio: 41,430 impresiones/188 clics (CTR 0.454%). Móvil: 7,247/86 (CTR 1.187%). Esto respalda probar ambos dispositivos. El código de país ww se conserva sin atribuirlo a México. Tres filas de consultas tienen dos clics y una impresión; se registran como anomalías y no se usan para priorizar. El conjunto contiene 275 consultas, no 275 páginas.

Los CSV no incluyen informes de exclusión, cobertura, inspección de URL, errores de rastreo ni estado de sitemap. No permiten concluir por qué Google o Bing excluyen una página. Tampoco deben leerse como resultados de Google. La redirección existente de Jornada 7 se conserva; cualquier cambio de esa ruta necesita evaluar el historial y su intención primero.

## Pruebas y rendimiento

- Auditoría de **225 HTML del sitio**, sitemap principal de **224 URLs** y sitemap prioritario de 15. Sin enlaces internos rotos, anclajes rotos, IDs duplicados, errores JSON-LD ni duplicados de title/description/canonical. Cada página tiene un H1.
- Noindex del sitio conservado sólo en equipo.html, que ya redirige; los tres documentos publicitarios adicionales son noindex y no están en el sitemap.
- Sin recursos locales faltantes. Sintaxis válida en 29 JavaScript y las dos herramientas de mantenimiento.
- **39 combinaciones de página/tamaño en Edge y 39 en Chrome**, anchos 320, 390 y 1366 px: sin desbordamiento horizontal ni errores de ejecución propios; menú, Escape, búsqueda, filtros y enlaces de integración comprobados. No se probó Safari o Firefox.
- Sin JavaScript: 18 filas de tabla general, nueve resultados de J14, 11 encuentros programados al corte y 38 resultados presentes en HTML.
- Importador: acepta el corte válido y rechaza puntos incoherentes, resultado futuro, PJ negativo y desglose inconsistente. La regeneración repetida no duplica módulos.
- Publicidad: pruebas con proveedor simulado, error de red y peticiones reales. Un solo banner del tamaño correspondiente y un native; atOptions ausente del documento principal; recuperación ante error y cero duplicados al volver a desplazar. La última prueba real no mostró errores de ejecución ni bloqueos CSP. **La carga del script no demuestra entrega de creatividad, impresiones ni ingresos**; eso requiere comprobar el dominio publicado y el panel de Adsterra.

Medianas de tres ejecuciones por caso. Edge local, 390×844, contextos nuevos, sin limitación artificial de red/CPU. Se midieron las mismas cuatro páginas antes y después. Son observaciones de laboratorio, no Lighthouse, PageSpeed ni datos de usuarios reales. Las cifras de bytes corresponden a recursos del documento principal en la medición inicial; no representan todo el tráfico de iframes de terceros ni todo el recorrido de la página.

| Página | Peticiones externas | LCP ms antes → después | Bytes iniciales antes → después | CLS observado antes → después |
|---|---|---:|---:|---:|
| index.html | Bloqueadas | 156 → 148 | 1,896,480 → 176,713 | 0.000 → 0.000 |
| index.html | Permitidas | 148 → 144 | 1,896,480 → 421,546 | 0.000 → 0.000 |
| tabla.html | Bloqueadas | 140 → 144 | 48,724 → 69,023 | 0.000 → 0.000 |
| tabla.html | Permitidas | 140 → 144 | 48,724 → 313,779 | 0.000 → 0.000 |
| partidos.html | Bloqueadas | 128 → 124 | 1,515,830 → 69,688 | 0.000 → 0.000 |
| partidos.html | Permitidas | 120 → 120 | 1,515,830 → 314,526 | 0.000 → 0.000 |
| estadios-de-liga-mx.html | Bloqueadas | 124 → 128 | 30,811 → 35,056 | 0.000 → 0.000 |
| estadios-de-liga-mx.html | Permitidas | 136 → 132 | 30,811 → 279,892 | 0.000 → 0.000 |

El CSP inicial bloqueaba AdSense y el popunder sólo se activaba en el hostname público; por tanto, el antes con peticiones externas permitidas **no equivale a toda la publicidad activa en producción**. Después AdSense sí puede cargar. Se añade esta limitación para no atribuir una ventaja artificial a la comparación. La optimización de peso de las imágenes es independiente de esa diferencia. No se declara una mejora de INP: las interacciones sintéticas no sustituyen el percentil de usuarios reales. Lighthouse no estaba instalado y no se obtuvo una medición pública de PageSpeed. Las metas LCP≤2.5 s, INP≤200 ms y CLS<0.1 deben comprobarse tras publicar con tráfico real.

## Archivos y evidencia

Principales cambios: common.js, demo.js, fixtures.js, home.js, styles.css, vercel.json, fmx-ads.js, fmx-ads.css, ads/native.html, ads/mobile.html, ads/rectangle.html, data/snapshot.json, tools/import-snapshot.cjs, tools/render-snapshot.cjs, sitemaps, páginas estadísticas/calendario/clubes y referencias de imágenes. La lista individual está en [archivos-modificados.csv](archivos-modificados.csv); la clasificación de URLs de Bing en [bing-urls.csv](bing-urls.csv). Las modificaciones publicitarias o de imágenes no significan que se haya reescrito editorialmente cada una de las 225 páginas.

La carpeta de evidencia conserva las auditorías, mediciones y pruebas. Los cinco CSV originales no se modificaron. El sitio principal está en Documentos/Proyectos de google; la carpeta de Descargas contiene las herramientas y evidencia de esta sesión, no una nueva versión publicable.

## Pendientes concretos

1. Subida manual de la carpeta principal cuando el propietario decida publicar. Después, comprobar la entrega del HTML, los headers de Vercel, la verificación Mitgo/AdSense y las creatividades de Adsterra.
2. Confirmar hora de Cruz Azul–León y sede de Pachuca–Tigres; completar resultados restantes de J11–13 y nuevas agendas/resultados femeniles y de Expansión con fuentes verificables.
3. Configurar una fuente de datos autorizada si se desea un flujo recurrente. No hay actualización automática activa.
4. Obtener informes de indexación/inspección de Search Console y Bing para diagnosticar exclusiones concretas. Las URLs ausentes del export no se enviaron masivamente a indexación.
5. Medir CWV reales y revisar CTR por URL tras acumular un periodo comparable. No se garantiza una posición ni la indexación por estos cambios.
