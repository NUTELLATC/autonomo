// LIBRERIA DE ESTILOS. Cada ficha cambia linea, color, relleno y papel; los dibujos y la camara no cambian.
// Para anadir un estilo: copia una ficha, cambia el nombre y sus valores. Se carga despues de motor.js.
//  linea  color del contorno        grosor  1 = igual que el motor      temblor 1 = igual que el motor
//  tono   funcion que cambia cada color (r,g,b de 0 a 1)                mapa    colores fijos: {'#original':'#nuevo'}
//  capa   textura que se pinta encima de cada pieza                     final   acabado de todo el cuadro
//  borde  false = piezas sin contorno, con sombra (papel recortado)     doble   segunda pasada de lapiz
const hsl=(r,g,b)=>{const M=Math.max(r,g,b),m=Math.min(r,g,b),l=(M+m)/2,d=M-m;if(!d)return[0,0,l];const s=d/(1-Math.abs(2*l-1)+1e-9);let h=M==r?((g-b)/d)%6:M==g?(b-r)/d+2:(r-g)/d+4;return[(h*60+360)%360,Math.min(1,s),l]};
const rgb=(h,s,l)=>{const k=(1-Math.abs(2*l-1))*s,x=k*(1-Math.abs((h/60)%2-1)),m=l-k/2,q=h<60?[k,x,0]:h<120?[x,k,0]:h<180?[0,k,x]:h<240?[0,x,k]:h<300?[x,0,k]:[k,0,x];return q.map(a=>a+m)};
const lum=(r,g,b)=>.3*r+.59*g+.11*b,rampa=(L,P)=>{L=cl(L);for(let i=1;i<P.length;i++)if(L<=P[i][0]){const u=(L-P[i-1][0])/(P[i][0]-P[i-1][0]);return P[i-1][1].map((a,j)=>mix(a,P[i][1][j],u))}return P[P.length-1][1]},H3=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)/255);
const ESTILOS={
 tinta_plana:{nom:'Tinta plana',que:'El de la escena que te gustó',linea:'#0c0c14',grosor:1,temblor:1},
 gouache:{nom:'Gouache con grano',que:'Pintura mate, luz suave y grano',linea:'#120d18',grosor:1.12,temblor:1.7,tono:(r,g,b)=>{let[h,s,l]=hsl(r,g,b);if(h>195&&h<250){h=mix(h,204,.7);s*=.62;l*=.72}else{s*=.74;l*=.93}return rgb(h,s,l)},capa:'pintura',final:'penumbra'},
 papel:{nom:'Papel recortado',que:'Sin contorno, piezas con sombra',linea:'#3a2530',grosor:.62,temblor:.4,borde:false,tono:(r,g,b)=>{let[h,s,l]=hsl(r,g,b);if(l<.12)return[.17,.13,.20];return rgb(h,s*.68,mix(l,.60,.16))},capa:'fibra'},
 comic:{nom:'Cómic de puntos',que:'Colores vivos y sombra de puntitos',linea:'#0a0a12',grosor:1.35,temblor:.5,mapa:{'#0d55b8':'#1899d6','#0a3b86':'#0c5fb0','#2b7bdc':'#7fd6f5'},tono:(r,g,b)=>{let[h,s,l]=hsl(r,g,b);return rgb(h,Math.min(1,s*1.25),cl((l-.5)*1.12+.53))},capa:'puntos'},
 lapiz:{nom:'Lápiz',que:'Grafito gris sobre papel claro',linea:'#2b2a2e',grosor:.62,temblor:2.2,doble:1,tono:(r,g,b)=>{const L=lum(r,g,b),v=L<.09?.20:mix(.50,.985,Math.pow(L,.55));return[v,v*.985,v*.95]},capa:'rayas',final:'papel'},
 tinta_oro:{nom:'Tinta y oro',que:'Noche de grabado: oro y azul oscuro',linea:'#05060c',grosor:1.1,temblor:1.2,tono:(r,g,b)=>{const L=lum(r,g,b);return r>=b?rampa(L,[[0,H3('#0a0806')],[.10,H3('#1c120c')],[.38,H3('#96561f')],[.62,H3('#d99a35')],[1,H3('#ffe9b0')]]):rampa(L,[[0,H3('#04060d')],[.30,H3('#0d1c33')],[.55,H3('#24476b')],[1,H3('#c6d9e2')]])},capa:'grabado',final:'penumbra'},
 acuarela:{nom:'Acuarela',que:'Lavados claros y línea fina',linea:'#3a2b30',grosor:.55,temblor:1.4,tono:(r,g,b)=>{let[h,s,l]=hsl(r,g,b);const q=rgb(h,s*.82,l);return lum(r,g,b)<.09?[.24,.19,.25]:q.map(a=>mix(a,1,.27))},capa:'manchas',final:'papel'}};

