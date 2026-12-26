// Lo propio de Smalls. Los personajes estan en motor.js desde la version 1.
// lugares: [lo de atras, lo que rodea a los personajes]
Object.assign(LUGARES,{
 cabina:[cieloFuera,cabina],
 cabina_sin_humo:[t=>{mar(t);fuerte(-34,-12,-74,-52,8,t,0,false);solido([[...anillo([0,0,-7],.62,1.2),...anillo([0,0,-7],.55,6.5)]],'#2a2c3c',.05)},cabina],
 muelle:[t=>{mar(t*.3);muelle()},nada],
 cuarto:[cuarto,nada],
 bateria:[t=>{mar(t);bateria()},nada]});
// mundos: se ven desde lejos. u = segundos desde que empieza el plano
Object.assign(MUNDOS,{
 rumbo_al_fuerte(t,u){mar(t);fuerte(-17,24,34-u*3,56-u*3,10.5,t,0);antorcha(4.2,11.6,34.5-u*3,t,1.05);barcoFuera(t)},
 puerto(t){mar(t*.2);fuerte(-46,-20,70,100,9,t,0,false);caja(5,26,MAR,.1,-40,60,'#b98a5a',C.madera2,C.madera2,.07);for(let z=-38;z<60;z+=2.2)linea([[5,.12,z],[26,.12,z]],.04);for(let i=5;i>=0;i--){const z=-22+i*13,h=6+1.5*(i%2);caja(13,24,.1,h,z,z+9.5,C.lad2,i%2?'#c99a62':'#b9805a','#a8713f',.08);for(let k=0;k<3;k++)cara([[12.98,1.6,z+1.2+k*2.8],[12.98,1.6,z+2.6+k*2.8],[12.98,3.6,z+2.6+k*2.8],[12.98,3.6,z+1.2+k*2.8]],C.negro,.05)}for(let i=0;i<9;i++)cajon(7+2.6*fijo(i),.1,-18+i*5.5,.7);barcoFuera(t*.25)}});
