from pathlib import Path
from bs4 import BeautifulSoup as BS
import json,re,html,xml.etree.ElementTree as ET
root=Path('.');s=json.loads(Path('data/snapshot.json').read_text()); d=s['runtime']['data']; date='2026-12-03'; pub='ca-pub-1606770348282610'; changed=set(); count=0
Path('ads.txt').write_text('google.com, pub-1606770348282610, DIRECT, f08c47fec0942fa0\n')
# Primary search-intent metadata, durable titles without falsely claiming real-time updates.
meta={
'index':('Liga MX 2026: tabla general, partidos y Liguilla | FútbolMX','Consulta la tabla final del Apertura 2026, resultados de Liguilla, semifinales, horarios y goleadores de Liga MX. Revisa la fecha de corte.'),
 'tabla':('Tabla general Liga MX Apertura 2026: posiciones finales | FútbolMX','Tabla general final de Liga MX Apertura 2026 tras la jornada 17: puntos, goles y los ocho clasificados a Liguilla. Consulta los 18 equipos.'),
 'partidos':('Partidos Liga MX: semifinales Apertura 2026 y horarios | FútbolMX','Consulta los próximos partidos de Liguilla: fechas y horarios del centro de México, sedes y resultados confirmados del Apertura 2026.'),
 'resultados':('Resultados Liga MX Apertura 2026: marcadores y Liguilla | FútbolMX','Marcadores confirmados de Liga MX Apertura 2026, cuartos de final y semifinales. Filtra por equipo y jornada en el archivo de resultados.'),
 'calendario-liga-mx':('Calendario Liga MX Apertura 2026: Liguilla y horarios | FútbolMX','Calendario de semifinales de Liga MX Apertura 2026, fechas de ida y vuelta, horarios CDMX y archivo de jornadas de fase regular.'),
 'llaves-liga-mx':('Llaves Liguilla Liga MX Apertura 2026: semifinales | FútbolMX','Revisa el cuadro de Liguilla Apertura 2026: resultados globales de cuartos, semifinalistas, próximos partidos y criterios de desempate.'),
 'semifinales-liga-mx':('Semifinales Liga MX Apertura 2026: fechas y resultados | FútbolMX','Chivas vs Monterrey y Cruz Azul vs Toluca: fechas, horarios, marcadores confirmados y cómo se define el pase a la final.'),
 'cuartos-de-final-liga-mx':('Cuartos de final Liga MX Apertura 2026: resultados | FútbolMX','Consulta los resultados de ida y vuelta, marcadores globales y los cuatro equipos que avanzaron a semifinales del Apertura 2026.'),
 'final-liga-mx':('Final Liga MX Apertura 2026: fechas y finalistas | FútbolMX','Consulta el estado de la final de Liga MX Apertura 2026, las semifinales que definirán a los finalistas y el formato de desempate.'),
 'tabla-de-goleo-liga-mx':('Tabla de goleo Liga MX Apertura 2026: goleadores finales | FútbolMX','Salomón Rondón lideró la fase regular con 17 goles. Consulta los máximos goleadores, sus clubes y el alcance de los datos.'),
 'tabla-liga-mx-femenil':('Tabla Liga MX Femenil Apertura 2026: posiciones finales | FútbolMX','Posiciones finales por grupos A y B del Apertura 2026 de Liga MX Femenil: puntos, partidos jugados y diferencia de goles.'),
 'tabla-de-goleo-liga-mx-femenil':('Tabla de goleo Liga MX Femenil Apertura 2026 | FútbolMX','Consulta las máximas goleadoras del Apertura 2026: Geyse, Higuera, Kgatlana y otras jugadoras, con equipo y goles.'),
 'semifinales-liga-mx-femenil':('Semifinales Liga MX Femenil Apertura 2026: cruces | FútbolMX','Consulta los cruces de semifinales femeniles del Apertura 2026 y los marcadores globales de cuartos de final.'),
 'tabla-liga-de-expansion-mx':('Tabla Liga de Expansión MX Apertura 2026: posiciones finales | FútbolMX','Clasificación final de la fase regular de Liga de Expansión MX Apertura 2026: 16 clubes, puntos, goles y diferencia.'),
 'simulador':('Simulador de tabla Liga MX: escenarios de puntos | FútbolMX','Simula escenarios hipotéticos de puntos con la tabla final del Apertura 2026. Herramienta educativa, no pronóstico de Liguilla.')}