let E=ESTILOS.tinta_plana,_tex={},_col={};
function ponEstilo(n){if(!ESTILOS[n])throw Error('No existe el estilo '+n+'. Hay: '+Object.keys(ESTILOS).join(', '));E=ESTILOS[n];_tex={};_col={}}
const tono=v=>{if(_col[v])return _col[v];if(E.mapa&&E.mapa[v])return _col[v]=E.mapa[v];if(!E.tono)return v;return _col[v]='#'+E.tono(...H3(v)).map(a=>Math.round(cl(a)*255).toString(16).padStart(2,'0')).join('')};
// texturas hechas con numeros fijos: siempre salen iguales
const ruido=(n,p)=>{const g=[];for(let i=0;i<p*p;i++)g.push(fijo(i+p*31));return(x,y)=>{const a=x/n*p,b=y/n*p,i=Math.floor(a),j=Math.floor(b),u=sm(a-i),w=sm(b-j),q=(i,j)=>g[(i%p)+(j%p)*p];return mix(mix(q(i,j),q(i+1,j),u),mix(q(i,j+1),q(i+1,j+1),u),w)}};
function textura(k){if(_tex[k])return _tex[k];const n=k=='puntos'?28:k=='rayas'||k=='grabado'?48:512,q=document.createElement('canvas');q.width=q.height=n;const x=q.getContext('2d');
 if(k=='puntos'){x.fillStyle='rgba(10,8,40,.42)';for(const [a,b] of [[7,7],[21,21]]){x.beginPath();x.arc(a,b,5.4,0,7);_F.call(x)}}
 else if(k=='rayas'||k=='grabado'){_S.set.call(x,k=='rayas'?'rgba(40,38,46,.42)':'rgba(4,5,10,.62)');_L.set.call(x,k=='rayas'?2:2.6);for(let i=-48;i<96;i+=k=='rayas'?8:12){x.beginPath();x.moveTo(i,48);x.lineTo(i+48,0);_K.call(x)}}
 else{const R=k=='manchas'?[[5,.55],[11,.3],[40,.15]]:k=='fibra'?[[60,.5],[170,.5]]:[[6,.35],[90,.25],[230,.4]],f=R.map(([p])=>ruido(n,p)),im=x.createImageData(n,n),am=k=='manchas'?44:k=='fibra'?30:k=='papel'?34:46;for(let i=0;i<n*n;i++){let v=0;R.forEach(([,w],j)=>v+=w*f[j](i%n,Math.floor(i/n)));v=(v-.5)*2;const a=Math.min(1,Math.abs(v)*1.6);im.data.set(v<0?[20,12,40,a*am]:[255,248,225,a*am*.8],i*4)}x.putImageData(im,0,0)}
 const p=x.createPattern(q,'repeat');p.setTransform(new DOMMatrix().scale(Math.max(W/1080,.2)));return _tex[k]=p}

/* --- gancho: todo lo que el motor pinta pasa por aqui --- */
const CP=CanvasRenderingContext2D.prototype,D_=n=>Object.getOwnPropertyDescriptor(CP,n),_R=D_('fillStyle'),_S=D_('strokeStyle'),_L=D_('lineWidth'),_F=CP.fill,_K=CP.stroke,_FR=CP.fillRect,_BP=CP.beginPath,_M=CP.moveTo,_LT=CP.lineTo,_A=CP.arc;
const esC=v=>typeof v=='string'&&v[0]=='#'&&v.length==7;
Object.defineProperty(CP,'fillStyle',{get(){return _R.get.call(this)},set(v){this._v=v;_R.set.call(this,esC(v)?tono(v):v)}});
Object.defineProperty(CP,'strokeStyle',{get(){return _S.get.call(this)},set(v){_S.set.call(this,v==C.negro?E.linea:esC(v)?tono(v):v)}});
Object.defineProperty(CP,'lineWidth',{get(){return _L.get.call(this)},set(v){_L.set.call(this,v*E.grosor)}});
const mas=(q,x,y)=>{const b=q._b;if(!b)return;if(x<b[0])b[0]=x;if(y<b[1])b[1]=y;if(x>b[2])b[2]=x;if(y>b[3])b[3]=y};
CP.beginPath=function(){this._b=[1e9,1e9,-1e9,-1e9];_BP.call(this)};CP.moveTo=function(x,y){mas(this,x,y);_M.call(this,x,y)};CP.lineTo=function(x,y){mas(this,x,y);_LT.call(this,x,y)};CP.arc=function(x,y,r,...a){mas(this,x-r,y-r);mas(this,x+r,y+r);_A.call(this,x,y,r,...a)};
function capa(x,rect){const k=E.capa;if(!k||x._v=='#fff8ea'||x._v==C.negro&&k!='pintura'&&k!='fibra')return;let [a,b,d,e]=x._b;if(d-a>3*W||e-b>3*H||a<-2*W||b<-2*H){a=Math.max(a,0);b=Math.max(b,0);d=Math.min(d,W);e=Math.min(e,H)}const w=d-a,h=e-b;if(!(w>W*.010&&h>W*.010))return;const antes=_R.get.call(x),pon=f=>{_R.set.call(x,f);_F.call(x)};
 const deg=(c0,c1,c2)=>{const g=x.createLinearGradient(a,b,a+w*.75,b+h);g.addColorStop(0,c0);g.addColorStop(.5,c1);g.addColorStop(1,c2);return g};
 const zona=(u,t)=>{if(w>W*.97||w<W*.045)return;x.save();x.clip();const z=new Path2D();z.moveTo(d+1,b-1);z.lineTo(d+1,e+1);z.lineTo(a+w*(u-.25),e+1);z.lineTo(a+w*(u+.12),b-1);z.closePath();_R.set.call(x,textura(t));_F.call(x,z);x.restore()};
 if(k=='pintura'){pon(deg('rgba(255,226,176,.20)','rgba(60,30,60,0)','rgba(18,8,48,.36)'));pon(textura('grano'))}
 if(k=='fibra'){pon(deg('rgba(255,255,255,.10)','rgba(0,0,0,0)','rgba(20,10,30,.10)'));pon(textura('fibra'))}
 if(k=='puntos')zona(.62,'puntos');
 if(k=='rayas'){zona(.55,'rayas')}
 if(k=='grabado'){pon(deg('rgba(255,214,130,.12)','rgba(0,0,0,0)','rgba(2,3,10,.40)'));zona(.60,'grabado')}
 if(k=='manchas'){pon(textura('manchas'));pon(deg('rgba(255,255,255,.30)','rgba(255,255,255,0)','rgba(40,20,70,.16)'))}
 _R.set.call(x,antes)}
