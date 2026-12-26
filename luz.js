// ESTILO "contraluz": un color por lugar, sombra dura, filo de luz en las personas y sombra en el suelo. Se carga despues de historia.js.
// Solo se enciende si la toma pide "estilo":"contraluz"; con cualquier otro estilo este archivo no cambia nada.
// Los colores de cada luz vienen de la historia, en CONTRALUZ (historia.js). Si una luz no tiene, usa BASE.
if((HP.get('e')||TOMA.estilo)=='contraluz'){
const BASE={dir:[.93,-.37],filo:'#ff8a5c',brillo:'#ffc79a',sombra:'rgba(22,14,84,.40)',suelo:'rgba(10,10,58,.55)',ambiente:'rgba(40,60,190,.16)'},TABLA=globalThis.CONTRALUZ||{};let LZ=BASE;
ESTILOS.contraluz={...ESTILOS.gouache,nom:'Contraluz',que:'Un color por lugar, filo de luz y sombra en el suelo',tono:(r,g,b)=>{const [h,s,l]=hsl(r,g,b);return rgb(h,Math.min(1,s*1.08),l*.97)}};
for(const k in TABLA)if(LUCES[k])Object.assign(LUCES[k],TABLA[k].colores);
globalThis.alPonerLuz=n=>{LZ={...BASE,...TABLA[n]}};
// recuerda cada figura que se dibuja, para poder repetirla corrida
let PZ=[],EN=false;for(const n of ['beginPath','moveTo','lineTo','arc','quadraticCurveTo','ellipse','closePath']){const g=CP[n];CP[n]=function(...a){if(EN){if(n=='beginPath')PZ=[];else{if(n=='moveTo'||!PZ.length)PZ.push(new Path2D());PZ[PZ.length-1][n](...a)}}return g.apply(this,a)}}
const capa0=capa;capa=function(x,rect){capa0(x,rect);if(!EN||x._v=='#fff8ea'||x._v==C.negro||!PZ.length)return;const [a,b,d,e]=x._b,w=d-a,h=e-b,M=x.getTransform(),k=Math.hypot(M.a,M.b)||1;if(Math.min(w,h)*k<W*.03)return;
 const q=Math.min(w,h)*.20,an=-Math.atan2(M.b,M.a),dx=(LZ.dir[0]*Math.cos(an)-LZ.dir[1]*Math.sin(an))*q,dy=(LZ.dir[0]*Math.sin(an)+LZ.dir[1]*Math.cos(an))*q,G=4*W/k,todo=new Path2D();PZ.forEach(p=>todo.addPath(p));
 x.save();x.clip(todo);for(const p of PZ){const z=new Path2D();z.rect(a-G,b-G,w+2*G,h+2*G);z.addPath(p,new DOMMatrix().translate(dx,dy));x.clip(z,'evenodd')}_R.set.call(x,LZ.sombra);_FR.call(x,a-q,b-q,w+2*q,h+2*q);x.restore()};
const hoja=()=>{const k=document.createElement('canvas');k.width=W;k.height=H;return k.getContext('2d')};let La,Lb,Lc;
const persona0=persona;
persona=function(o,v,t){if(!La||La.canvas.width!=W){La=hoja();Lb=hoja();Lc=hoja()}const fin=c,z=aCam([o.p[0],o.p[1]+1.2,o.p[2]])[2];La.clearRect(0,0,W,H);c=La;EN=true;try{persona0(o,v,t)}finally{EN=false;c=fin}
 const sobre=(x,modo)=>{x.globalCompositeOperation=modo};
 // sombra en el suelo: la silueta acostada hacia la camara, lejos de la luz
 const pie=aCam(o.p),alto=pr([o.p[0],o.p[1]+1.7,o.p[2]]);if(pie[2]>.4&&!CERCA){const A=pan(pie),B=pr(V(o.p,[-.75,0,.55])),h=A[1]-alto[1];Lb.clearRect(0,0,W,H);Lb.save();Lb.setTransform(1,0,-(B[0]-A[0])/h,-(B[1]-A[1])/h,A[0]+(B[0]-A[0])/h*A[1]-A[0],A[1]+(B[1]-A[1])/h*A[1]);Lb.drawImage(La.canvas,0,0);Lb.setTransform(1,0,0,1,0,0);sobre(Lb,'source-in');_R.set.call(Lb,LZ.suelo);_FR.call(Lb,0,0,W,H);Lb.restore();c.drawImage(Lb.canvas,0,0)}
 // color del ambiente sobre la figura, para que pertenezca al cuarto
 La.save();sobre(La,'source-atop');_R.set.call(La,LZ.ambiente);_FR.call(La,0,0,W,H);La.restore();
 // filo de luz por DENTRO del contorno, para que la tinta quede entera. Un punto recibe luz si, caminando hacia ella, se sale pronto de la figura
 // y no vuelve a entrar en un buen tramo: asi el brazo le hace sombra al cuerpo, y un hueco pequeño no deja una mancha suelta
 const k0=cl(.013*K.f/Math.max(z,.3),W*.002,W*.013),g=cl(.022*K.f/Math.max(z,.3),W*.003,W*.016);
 for(const [m,col,al] of [[2.4,LZ.filo,.45],[1,LZ.brillo,.95]]){const D=u=>Lb.drawImage(La.canvas,-LZ.dir[0]*u,-LZ.dir[1]*u);Lb.clearRect(0,0,W,H);sobre(Lb,'source-over');D(k0);sobre(Lb,'destination-out');for(let u=k0+g*m,n=0;n<9;n++,u+=g*1.1)D(u);
  sobre(Lb,'source-in');_R.set.call(Lb,col);_FR.call(Lb,0,0,W,H);sobre(Lb,'source-over');
  Lc.clearRect(0,0,W,H);Lc.filter=`blur(${g*.32}px)`;Lc.drawImage(Lb.canvas,0,0);Lc.filter='none';   // los extremos se apagan suave, sin escalon
  La.save();sobre(La,'source-atop');La.globalAlpha=al;La.drawImage(Lc.canvas,0,0);La.restore()}
 fin.drawImage(La.canvas,0,0)};
// la ventana y el rayo van en la pared, DETRAS de los objetos: nada de lo que esta delante se tiñe
globalThis.enPared=()=>{const s=c._sin;c._sin=1;if(LZ.ventana)for(let i=0;i<4;i++){const x=.35+i*.42;cara([[x,1.5,-3.17],[x+.32,1.5,-3.17],[x+.02,3.1,-3.17],[x-.30,3.1,-3.17]],LZ.ventana,0)}c._sin=s;
 if(LZ.rayo){c.save();c.globalCompositeOperation='screen';const g=c.createLinearGradient(W,0,W*.1,H*.75);g.addColorStop(0,LZ.rayo);g.addColorStop(1,LZ.rayo.replace(/[\d.]+\)$/,'0)'));_R.set.call(c,g);_BP.call(c);_M.call(c,W*1.02,-H*.02);_LT.call(c,W*.62,-H*.02);_LT.call(c,-W*.15,H*.72);_LT.call(c,W*.42,H*.86);c.closePath();_F.call(c);c.restore()}};
}
