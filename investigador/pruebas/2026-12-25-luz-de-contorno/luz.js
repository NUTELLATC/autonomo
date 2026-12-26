// PRUEBA de luz de contorno. Se carga despues de historia.js y antes de pinta.js. No cambia dibujos, poses ni camaras.
// 1 paleta de escena  2 sombra dura en cada pieza  3 filo de luz en la silueta  4 sombra larga en el suelo  5 ventana y haz de luz
const LZ={dir:[.86,-.51],filo:'#ff8a5c',brillo:'#ffc79a',sombra:'rgba(22,14,84,.40)',suelo:'rgba(10,10,58,.55)',ventana:'#f2707a',ambiente:'rgba(40,60,190,.16)'};
ESTILOS.contraluz={...ESTILOS.gouache,nom:'Contraluz',tono:(r,g,b)=>{const [h,s,l]=hsl(r,g,b);return rgb(h,Math.min(1,s*1.08),l*.97)}};
Object.assign(LUCES.blanca,{cielo:'#2d4fae',pared:'#3a62c4',pared2:'#2a4a9e',suelo:'#27418f',techo:'#1f3580',lampara:'#ffd9b8'});
// recuerda cada figura que se dibuja para poder repetirla corrida
let PZ=[];const g1={};
for(const n of ['beginPath','moveTo','lineTo','arc','quadraticCurveTo','ellipse','closePath']){g1[n]=CP[n];CP[n]=function(...a){if(n=='beginPath')PZ=[];else{if(n=='moveTo'||!PZ.length)PZ.push(new Path2D());PZ[PZ.length-1][n](...a)}return g1[n].apply(this,a)}}
let EN=false;const capa0=capa;
capa=function(x,rect){capa0(x,rect);if(!EN||x._v=='#fff8ea'||x._v==C.negro||!PZ.length)return;const [a,b,d,e]=x._b,w=d-a,h=e-b,M=x.getTransform(),k=Math.hypot(M.a,M.b)||1;if(Math.min(w,h)*k<W*.03)return;
 const q=Math.min(w,h)*.20,an=-Math.atan2(M.b,M.a),dx=(LZ.dir[0]*Math.cos(an)-LZ.dir[1]*Math.sin(an))*q,dy=(LZ.dir[0]*Math.sin(an)+LZ.dir[1]*Math.cos(an))*q,G=4*W/k,todo=new Path2D();PZ.forEach(p=>todo.addPath(p));
 x.save();x.clip(todo);for(const p of PZ){const z=new Path2D();z.rect(a-G,b-G,w+2*G,h+2*G);z.addPath(p,new DOMMatrix().translate(dx,dy));x.clip(z,'evenodd')}_R.set.call(x,LZ.sombra);_FR.call(x,a-q,b-q,w+2*q,h+2*q);x.restore()};
const hoja=()=>{const k=document.createElement('canvas');k.width=W;k.height=H;return k.getContext('2d')};let La,Lb;
const persona0=persona;
persona=function(o,v,t){if(!La||La.canvas.width!=W){La=hoja();Lb=hoja()}const fin=c,z=aCam([o.p[0],o.p[1]+1.2,o.p[2]])[2];La.clearRect(0,0,W,H);c=La;EN=true;try{persona0(o,v,t)}finally{EN=false;c=fin}
 // sombra en el suelo: la silueta acostada hacia la camara, lejos de la luz
 const pie=aCam(o.p),alto=pr([o.p[0],o.p[1]+1.7,o.p[2]]);if(pie[2]>.4){const A=pan(pie),B=pr(V(o.p,[-.75,0,.55])),h=A[1]-alto[1];Lb.clearRect(0,0,W,H);Lb.save();Lb.setTransform(1,0,-(B[0]-A[0])/h,-(B[1]-A[1])/h,A[0]+(B[0]-A[0])/h*A[1]-A[0],A[1]+(B[1]-A[1])/h*A[1]);Lb.drawImage(La.canvas,0,0);Lb.setTransform(1,0,0,1,0,0);Lb.globalCompositeOperation='source-in';_R.set.call(Lb,LZ.suelo);_FR.call(Lb,0,0,W,H);Lb.restore();c.drawImage(Lb.canvas,0,0)}
 // color del ambiente sobre la figura, para que pertenezca al cuarto
 La.save();La.globalCompositeOperation='source-atop';_R.set.call(La,LZ.ambiente);_FR.call(La,0,0,W,H);La.restore();
 // filo de luz por DENTRO del contorno: la silueta corrida un trazo, menos ella misma corrida un poco mas. Asi la tinta queda entera
 const k0=cl(.013*K.f/Math.max(z,.3),W*.002,W*.013),g=cl(.022*K.f/Math.max(z,.3),W*.003,W*.016);for(const [m,col,al] of [[2.4,LZ.filo,.45],[1,LZ.brillo,.95]]){const D=u=>Lb.drawImage(La.canvas,-LZ.dir[0]*u,-LZ.dir[1]*u);Lb.clearRect(0,0,W,H);Lb.globalCompositeOperation='source-over';D(k0);Lb.globalCompositeOperation='destination-out';D(k0+g*m);Lb.globalCompositeOperation='source-in';_R.set.call(Lb,col);_FR.call(Lb,0,0,W,H);Lb.globalCompositeOperation='source-over';La.save();La.globalCompositeOperation='source-atop';La.globalAlpha=al;La.drawImage(Lb.canvas,0,0);La.restore()}
 fin.drawImage(La.canvas,0,0)};
function ventana(){const s=c._sin;c._sin=1;for(let i=0;i<4;i++){const x=.35+i*.42;cara([[x,1.5,-3.17],[x+.32,1.5,-3.17],[x+.02,3.1,-3.17],[x-.30,3.1,-3.17]],LZ.ventana,0)}c._sin=s}
function haz(){c.save();c.globalCompositeOperation='screen';const g=c.createLinearGradient(W,0,W*.1,H*.75);g.addColorStop(0,'rgba(255,150,120,.42)');g.addColorStop(1,'rgba(255,120,120,0)');_R.set.call(c,g);c.beginPath();c.moveTo(W*1.02,-H*.02);c.lineTo(W*.62,-H*.02);c.lineTo(-W*.15,H*.72);c.lineTo(W*.42,H*.86);c.closePath();_F.call(c);c.restore()}
{const f0=PIEZAS.escena.f;PIEZAS.escena.f=(t,o)=>{const [a,b,d]=f0(t,o);return[()=>{a();ventana();haz()},b,d]}}