CP.fill=function(...q){_F.apply(this,q);if(!this._sin&&!q.length&&this._b)capa(this)};
CP.fillRect=function(x,y,w,h){_FR.call(this,x,y,w,h);if(E.capa&&!this._sin&&w>=W){this.beginPath();this.moveTo(x,y);this.lineTo(x+w,y);this.lineTo(x+w,y+h);this.lineTo(x,y+h);capa(this)}};
CP.stroke=function(){if(E.doble){this.save();this.globalAlpha*=.75;_K.call(this);this.translate(W*.0016*Math.sin(S*2.1+1),W*.0016*Math.cos(S*1.7));this.globalAlpha*=.6;_K.call(this);this.restore()}else _K.call(this)};
const sinCapa=f=>{const a=c._sin;c._sin=1;f();c._sin=a},sombraP=(dib,l)=>{c.save();const k=cl(l,W*.0035,W*.012);dib();for(const [d,a] of [[1.5,.20],[.8,.30]]){c.save();c.translate(k*.9*d,k*1.3*d);dib();_R.set.call(c,`rgba(16,6,26,${a})`);_F.call(c);c.restore()}c.restore()};
const sub=p=>{p.forEach((q,i)=>{const j=Math.sin(i*12.9+S*7.7)*.9*E.temblor*W/1080;i?c.lineTo(q[0]+j,q[1]-j):c.moveTo(q[0]+j,q[1]-j)});c.closePath()};
traza=function(p,cer=true){c.beginPath();p.forEach((q,i)=>{const j=Math.sin(i*12.9+S*7.7)*.9*E.temblor*W/1080;i?c.lineTo(q[0]+j,q[1]-j):c.moveTo(q[0]+j,q[1]-j)});if(cer)c.closePath()};
tinta=function(p,f,lw,cer=true){if(p.length<2)return;if(E.borde===false&&f&&cer){if(lw)sombraP(()=>traza(p),lw*1.4);traza(p);c.fillStyle=f;c.fill();if(lw)canto();return}traza(p,cer);if(f){c.fillStyle=f;c.fill()}if(lw){c.strokeStyle=C.negro;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke()}};
solido=function(L,f,m=.011){const hs=[];let z=0;for(const q of L){const a=q.map(aCam),zz=a.reduce((s,v)=>s+v[2],0)/a.length;if(zz<NZ*1.6||a.some(v=>v[2]<NZ*.5))continue;hs.push(casco(a.map(pan)));z=zz}if(!hs.length)return;const w=gr(m,z),todo=()=>{c.beginPath();hs.forEach(sub)};
 if(E.borde===false){sombraP(todo,w*2.2);for(const h of hs){traza(h);canto()}}else sinCapa(()=>{for(const h of hs){traza(h);_R.set.call(c,E.linea);_F.call(c);c.strokeStyle=C.negro;c.lineWidth=w*2;c.lineJoin='round';_K.call(c)}});todo();c.fillStyle=f;c.fill();return hs};
// filo claro del papel, solo en estilos sin contorno
function canto(){_S.set.call(c,'rgba(255,250,235,.22)');_L.set.call(c,W*.0016);_K.call(c)}
// acabado de todo el cuadro
function acabado(x){if(!E.final)return;if(E.final=='penumbra'){const g=x.createRadialGradient(W/2,H*.46,W*.45,W/2,H*.5,H*.62);g.addColorStop(0,'rgba(6,4,18,0)');g.addColorStop(1,'rgba(6,4,18,.40)');_R.set.call(x,g);_FR.call(x,0,0,W,H)}else{_R.set.call(x,textura('papel'));_FR.call(x,0,0,W,H)}}