source='https://ligamxhoy.com/resultados/'; ray='https://cfm2.rayados.com/es/noticias/21716/listos-los-dias-y-horarios-de-rayados-en-la-semifinal'; fem='https://ruzeta.com/liga/liga-mx-femenil/cuadro?torneo=apertura'; exp='https://mexico.as.com/futbol/futbol-mexicano/atletico-morelia-es-nuevo-campeon-de-la-liga-de-expansion-f202611-n/'
def block(title,body):return f'<section class="section" id="actualizacion-v7"><div class="container"><article class="prose-card"><h2>{title}</h2><p><small>Revisión: <time datetime="2026-12-03">3 de diciembre de 2026</time> · datos no en vivo.</small></p>{body}</article></div></section>'
quarter='<div class="table-scroll"><table><caption>Cuartos de final · marcadores globales</caption><thead><tr><th scope="col">Serie</th><th scope="col">Global</th><th scope="col">Clasificado</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in [('Chivas – Pachuca','5–3','Chivas'),('Cruz Azul – León','6–2','Cruz Azul'),('Monterrey – América','2–0','Monterrey'),('Toluca – Atlas','4–2','Toluca')])+'</tbody></table></div>'
semi=f'<div class="table-scroll"><table><caption>Semifinales · hora del centro de México</caption><thead><tr><th scope="col">Fecha</th><th scope="col">Partido</th><th scope="col">Marcador / hora</th></tr></thead><tbody><tr><td>2 dic</td><th scope="row">Toluca vs Cruz Azul</th><td>2–1</td></tr><tr><td>3 dic</td><th scope="row">Monterrey vs Chivas</th><td>Resultado por confirmar</td></tr><tr><td>5 dic</td><th scope="row">Cruz Azul vs Toluca</th><td>21:00</td></tr><tr><td>6 dic</td><th scope="row">Chivas vs Monterrey</th><td>20:07</td></tr></tbody></table></div><p>Fuentes: <a href="{source}">Marcadores</a> · <a href="{ray}">Calendario oficial de Rayados</a>. Si hay empate global, pasa el mejor ubicado en la fase regular.</p><p><a href="tabla.html">Tabla final</a> · <a href="resultados.html">Resultados</a> · <a href="calendario-liga-mx.html">Calendario</a></p>'
femquarter='<div class="table-scroll"><table><caption>Cuartos de final femeniles · global</caption><thead><tr><th scope="col">Serie</th><th scope="col">Global</th><th scope="col">Avanza</th></tr></thead><tbody><tr><th scope="row">Pumas – Tigres</th><td>7–3</td><td>Pumas</td></tr><tr><th scope="row">América – Toluca</th><td>6–0</td><td>América</td></tr><tr><th scope="row">Juárez – Chivas</th><td>1–1</td><td>Chivas</td></tr><tr><th scope="row">Pachuca – Monterrey</th><td>2–4</td><td>Monterrey</td></tr></tbody></table></div>'
fembody=f'<p>Las semifinalistas son Pumas, América, Chivas y Monterrey. Las series son Pumas–América y Chivas–Monterrey; la ida está prevista para la semana del 9 de diciembre. Confirma horarios y sedes con los clubes.</p>{femquarter}<p><a href="{fem}">Fuente: cuadro del torneo</a> · <a href="tabla-liga-mx-femenil.html">Tabla por grupos</a> · <a href="tabla-de-goleo-liga-mx-femenil.html">Goleadoras</a></p>'
expbody=f'<p>Atlético Morelia es campeón del Apertura 2026: ganó 4–1 la ida y perdió 1–3 la vuelta frente a Atlético La Paz, para un global de 5–4. La final terminó el 28 de noviembre. No se publica como próximo partido una cita ya disputada.</p><p><a href="{exp}">Fuente: AS México</a> · <a href="tabla-liga-de-expansion-mx.html">Tabla final de fase regular</a></p>'
modules={k:('Liguilla Apertura 2026: semifinales y resultados',semi+quarter) for k in ['llaves-liga-mx','semifinales-liga-mx','cuartos-de-final-liga-mx','final-liga-mx','index','partidos','calendario-liga-mx']};modules['tabla']=('Clasificados y cruces de Liguilla',quarter+'<p><a href="semifinales-liga-mx.html">Consulta las semifinales y sus horarios</a>. La Liguilla no modifica la clasificación de la fase regular.</p>');
for k in ['liga-mx-femenil','cuartos-de-final-liga-mx-femenil','semifinales-liga-mx-femenil','partidos-liga-mx-femenil','calendario-liga-mx-femenil','resultados-liga-mx-femenil']:modules[k]=('Liguilla femenil: cruces confirmados',fembody)
for k in ['liga-de-expansion-mx','partidos-liga-de-expansion-mx','resultados-liga-de-expansion-mx','tabla-liga-de-expansion-mx']:modules[k]=('Campeón del Apertura 2026',expbody)
modules['simulador']=('Alcance del simulador','<p>La fase regular ya terminó. Añadir puntos es un ejercicio hipotético y no cambia los clasificados reales ni predice ganadores de semifinales.</p><p><a href="tabla.html">Tabla final</a> · <a href="llaves-liga-mx.html">Llaves de Liguilla</a></p>')
# Replace dated paragraphs precisely instead of relabeling archives globally.
for f in sorted(root.glob('*.html')):
 if f.name.startswith('google'):continue
 raw=f.read_text(); soup=BS(raw,'html.parser'); head=soup.head; main=soup.main
 if not head or not main:continue
 name=f.stem; substantive=False
 # Remove legacy ad slots/scripts; AdSense Auto ads code once per public page.
 for el in soup.select('[data-fmx-ad],script[src="fmx-ads.js"],link[href="fmx-ads.css"]'):el.decompose()
 for el in head.select('script[src*="pagead/js/adsbygoogle.js"],meta[name="google-adsense-account"]'):el.decompose()
 tag=soup.new_tag('script',src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+pub,crossorigin='anonymous');tag['async']='';head.append(tag)
 head.append(soup.new_tag('meta',attrs={'name':'google-adsense-account','content':pub})); count+=1
 if name in meta:
  title,desc=meta[name];head.title.string=title
  for attr,key,val in [('name','description',desc),('property','og:title',title),('property','og:description',desc),('name','twitter:title',title),('name','twitter:description',desc)]:
   tag=head.find('meta',attrs={attr:key});
   if tag:tag['content']=val
   else:head.append(soup.new_tag('meta',attrs={attr:key,'content':val}))
  substantive=True
 # archive and refresh exact areas, preserving historic content as such
 if name=='tabla':
  for el in main.select('p,h2,span'):
   t=el.get_text(' ',strip=True)
   if t.startswith('Consulta la tabla general del Apertura 2026:'):el.string='Consulta la clasificación final del Apertura 2026 tras 17 jornadas: puntos, victorias, empates, derrotas y goles de los 18 clubes.'
   elif t.startswith('América encabeza este corte'):el.string='Chivas terminó líder con 33 puntos, seguido de Cruz Azul (32) y América (30). Pachuca clasificó octavo con 25 puntos.'
   elif t.startswith('La tabla general disponible corresponde al'):el.string='La fase regular concluyó tras la jornada 17. Busca un equipo para consultar sus puntos y goles; el filtro conserva su posición.'
   elif t.startswith('Los partidos pendientes de la Jornada 7'):el.clear();el.append(BS('Los partidos de fase regular ya concluyeron. Consulta <a href="llaves-liga-mx.html">las llaves de Liguilla</a>.','html.parser'))
   elif t.startswith('Corte: 27 de octubre') and 'Fuente:' in t:el.clear();el.append(BS(f'Corte: 3 de diciembre de 2026. Fuente: <a href="https://www.tycsports.com/estadisticas/liga-mx-mexico.html">TyC Sports</a>; resultados agregados al corte anterior.','html.parser'))
   elif t=='Apertura 2026 · corte del 27 de octubre':el.string='Apertura 2026 · fase regular finalizada'
 if name=='calendario-liga-mx':
  for el in main.select('p'):
   if el.get_text(' ',strip=True).startswith('Consulta el calendario de Liga MX Apertura 2026 con'):el.string='Consulta las fechas de semifinales del Apertura 2026 y el archivo de jornadas. Los horarios se expresan en hora del centro de México.'
 if name in ['tabla-de-goleo-liga-mx','tabla-de-goleo-liga-mx-femenil']:
  for el in main.select('p'):
   t=el.get_text(' ',strip=True)
   if t.startswith('Corte oficial del') or t.startswith('La tabla de goleo registra') or t.startswith('Corte: 27 de octubre') or t.startswith('Compara la fecha de corte'):el.string='Datos de goleo de fase regular consultados el 3 de diciembre de 2026. Se muestran registros seleccionados; los minutos no comprobados aparecen sin dato.'
 if name=='tabla-liga-mx-femenil':
  for el in main.select('p'):
   t=el.get_text(' ',strip=True)
   if t.startswith('Corte: 27 de octubre') or t.startswith('Este registro corresponde al') or t.startswith('Esta tabla pertenece a la competencia femenil'):el.string='Clasificación final de la fase regular tras 14 jornadas, reconstruida a partir de los grupos del corte anterior y los puntos finales publicados. Consulta las series de Liguilla por separado.'
 if name=='partidos-liga-de-expansion-mx':
  el=soup.find(id='corte-expansion-partidos');
  if el:el.decompose()
 if name in modules:
  old=soup.find(id='actualizacion-v7');
  if old:old.decompose()
  first=main.find('section',recursive=False)
  frag=BS(block(*modules[name]),'html.parser');
  if first:first.insert_after(frag)
  else:main.insert(0,frag)
  substantive=True
 if name=='index':
  for id,val in {'leaderName':'Chivas','leaderPts':'33','leaderWins':'9','leaderGD':'+12'}.items():
   el=soup.find(id=id)
   if el:el.string=val
 if name.startswith('cuando-juega-') and not name.endswith('femenil'):
  el=soup.find(id='corte-equipo')
  if el and not el.select('.match'):
   p=soup.new_tag('p');p.string='No hay un próximo encuentro confirmado en el corte disponible. No se muestran partidos antiguos como próximos.';el.article.append(p)
 # Use existing optimized social image, no visual change.
 for el in head.select('meta[property="og:image"],meta[name="twitter:image"]'):
  if el.get('content','').endswith('futbolmx-social-card.png'):el['content']=el['content'].replace('.png','.webp')
 # Update WebPage metadata only where content was substantively revised.
 if substantive:
  changed.add(f.name)
  for el in head.select('script[type="application/ld+json"]'):
   try:j=json.loads(el.string or '')
   except:continue
   if j.get('@type')=='WebPage':
    j['dateModified']=date
    if name in meta:j.update(name=meta[name][0],description=meta[name][1])
    el.string=json.dumps(j,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
 f.write_text(str(soup))
# Sitemap dates only for substantive changes; keep all indexed URLs and canonicals.
for fn in ['sitemap.xml','sitemap-prioritario.xml']:
 p=Path(fn);txt=p.read_text();txt=re.sub(r'<url>[\s\S]*?</url>',lambda m:re.sub(r'<lastmod>.*?</lastmod>',f'<lastmod>{date}</lastmod>',m.group()) if (re.search(r'<loc>https://futbolmx.vercel.app/(.*?)</loc>',m.group()) and (re.search(r'<loc>https://futbolmx.vercel.app/(.*?)</loc>',m.group()).group(1) or 'index.html') in changed) else m.group(),txt);p.write_text(txt)
print('AdSense pages:',count,'SEO modules/metadata:',len(changed))
