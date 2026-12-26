// Dibuja los cuadros de una toma con la tarjeta grafica. Lo llama hacer.py; no se usa a mano.
//   node dibujante.mjs '{"historia","toma","w","e","D","cuadros":[...],"navegadores":2,"gpu":true}'
// Abre pocos navegadores, los deja abiertos y les reparte tandas cortas: el que acaba pide otra.
import {spawn} from 'node:child_process'; import {readFileSync,writeFileSync,existsSync,renameSync,mkdirSync} from 'node:fs'; import {join,dirname} from 'node:path'; import {fileURLToPath} from 'node:url';
const A=dirname(fileURLToPath(import.meta.url)).replaceAll('\\','/'),q=JSON.parse(process.argv[2]),NAV=['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Google/Chrome/Application/chrome.exe'].find(existsSync);
const esp=ms=>new Promise(r=>setTimeout(r,ms)),abiertos=[]; const url=x=>encodeURI(`file:///${A}/dibuja.html`)+`#historia=${q.historia}&toma=${q.toma}&w=${q.w}&e=${q.e}&espera=1`;
async function abre(i){
  const d=join(q.D,'nav'+i); mkdirSync(d,{recursive:true});
  const p=spawn(NAV,['--headless=new','--remote-debugging-port=0','--user-data-dir='+d,'--no-first-run','--disable-extensions','--disable-background-networking','--disable-background-timer-throttling','--disable-renderer-backgrounding',...(q.gpu===false?['--disable-gpu']:['--ignore-gpu-blocklist','--enable-gpu-rasterization','--use-angle=d3d11',...(q.intel?[]:['--force_high_performance_gpu'])]),...(q.extra||[]),'about:blank'],{stdio:'ignore'}); let pt;
  for(let k=0;k<300&&!pt;k++){await esp(30);try{const L=readFileSync(join(d,'DevToolsActivePort'),'utf8').split('\n');if(L.length>1)pt=L[0]}catch{}} if(!pt)throw Error('el navegador no abre');
  let pag; for(let k=0;k<50&&!pag;k++){pag=(await (await fetch(`http://127.0.0.1:${pt}/json/list`)).json()).find(x=>x.type=='page');if(!pag)await esp(30)}
  const ws=new WebSocket(pag.webSocketDebuggerUrl); await new Promise((r,m)=>{ws.onopen=r;ws.onerror=m}); let n=0; const P={};
  ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&P[m.id]){P[m.id][0](m);delete P[m.id]}}; ws.onclose=()=>Object.values(P).forEach(x=>x[1](Error('el navegador se cerro')));
  const cdp=(method,params={})=>new Promise((r,m)=>{P[++n]=[r,m];ws.send(JSON.stringify({id:n,method,params}))});
  const di=async x=>{const r=await cdp('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true});if(r.error||r.result.exceptionDetails)throw Error(JSON.stringify(r.error||r.result.exceptionDetails).slice(0,900));return r.result.result.value};
  const o={cierra:async()=>{try{await Promise.race([cdp('Browser.close'),esp(1500)])}catch{}try{p.kill()}catch{}},di}; abiertos.push(o);
  await cdp('Page.navigate',{url:url()}); for(let k=0;;k++){const r=await di("typeof tramo=='function'?'si':(document.body&&document.body.textContent.startsWith('ERROR')?document.body.textContent:'')").catch(()=>'');if(r=='si')break;if(r||k>400)throw Error('El dibujo no arranca: '+r);await esp(20)}
  return o}
let fallo,yaRev; const rev=new Promise(r=>yaRev=r); if(!q.revisa)yaRev([]); try{
  const t0=Date.now(),L=[...q.cuadros],T=q.tanda||8; let listos=0; const total=L.length;
  await Promise.all(Array.from({length:Math.max(q.revisa?1:0,Math.min(q.navegadores||3,Math.ceil(L.length/T)))},async(_,i)=>{const o=await abre(i);if(!i&&q.revisa){const r=await o.di('revisaLista()').catch(e=>{yaRev([]);throw e});yaRev(r.faltas);console.log('REV|'+JSON.stringify(r));if(r.faltas.length){L.length=0;return}}while(L.length){const c=L.splice(0,T),r=await o.di(`tramo(${JSON.stringify(c)})`).catch(async e=>{if((await rev).length)return null;throw e});if(!r)return;r.forEach((b,k)=>{const f=join(q.D,String(c[k]).padStart(4,'0')+'.jpg');writeFileSync(f+'.tmp',Buffer.from(b,'base64'));renameSync(f+'.tmp',f)});listos+=c.length}}));
  console.log(JSON.stringify({cuadros:total,listos,ms:Date.now()-t0}));
}catch(e){fallo=e}finally{await Promise.all(abiertos.map(o=>o.cierra()))}
if(fallo){console.error(String(fallo.message||fallo));process.exit(1)} process.exit(0)
