"""Idempotent editorial SEO pass; no network, no fabrication of sports results."""
from pathlib import Path
import json,re,html,datetime
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parent.parent
snap=json.loads((root/'data/snapshot.json').read_text()); data=snap['runtime']['data']; cutoff=snap['cutoff']; revision='2026-12-08'
E=html.escape
changed=set()
def write(p,s):
 if p.read_text()!=s: p.write_text(s); changed.add(p.name)
def meta(s,title,desc):
 s=re.sub(r'<title>.*?</title>',lambda _:f'<title>{E(title)}</title>',s,flags=re.S)
 def tag(m):
  t=m.group(); key=re.search(r'(?:name|property)=["\']([^"\']+)',t)
  if not key:return t
  val=title if key[1] in ('og:title','twitter:title') else desc if key[1] in ('description','og:description','twitter:description') else None
  return re.sub(r'content=(["\']).*?\1',lambda _:f'content="{E(val)}"',t,count=1) if val else t
 s=re.sub(r'<meta\b[^>]*>',tag,s)
 seen=set()
 def schema(m):
  d=json.loads(m[1]); typ=d.get('@type')
  if typ=='WebPage':
   if 'WebPage' in seen:return ''
   seen.add('WebPage');d.update(name=title,description=desc,dateModified=revision)
   return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
  return m.group()
 return re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,s,flags=re.S)
for t0 in data['teams']:
 t=t0['team']; slug=t['slug']; name=t['name']; r=next(x for x in data['standings'] if x['team']['id']==t['id'])
 games=sorted([f for f in data['fixtures'] if t['id'] in [f['teams']['home']['id'],f['teams']['away']['id']] and f['fixture']['status']['short'] in ['FT','AET','PEN']],key=lambda f:f['fixture']['date'],reverse=True)[:5]
 rows=[]
 for f in games:
  home,away=f['teams']['home'],f['teams']['away']; h,a=f['goals']['home'],f['goals']['away']; local=home['id']==t['id']; rival=away if local else home; gf,ga=(h,a) if local else (a,h); outcome='Victoria' if gf>ga else 'Empate' if gf==ga else 'Derrota';date=f['fixture']['date'][:10]
  rows.append(f'<tr><td><time datetime="{date}">{date}</time></td><td><a href="equipo-{E(rival["slug"])}.html">{E(rival["name"])}</a></td><td>{"Local" if local else "Visitante"}</td><td>{gf}–{ga}</td><td>{outcome}</td><td>{E(f["league"]["round"])}</td></tr>')
 for prefix in ['equipo-','cuando-juega-']:
  p=root/(prefix+({'pumas-unam':'pumas','tigres-uanl':'tigres'}.get(slug,slug) if prefix=='cuando-juega-' else slug)+'.html')
  if not p.exists():continue
  s=p.read_text();s=re.sub(r'<!-- SEO-V8 START -->.*?<!-- SEO-V8 END -->','',s,flags=re.S)
  title=(f'¿Cuándo juega {name}? Calendario y horarios | FútbolMX' if prefix=='cuando-juega-' else f'{name}: resultados, tabla y partidos Liga MX | FútbolMX')
  desc=(f'Consulta el calendario registrado de {name}, rivales, horarios y resultados disponibles de Liga MX. Incluye fecha de corte y programación pendiente.' if prefix=='cuando-juega-' else f'Consulta la posición de {name} en Liga MX, sus partidos registrados, marcadores, rivales y rendimiento de local y visitante. Datos con fecha de corte.')
  s=meta(s,title,desc)
  if prefix=='cuando-juega-':
   s=re.sub(r'(<h1[^>]*>.*?</h1>)\s*<p>.*?</p>',lambda m:m[1]+f'<p>Consulta la programación registrada de {E(name)} y los resultados disponibles. Corte deportivo: {cutoff}; las fechas anteriores son archivo, no próximos partidos confirmados.</p>',s,count=1,flags=re.S)
   s=re.sub(r'<h2>Siguiente partido de ([^<]*)</h2>',r'<h2>Archivo de programación de \1</h2>',s)
   s=s.replace('Esta tabla muestra el siguiente compromiso liguero, no el calendario completo de todas sus competencias.','Esta tabla conserva un compromiso del archivo, no el calendario completo ni una confirmación de próximos partidos.')
  if rows:
   table='<div class="table-scroll" tabindex="0" role="region" aria-label="Resultados registrados"><table><caption>Últimos encuentros finalizados disponibles de '+E(name)+'</caption><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in ['Fecha','Rival','Condición','Marcador a favor–en contra','Resultado','Fase'])+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>'
  else:table='<p>No hay marcadores finalizados disponibles en el archivo para este club.</p>'
  # Full results on club page only; agenda links to club to avoid duplication.
  if prefix=='equipo-':
   block=f'<section class="section fmx-data-section" id="resultados-registrados"><div class="container"><article class="prose-card"><h2>Resultados recientes de {E(name)} en el archivo</h2><p>Corte: <time datetime="{cutoff}">{cutoff}</time>. Se muestran hasta cinco partidos finalizados disponibles; el archivo es parcial y no equivale necesariamente a los últimos cinco oficiales.</p>{table}<p><a href="resultados.html">Consultar todos los resultados registrados</a> · <a href="tabla.html">Comparar posiciones y rendimiento local/visitante</a></p></article></div></section>'
  else:block=f'<section class="section fmx-data-section"><div class="container"><article class="prose-card"><h2>Resultados y calendario de {E(name)}</h2><p>La programación corresponde al corte {cutoff}; si una fecha ya pasó, consulta su resultado en la fuente oficial. <a href="equipo-{slug}.html#resultados-registrados">Ver marcadores recientes de {E(name)}</a> · <a href="partidos.html">Consultar programación por club</a>.</p></article></div></section>'
  # insert immediately after existing cut module, whose closing section is balanced here
  idx=s.index('</section>',s.index('id="corte-equipo"') if 'id="corte-equipo"' in s else s.index('<main'))+len('</section>');s=s[:idx]+'<!-- SEO-V8 START -->'+block+'<!-- SEO-V8 END -->'+s[idx:];write(p,s)
# Static HTML is always explicitly historical, even without JS. Runtime may still show genuinely future fixtures.
for p in root.glob('*.html'):
 s=p.read_text(); old=s
 s=re.sub(r'(\bSemifinales · )(?:Programado|Reprogramado)(</span>)',r'\1Programación del corte (estado por verificar)\2',s)
 if p.name=='index.html':
  s=s.replace('<span>Próximo destacado</span>','<span>Encuentro destacado del corte</span>').replace('>Próximos partidos</h2>','>Partidos registrados en el calendario</h2>').replace('Encuentros destacados con fecha, hora y competición.','Programación del corte disponible; verifica el estado si la fecha ya pasó.')
 if p.name=='calendario-liga-mx.html':s=s.replace('Calendario Liga MX: próximos partidos</h2>','Calendario Liga MX: programación del corte</h2>')
 if s!=old:write(p,s)
for filename in ['sitemap.xml','sitemap-prioritario.xml']:
 p=root/filename;s=p.read_text()
 def update(m):
  b=m.group();loc=re.search(r'<loc>https://futbolmx.vercel.app/(.*?)</loc>',b)
  if loc and (loc[1] or 'index.html') in changed:return re.sub(r'<lastmod>.*?</lastmod>',f'<lastmod>{revision}</lastmod>',b)
  return b
 write(p,re.sub(r'<url>.*?</url>',update,s,flags=re.S))
print(json.dumps({'changed':sorted(changed),'cutoff':cutoff},ensure_ascii=False))
