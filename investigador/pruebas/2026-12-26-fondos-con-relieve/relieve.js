// RELIEVE (prueba del investigador, 2026-12-26): cuarto y muelle con tablas, veta, sombras y objetos.
// Solo se enciende con &relieve=1 en la direccion, para comparar el mismo cuadro antes y despues.
if(HP.get('relieve')){
const tinte=(h,k)=>'#'+[1,3,5].map(i=>Math.round(cl(parseInt(h.slice(i,i+2),16)*k,0,255)).toString(16).padStart(2,'0')).join('');
const plano=f=>{const a=c._sin;c._sin=1;f();c._sin=a};              // sin grano ni degradado encima
const SOM='rgba(24,10,34,.42)',LUZ='rgba(255,224,170,.26)';
// pared de tablas en el plano z: cada tabla con su tono, borde claro arriba, sombra abajo, veta y clavos
function tablas(x0,x1,y0,y1,z,alto,col,sem,largo=2.2){let k=sem;for(let y=y0,j=0;y<y1-.01;y+=alto,j++){const Y=Math.min(y+alto,y1);let x=x0-fijo(sem+j)*largo*.8;while(x<x1){const a=Math.max(x,x0),b=Math.min(x+largo*(.75+.5*fijo(k+5)),x1);x+=largo*(.75+.5*fijo(k+5));k++;if(b<=a)continue;
 const f=tinte(col,.89+.17*fijo(k*3));cara([[a,y,z],[b,y,z],[b,Y,z],[a,Y,z]],f,.007);
 plano(()=>{const h=Y-y;cara([[a,y,z],[b,y,z],[b,y+h*.17,z],[a,y+h*.17,z]],SOM,0);cara([[a,Y-h*.10,z],[b,Y-h*.10,z],[b,Y,z],[a,Y,z]],LUZ,0);
  for(let i=0;i<3;i++){const u=a+(b-a)*fijo(k*7+i),l=(b-a)*(.2+.35*fijo(k+i*9)),v=y+h*(.3+.5*fijo(k*5+i));linea([[u,v,z],[Math.min(u+l*.5,b),v+h*.03,z],[Math.min(u+l,b),v,z]],.005,tinte(f,.62))}
  if(fijo(k*11)>.62){const u=mix(a,b,.3+.4*fijo(k)),v=y+h*.52,o=(r,q)=>[...Array(9)].map((_,i)=>[u+r*Math.cos(i*.7),v+q*Math.sin(i*.7),z]);cara(o(h*.24,h*.14),tinte(f,.70),0);cara(o(h*.11,h*.07),tinte(f,.45),0)}
  for(const u of [a+.05,b-.05])cara([[u-.011,y+h*.5,z],[u+.011,y+h*.5,z],[u+.011,y+h*.5+.022,z],[u-.011,y+h*.5+.022,z]],'#2a1a20',0)})}}}
// suelo de tablas que se alejan (a lo largo de z) o cruzadas (a lo largo de x)
function suelo(x0,x1,z0,z1,an,col,sem,cruz){const A=cruz?z0:x0,B=cruz?z1:x1;for(let u=A,i=0;u<B-.01;u+=an,i++){const v=Math.min(u+an,B),f=tinte(col,.87+.20*fijo(sem+i*3)),q=(a,b)=>cruz?[[x0,0,a],[x1,0,a],[x1,0,b],[x0,0,b]]:[[a,0,z0],[b,0,z0],[b,0,z1],[a,0,z1]];cara(q(u,v),f,.007);plano(()=>{cara(q(u,u+an*.13),SOM,0);cara(q(v-an*.08,v),LUZ,0);
 for(let k=0;k<4;k++){const w=u+an*(.25+.6*fijo(sem+i*5+k)),s=cruz?mix(x0,x1,fijo(i*7+k*3)):mix(z0,z1,fijo(i*7+k*3));linea(cruz?[[s,.003,w],[s+1.3,.003,w+.01]]:[[w,.003,s],[w+.01,.003,s+.7]],.006,tinte(f,.62))}})}}
const sombra=(x0,x1,y0,y1,z,a=.45)=>plano(()=>cara([[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z]],`rgba(20,8,30,${a})`,0));
// charco de luz: calido en el centro y oscuro lejos. q = punto del mundo donde cae la luz
function charco(q,r,cal,osc){const p=pr(q);if(p[2]<.2)return;const R=r*K.f/p[2],g=c.createRadialGradient(p[0],p[1],R*.05,p[0],p[1],R);g.addColorStop(0,cal);g.addColorStop(.42,cal.replace(/[\d.]+\)$/,'0)'));g.addColorStop(.43,osc.replace(/[\d.]+\)$/,'0)'));g.addColorStop(1,osc);plano(()=>{c.fillStyle=g;c.fillRect(-W,-H,3*W,3*H)})}
const tarro=(x,y,z,r,h,col)=>{solido([[...anillo([x,0,z],r,y),...anillo([x,0,z],r*1.08,y+h*.6),...anillo([x,0,z],r*.7,y+h)]],col,.010);plano(()=>cara([[x-r*.62,y+h*.2,z+r],[x-r*.38,y+h*.2,z+r],[x-r*.38,y+h*.7,z+r],[x-r*.62,y+h*.7,z+r]],'rgba(255,240,205,.45)',0))};
function cuartoR(){const Z=-2.4,w='#a8713f';
 cara([[-3,0,Z],[-3,0,3],[-3,5,3],[-3,5,Z]],'#6d4630',.02);cara([[3,0,Z],[3,0,3],[3,5,3],[3,5,Z]],'#6d4630',.02);
 suelo(-3,3,Z,3,.32,C.madera2,40);tablas(-3,3,0,5,Z,.3,w,11);
 // postes y zocalo que sobresalen, con su sombra a la izquierda (la vela esta a la derecha)
 for(const x of [-1.62,2.05]){sombra(x-.20,x,0,5,Z+.01,.5);caja(x,x+.17,0,5,Z,Z+.13,w,'#7a4c2c','#8f5c36',.02)}
 caja(-3,3,0,.17,Z,Z+.07,'#8f5c36','#7a4c2c','#7a4c2c',.014);
 // ventana con marco grueso, luna fria y alfeizar
 sombra(.76,1.86,1.18,2.30,Z+.012,.5);cara([[.95,1.35,Z+.02],[1.75,1.35,Z+.02],[1.75,2.25,Z+.02],[.95,2.25,Z+.02]],'#16305a',.02);
 plano(()=>{cara([[1.02,1.35,Z+.021],[1.20,1.35,Z+.021],[1.62,2.25,Z+.021],[1.44,2.25,Z+.021]],'rgba(150,196,230,.30)',0)});
 for(const [a,b,d,e] of [[.86,.96,1.28,2.34],[1.74,1.84,1.28,2.34],[.86,1.84,2.24,2.36],[1.32,1.38,1.35,2.25],[.95,1.75,1.77,1.83]])caja(a,b,d,e,Z+.02,Z+.09,'#c08a52','#7a4c2c','#a06a3c',.012);
 caja(.80,1.90,1.22,1.32,Z,Z+.2,'#c08a52','#7a4c2c','#8f5c36',.014);
 // repisa con tarros
 sombra(-1.36,-.50,1.70,1.92,Z+.012,.5);caja(-1.3,-.46,1.92,1.98,Z,Z+.24,'#c08a52','#7a4c2c','#8f5c36',.014);
 for(const [x,r,h,k] of [[-1.16,.075,.24,'#8a4a3a'],[-.95,.06,.17,'#c9b48a'],[-.76,.085,.29,'#4f6b62'],[-.56,.055,.15,'#b98a3a']]){sombra(x-r*2.2,x+r*.2,1.98,1.98+h*.92,Z+.013,.4);tarro(x,1.98,Z+.12,r,h,k)}
 // sarten colgada
 {const x=.62,y=2.42,o=(r,dx=0,dy=0)=>[...Array(20)].map((_,i)=>[x+dx+r*Math.cos(i*.3142),y+dy+r*Math.sin(i*.3142),Z+.05]);plano(()=>cara(o(.17,-.07,-.05),'rgba(20,8,30,.45)',0));cara([[x-.02,y+.14,Z+.05],[x+.02,y+.14,Z+.05],[x+.025,y+.46,Z+.05],[x-.025,y+.46,Z+.05]],'#3a3440',.010);cara(o(.17),'#3a3440',.012);cara(o(.125),'#524a58',.005)}
 charco([.25,1.45,Z],3.4,'rgba(255,176,84,.34)','rgba(14,6,34,.80)')}
