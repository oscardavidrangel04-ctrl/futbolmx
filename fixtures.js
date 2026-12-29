const fixtures=window.FMX_DEMO?.fixtures||[];
let filter='upcoming',shown=9;
const normalized=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const dayMX=new Intl.DateTimeFormat('en-CA',{year:'numeric',month:'2-digit',day:'2-digit',timeZone:'America/Mexico_City'});
const currentDate=()=>dayMX.format(new Date());
function draw(){
  const today=currentDate();
  const todays=fixtures.filter(f=>f.fixture.date.slice(0,10)===today);
  const summary=FMX.$('agenda-hoy');
  if(summary)summary.textContent='Hoy en CDMX ('+today.split('-').reverse().join('/')+'). '+(todays.length?todays.map(f=>f.teams.home.name+' vs '+f.teams.away.name+' · '+(f.timeConfirmed===false?'por confirmar':FMX.fmtTime(f.fixture.date))).join(' / '):'Sin juegos registrados para esta fecha en la agenda consultada.');

  const raw=normalized(FMX.$('search')?.value).trim();const q=({guadalajara:'chivas',rayados:'monterrey',aguilas:'america','la maquina':'cruz azul'})[raw]||raw;
  const round=FMX.$('fixtureRound')?.value||'';
  const list=fixtures.filter(f=>(!q||normalized(f.teams.home.name+' '+f.teams.away.name).includes(q))&&(!round||f.league?.round===round)&&(filter==='all'||(filter==='today'&&f.fixture.date.slice(0,10)===today)||(filter==='finished'&&FMX.isFinished(f))||(filter==='upcoming'&&FMX.isUpcoming(f))||(filter==='live'&&FMX.isLive(f))||(filter==='pending'&&FMX.needsUpdate(f))||(filter==='postponed'&&f.fixture.status.short==='PST'))).sort((a,b)=>filter==='finished'?new Date(b.fixture.date)-new Date(a.fixture.date):new Date(a.fixture.date)-new Date(b.fixture.date));
  FMX.$('fixturesGrid').innerHTML=list.slice(0,shown).map(f=>{
    const label=FMX.isFinished(f)?'Finalizado':f.fixture.status.short==='PST'?'Aplazado':f.fixture.status.short==='CANC'?'Cancelado':FMX.needsUpdate(f)?'Sin resultado actualizado':FMX.isUpcoming(f)?(f.rescheduled?'Reprogramado':'Programado'):FMX.isLive(f)?'En juego':'Estado por confirmar';
    const score=f.goals?.home!=null&&f.goals?.away!=null?`${f.goals.home} - ${f.goals.away}`:'—';
    const inner=`<div class="match-meta"><strong>${FMX.fmtDate(f.fixture.date)}</strong><span>${f.timeConfirmed===false?'Hora no confirmada':FMX.fmtTime(f.fixture.date)+' CDMX'}</span></div><p>${FMX.esc(f.league?.round||'')} · ${label}</p><div class="match-body"><div class="mini-team">${FMX.logo(f.teams.home.logo,f.teams.home.name)}<span>${FMX.esc(f.teams.home.name)}</span></div><span class="match-score">${score}</span><div class="mini-team"><span>${FMX.esc(f.teams.away.name)}</span>${FMX.logo(f.teams.away.logo,f.teams.away.name)}</div></div><p>${FMX.esc(f.fixture.venue?.name||'Sede por confirmar')}</p>${f.note?'<p class="notice">'+FMX.esc(f.note)+'</p>':''}${f.source?.startsWith('https://')?'<p><small><a href="'+FMX.esc(f.source)+'" target="_blank" rel="noopener noreferrer">Fuente del encuentro</a></small></p>':''}${f.url?'<div class="scoreboard-foot"><span>Ficha del encuentro</span><span>Ver partido →</span></div>':''}`;
    return `<article class="match" id="partido-${f.fixture.id}">${inner}${f.url?'<p><a href="'+FMX.esc(f.url)+'">Ver ficha del encuentro</a></p>':''}</article>`;
  }).join('')||'<div class="empty">No hay partidos para estos filtros en el corte disponible. Prueba «Todos» para consultar el archivo. La ausencia de programación futura no significa que no haya partidos oficiales.</div>';
  const more=FMX.$('mas-juegos');
  more.hidden=list.length<=shown;
  const count=FMX.$('fixtureCount');if(count)count.textContent='Se muestran '+Math.min(shown,list.length)+' de '+`${list.length} encuentros.`;
}
function resetList(){shown=9;draw()}
FMX.$('mas-juegos').addEventListener('click',()=>{shown+=18;draw()});
FMX.$('search')?.addEventListener('input',resetList);
const statusFilter=FMX.$('statusFilter');
if(statusFilter){statusFilter.value=filter;statusFilter.addEventListener('change',e=>{filter=e.target.value;resetList()})}
const fixtureRound=FMX.$('fixtureRound');
if(fixtureRound){fixtureRound.innerHTML='<option value="">Todas las jornadas</option>'+[...new Set(fixtures.map(f=>f.league?.round).filter(Boolean))].map(r=>`<option value="${FMX.esc(r)}">${FMX.esc(r)}</option>`).join('');fixtureRound.addEventListener('change',()=>{if(fixtureRound.value){filter='all';statusFilter.value=filter}resetList()});fixtureRound.closest('[data-query-controls]').hidden=false}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)draw()});
FMX.setDataState(false,window.FMX_MANUAL?.updatedAt);
draw();
