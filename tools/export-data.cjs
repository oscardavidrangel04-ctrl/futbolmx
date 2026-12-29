// Exportación local. La publicación de HTML y la revisión editorial se hacen por separado.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const folder=path.resolve(__dirname,'..');
const snapshot=JSON.parse(fs.readFileSync(path.join(folder,'data/snapshot.json'),'utf8'));
require('./import-snapshot.cjs').validate(snapshot);
const {manual,data}=snapshot.runtime;
const {standings,teams,fixtures}=data;
const enc=JSON.stringify;
const current=fixtures.filter(x=>x.league.round.startsWith('Clausura 2027'));
const previous=fixtures.filter(x=>!current.includes(x));
assert.equal(current.length,153,'Revisar fase final o cambio de torneo');
assert.equal(previous.length,167);
const pairs=new Set();
for(let i=1;i<=17;i++){
 const days=current.filter(x=>x.league.round==='Clausura 2027 · J'+i);
 assert.equal(days.length,9);
 const ids=days.flatMap(x=>[x.teams.home.id,x.teams.away.id]);
 assert.equal(new Set(ids).size,18);
 for(const x of days)pairs.add([x.teams.home.id,x.teams.away.id].sort().join('-'));
}
assert.equal(pairs.size,153);
const regular=previous.filter(x=>x.league.round.startsWith('Jornada '));
assert.equal(regular.length,153);
for(const row of standings){
 for(const side of ['home','away']){
  const other=side==='home'?'away':'home',games=regular.filter(x=>x.teams[side].id===row.team.id);
  const stat=row[side];
  assert.equal(games.length,stat.played);
  assert.equal(games.filter(x=>x.goals[side]>x.goals[other]).length,stat.win);
  assert.equal(games.filter(x=>x.goals[side]===x.goals[other]).length,stat.draw);
  assert.equal(games.reduce((s,x)=>s+x.goals[side],0),stat.goals.for);
  assert.equal(games.reduce((s,x)=>s+x.goals[other],0),stat.goals.against);
 }
}
const header='// Generado con tools/export-data.cjs\nwindow.FMX_MANUAL='+enc(manual)+';\n';
function pack(games,includeTable){
 const collection=[...new Set(games.map(f=>f.source))];
 const rows=games.map(({fixture,teams,league,goals,source,observedAt,...rest})=>[
  fixture.id,fixture.date,fixture.status.short,fixture.venue,teams.home.id,teams.away.id,
  league.round,goals.home,goals.away,collection.indexOf(source),observedAt,rest]);
 return header+'{\nconst clubs='+enc(teams)+';\nconst sources='+enc(collection)+';\nconst list='+enc(rows)+';\n'+
 'const byId=Object.fromEntries(clubs.map(({team})=>[team.id,team]));\n'+
 'const items=list.map(([id,date,short,venue,h,a,round,g,b,s,observedAt,extra])=>({fixture:{id,date,status:{short},venue},teams:{home:byId[h],away:byId[a]},league:{round},goals:{home:g,away:b},source:sources[s],observedAt,...extra}));\n'+
 (includeTable?'window.FMX_DEMO={teams:clubs,standings:'+enc(standings)+',fixtures:items};\n':
 'window.FMX_DEMO=window.FMX_DEMO||{teams:clubs};\nwindow.FMX_DEMO.fixtures=(window.FMX_DEMO.fixtures||[]).concat(items);\n')+'}\n';
}
const files={'agenda.js':pack(current,true),'archivo.js':pack(previous,false),'clasificacion.js':header+'window.FMX_DEMO='+enc({standings,teams})+';\n','demo.js':header+'window.FMX_DEMO='+enc(data)+';\n'};
for(const [file,body] of Object.entries(files)){
 const target=path.join(folder,file);
 if(process.argv.includes('--write'))fs.writeFileSync(target,body);
 else assert.equal(fs.readFileSync(target,'utf8').replaceAll('\r\n','\n'),body,'Actualizar '+file);
}
console.log('OK · 153 partidos por torneo, tabla del Apertura conciliada y 14 eliminatorias (partidos). Revisar HTML por separado.');