function muelleR(){suelo(-16,16,-10,4,.55,'#b98a5a',70,true);
 for(let i=0;i<3;i++){const x=-13+i*8.4,T=4.2+.8*(i%2),Z=-9.97,col=i%2?'#b9805a':'#c99a62';
  caja(x,x+7.2,0,T,-15,-10,C.lad2,C.madera2,col,.05);tablas(x,x+7.2,0,T,Z,.38,col,100+i*40,3.4);
  // esquinas, puerta y ventanas con marco
  for(const u of [x,x+6.95])caja(u,u+.25,0,T,Z,Z+.10,col,tinte(col,.6),tinte(col,1.12),.03);
  sombra(x+2.1,x+4.6,0,2.98,Z+.01,.4);cara([[x+2.4,0,Z+.02],[x+4.8,0,Z+.02],[x+4.8,2.8,Z+.02],[x+2.4,2.8,Z+.02]],C.madera2,.03);for(let k=1;k<5;k++)linea([[x+2.4+k*.48,0,Z+.03],[x+2.4+k*.48,2.8,Z+.03]],.02);
  for(const y of [.6,2.1])caja(x+2.4,x+4.8,y,y+.2,Z+.02,Z+.08,C.madera3,C.madera2,C.madera,.02);
  for(const [a,b,d,e] of [[2.2,2.42,0,2.98],[4.78,5.0,0,2.98],[2.2,5.0,2.8,3.02]])caja(x+a,x+b,d,e,Z+.02,Z+.14,tinte(col,1.2),tinte(col,.6),tinte(col,1.15),.025);
  for(const k of [.7,5.6]){sombra(x+k-.25,x+k+.8,1.35,2.75,Z+.01,.42);cara([[x+k,1.6,Z+.02],[x+k+.9,1.6,Z+.02],[x+k+.9,2.8,Z+.02],[x+k,2.8,Z+.02]],'#1c2036',.02);plano(()=>cara([[x+k+.1,1.6,Z+.03],[x+k+.32,1.6,Z+.03],[x+k+.75,2.8,Z+.03],[x+k+.53,2.8,Z+.03]],'rgba(190,225,230,.35)',0));
   for(const [a,b,d,e] of [[-.1,.04,1.5,2.9],[.86,1.0,1.5,2.9],[-.1,1.0,2.76,2.92],[-.18,1.08,1.44,1.6],[.42,.49,1.6,2.8],[0,.9,2.16,2.23]])caja(x+k+a,x+k+b,d,e,Z+.02,Z+.12,tinte(col,1.2),tinte(col,.6),tinte(col,1.15),.02)}
  // techo a dos aguas: cara de frente con tablas y tejas en el borde; su sombra cae en la pared
  const t0=[x-.3,T,-9.7],t1=[x+7.5,T,-9.7],t2=[x+3.6,T+2,-9.7];
  solido([[[x-.3,T,-15],[x+7.5,T,-15],t0,t1,[x+3.6,T+2,-15],t2]],C.lad2,.05);
  for(let j=0;j<6;j++){const a=j/6,b=(j+1)/6,L=u=>mix(x-.3,x+3.6,u),R=u=>mix(x+7.5,x+3.6,u),ya=T+2*a,yb=T+2*b;cara([[L(a),ya,-9.69],[R(a),ya,-9.69],[R(b),yb,-9.69],[L(b),yb,-9.69]],tinte(C.lad2,.86+.26*fijo(i*9+j)),.008);plano(()=>cara([[L(a),ya,-9.68],[R(a),ya,-9.68],[R(a+.03),ya+.07,-9.68],[L(a+.03),ya+.07,-9.68]],SOM,0));
   for(let u=L(a)+.25*(j%2)+.3;u<R(a)-.3;u+=.55)if(u>L(b)&&u<R(b))linea([[u,ya,-9.68],[u,yb,-9.68]],.014,tinte(C.lad2,.55))}
  sombra(x,x+7.2,T-.62,T,Z+.03,.45)}
 // sombra de las casas sobre las tablas del muelle, al pie de la pared
 plano(()=>cara([[-16,.004,-9.95],[16,.004,-9.95],[16,.004,-8.6],[-16,.004,-8.6]],'rgba(20,8,30,.38)',0));
 // barriles y norays
 for(const [x,z] of [[-3.6,-8.6],[-2.75,-8.9],[3.75,-8.7]]){plano(()=>cara(anillo([x-.3,0,z],.62,.005),'rgba(20,8,30,.45)',0));solido([[...anillo([x,0,z],.36,0),...anillo([x,0,z],.45,.55),...anillo([x,0,z],.36,1.1)]],'#8f5c36',.03);for(const y of [.22,.82])solido([[...anillo([x,0,z],.42,y),...anillo([x,0,z],.42,y+.09)]],'#4a4652',.012)}}
