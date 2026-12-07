# Datos de FutbolMX

Fuente local: data/snapshot.json. Corte aplicado: 3 de diciembre de 2026. El sitio publica HTML estático y no consulta un proveedor deportivo desde el navegador.

1. Preparar un JSON revisado con el mismo contrato del snapshot. Mantener fuentes, corte, equipos, clasificaciones, encuentros y los campos desconocidos como null. No completar resultados con ceros.
2. Ejecutar: node tools/import-snapshot.cjs ruta/al/corte.json
3. Sólo para un endpoint autorizado que entregue este contrato: node tools/import-snapshot.cjs --url https://proveedor-autorizado.example/corte.json
4. Ejecutar: node tools/import-snapshot.cjs --check
5. Ejecutar: node tools/render-snapshot.cjs
6. Revisar las páginas y los párrafos editoriales relativos a jornadas, líderes, fechas y cobertura. El generador mantiene el corte numérico y bloques principales; una temporada o contexto nuevo requiere revisión editorial de las plantillas.
7. Revisar diferencia de archivos, enlaces, resultados y versión móvil antes de subir manualmente.

El importador usa timeout de 15 segundos, ETag cuando el proveedor lo entrega y respaldo data/snapshot.last-good.json. Rechaza retroceder el corte, datos incoherentes y resultados finales posteriores al corte. Un error conserva el snapshot anterior. Un import válido no modifica por sí solo el HTML publicado; hay que generar y revisar.

No se ha configurado proveedor, credencial, scraping, cron ni despliegue. El comando de ejemplo es documentación, no un servicio activo. No incorporar claves en HTML, JavaScript público o URLs con credenciales.

La versión V7 usa AdSense y ads.txt. No se incluyen los espacios publicitarios anteriores. Consultar CHANGELOG_V7_0.md antes de regenerar. El script tools/seo-v7.py es una revisión editorial específica del corte de diciembre, no ejecutar sobre una temporada nueva sin adaptar.