mesa=function(y,z0=-.45,z1=.5,x=1.15){const n=5,F=z1+.004;
 for(let i=0;i<n;i++){const a=mix(z0,z1,i/n),b=mix(z0,z1,(i+1)/n),f=tinte(C.madera3,.90+.16*fijo(i*3+60)),h=b-a;cara([[-x,y,a],[x,y,a],[x,y,b],[-x,y,b]],f,.006);plano(()=>{cara([[-x,y,a],[x,y,a],[x,y,a+h*.10],[-x,y,a+h*.10]],LUZ,0);for(let k=0;k<7;k++){const u=mix(-x,x,fijo(i*13+k)),v=a+h*(.25+.6*fijo(i*5+k*3));linea([[u,y+.001,v],[u+.16,y+.001,v+h*.05],[u+.34,y+.001,v]],.003,tinte(f,.66))}})}
 for(let i=0;i<8;i++){const a=mix(-x,x,i/8),b=mix(-x,x,(i+1)/8),f=tinte(C.madera2,.86+.24*fijo(i*3+80));cara([[a,0,z1],[b,0,z1],[b,y,z1],[a,y,z1]],f,.007);plano(()=>{cara([[a,0,F],[a+.03,0,F],[a+.03,y,F],[a,y,F]],SOM,0);for(let k=0;k<3;k++){const u=mix(a+.05,b-.03,fijo(i*7+k)),v=y*(.15+.5*fijo(i+k*5));linea([[u,v,F],[u+.008,v+.12,F],[u,v+.26,F]],.003,tinte(f,.62))}})}
 sombra(-x,x,y-.19,y-.09,z1+.006,.5);cara([[-x,y-.09,z1+.01],[x,y-.09,z1+.01],[x,y,z1+.01],[-x,y,z1+.01]],C.madera,.012);plano(()=>cara([[-x,y-.018,z1+.012],[x,y-.018,z1+.012],[x,y,z1+.012],[-x,y,z1+.012]],'rgba(255,224,170,.40)',0))};
// el fondo no tiembla: con tantas lineas, redibujarlas 10 veces por segundo distrae de las caras
const quieto=f=>{const s=S;S=0;f();S=s};LUGARES.cuarto=[()=>quieto(cuartoR),LUGARES.cuarto[1]];LUGARES.muelle=[t=>{mar(t*.3);quieto(muelleR)},LUGARES.muelle[1]];
{const m=mesa;mesa=(...a)=>quieto(()=>m(...a))}
}
