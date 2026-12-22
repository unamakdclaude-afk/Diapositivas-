import * as THREE from 'three';
const W=1920,H=1080;
// ---------- azar con semilla ----------
let sd=7; const R=()=>{sd=(sd*16807)%2147483647;return (sd-1)/2147483646}; const rr=(a,b)=>a+(b-a)*R();
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), sm=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)}, mix=(a,b,t)=>a+(b-a)*t;
const C=h=>new THREE.Color(h);
const ren=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
ren.setSize(W,H,false);ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;ren.toneMapping=THREE.NoToneMapping;
const sc=new THREE.Scene(), cam=new THREE.PerspectiveCamera(32,W/H,1,1200);
// ---------- cielo en degradado ----------
const sky=new THREE.Mesh(new THREE.SphereGeometry(700,32,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:C('#fff')},b:{value:C('#fff')}},
 vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'uniform vec3 a;uniform vec3 b;varying vec3 p;void main(){float h=clamp(p.y/330.+.42,0.,1.);gl_FragColor=vec4(mix(b,a,smoothstep(.15,.95,h)),1.);\n#include <colorspace_fragment>\n}'}));sc.add(sky);
const sun=new THREE.Mesh(new THREE.SphereGeometry(13,32,20),new THREE.MeshBasicMaterial({color:'#F6EEDC'}));sc.add(sun);
// ---------- terreno ----------
const LX=112,LZ=80;
const wob=(a,b)=>Math.sin(a*.09+b*.05)*2.2+Math.sin(a*.21-b*.13)*1.1;
const costa=z=>-66+3*Math.sin(z*.05)+1.2*Math.sin(z*.17);
function alt(x,z){ // altura del terreno; agua en y=0
  const c=costa(z);
  let h=5.2+wob(x,z)*.35;
  const ex=(x-2)/50, ez=(z-0)/(43+3*Math.sin(x*.08)); const d=Math.sqrt(ex*ex+ez*ez);      // laguna
  h=Math.min(h, mix(-2.4,5.2,cl((d-.9)/.34)) );
  const rio=Math.abs(z-6-6*Math.sin(x*.05)); if(x>30) h=Math.min(h, mix(-1.6,5.2,cl((rio-11)/9)));   // río bajo el puente
  // barra de arena entre laguna y mar
  const b=(x-c); if(x<-36){ const cresta=2.6-0.030*Math.pow(b-11,2); h=Math.min(h, Math.max(cresta,-3)); if(Math.abs(z)>42) h=Math.max(h,mix(-3,3.2,cl(b/14))); }
  const boca=Math.abs(z+34-(x+50)*.25); if(x<-34&&x>-80) h=Math.min(h, mix(-1.2,6,cl((boca-3.5)/6)));                 // boca del río
  if(b<0) h=Math.min(h,-.5+b*.10);
  return h; }
const BP={x:20,z:3,a:9.5,b:31}, BM={x:-19,z:4,a:8,b:29};
const banco=(B,x,z)=>{const k=1+.14*Math.sin(z*.3+B.x)+.08*Math.sin(z*.71);const d=Math.pow((x-B.x)/(B.a*k),2)+Math.pow((z-B.z)/B.b,2);return d<1.6?1.25*(1-d):-9};
const suelo=(x,z)=>Math.max(alt(x,z),banco(BP,x,z),banco(BM,x,z));
{ const nx=300,nz=214,g=new THREE.PlaneGeometry(LX*2,LZ*2,nx,nz);g.rotateX(-Math.PI/2);const p=g.attributes.position,col=[];
  const arena=C('#CDBFA6'),grava=C('#A79F90'),tierra=C('#C9C0AC'),hum=C('#8F8672'),verde=C('#8A9B77'),k=new THREE.Color();
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),h=suelo(x,z);p.setY(i,h+(h>0?(R()-.5)*.22:0));
    const enB=banco(BP,x,z)>-.4||banco(BM,x,z)>-.4;
    if(enB) k.copy(grava).lerp(hum,R()*.35); else if(x<-36) k.copy(arena).lerp(hum,cl(.6-h*.4)*.8+R()*.08);
    else { k.copy(tierra).lerp(verde,cl((3.6-h)/3)*.75+R()*.1); if(h<.2)k.lerp(hum,.7);} col.push(k.r,k.g,k.b);}
  g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
  const g2=g.toNonIndexed();g2.computeVertexNormals();const m=new THREE.Mesh(g2,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1,flatShading:true}));m.receiveShadow=true;m.castShadow=true;sc.add(m);
  // costado de la maqueta
  const s=[];const pts=[];const N=160;for(let i=0;i<=N;i++)pts.push([-LX+2*LX*i/N,LZ]);for(let i=0;i<=N;i++)pts.push([LX,LZ-2*LZ*i/N]);for(let i=0;i<=N;i++)pts.push([LX-2*LX*i/N,-LZ]);for(let i=0;i<=N;i++)pts.push([-LX,-LZ+2*LZ*i/N]);
  for(let i=0;i<pts.length-1;i++){const[a,b]=pts[i],[c,d]=pts[i+1],h1=Math.max(suelo(a,b),-.02),h2=Math.max(suelo(c,d),-.02);s.push(a,-9,b,c,-9,d,c,h2,d,a,-9,b,c,h2,d,a,h1,b);}
  const gs=new THREE.BufferGeometry();gs.setAttribute('position',new THREE.Float32BufferAttribute(s,3));gs.computeVertexNormals();
  const ms=new THREE.Mesh(gs,new THREE.MeshStandardMaterial({color:'#EFEBE2',roughness:1,side:THREE.DoubleSide}));sc.add(ms);
}
const mesaM=new THREE.MeshStandardMaterial({color:'#E4E6E0',roughness:1});const mesa=new THREE.Mesh(new THREE.CircleGeometry(690,64).rotateX(-Math.PI/2),mesaM);mesa.position.y=-9.05;mesa.receiveShadow=true;sc.add(mesa);
// ---------- agua ----------
const aguaM=new THREE.MeshStandardMaterial({color:'#5E8A85',roughness:.62,metalness:0,transparent:true,opacity:.9,flatShading:true});
const agG=new THREE.PlaneGeometry(LX*2-.4,LZ*2-.4,90,64);agG.rotateX(-Math.PI/2);const agua=new THREE.Mesh(agG,aguaM);agua.receiveShadow=true;sc.add(agua);const ag0=agG.attributes.position.array.slice();
// espuma en la orilla
const espM=new THREE.MeshBasicMaterial({color:'#F4F2EC',transparent:true,opacity:.8});const esp=[];
for(let k=0;k<3;k++){const g=new THREE.PlaneGeometry(1.3-.25*k,LZ*2-2,1,120);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setX(i,p.getX(i)*(1+.6*Math.sin(p.getZ(i)*.4+k))+costa(p.getZ(i))+Math.sin(p.getZ(i)*.12+k*2)*1.2);const m=new THREE.Mesh(g,espM.clone());m.position.y=.32;m.userData.k=k;sc.add(m);esp.push(m);}
// algas
{const g=new THREE.CircleGeometry(1,6).rotateX(-Math.PI/2),n=2600,m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({roughness:1}),n),o=new THREE.Object3D();let i=0,gu=0;
 while(i<n&&gu++<60000){const x=rr(28,62),z=rr(-34,40);if(suelo(x,z)>-.7)continue;if(Math.sin(x*.16+1)+Math.sin(z*.14)+R()*1.1<.35)continue;o.position.set(x,.2+R()*.05,z);o.scale.set(rr(.25,.95),1,rr(.2,.7));o.rotation.y=rr(0,6);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,C('#8A9A5B').lerp(C('#66793F'),R()));i++;}
 m.count=i;m.receiveShadow=true;sc.add(m);}
// carrizo
{const g=new THREE.ConeGeometry(.16,3.6,4);g.translate(0,1.8,0);const n=2600,m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({roughness:1}),n),o=new THREE.Object3D();let i=0,gu=0;
 while(i<n&&gu++<90000){const x=rr(-34,108),z=rr(-62,62),h=suelo(x,z);if(h<.25||h>2.9||banco(BP,x,z)>-3||banco(BM,x,z)>-3)continue;if(Math.sin(x*.13)+Math.sin(z*.19+2)<-.4)continue;o.position.set(x,h-.2,z);o.rotation.set(rr(-.18,.18),rr(0,6),rr(-.18,.18));const e=rr(.6,1.25);o.scale.set(1,e,1);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,C('#5E6E2A').lerp(C('#8D9B66'),R()));i++;}
 m.count=i;m.castShadow=true;m.receiveShadow=true;sc.add(m);}
// piedras
{const g=new THREE.DodecahedronGeometry(.45,0),n=1500,m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({roughness:1,flatShading:true}),n),o=new THREE.Object3D();let i=0;
 while(i<n){let x,z;const q=R();if(q<.3){x=BP.x+rr(-11,11);z=BP.z+rr(-33,33);}else if(q<.6){x=BM.x+rr(-9,9);z=BM.z+rr(-31,31);}else{x=rr(-68,-40);z=rr(-78,78);}
  const h=suelo(x,z);if(h<.05||h>3.2)continue;o.position.set(x,h,z);o.scale.set(rr(.4,1.3),rr(.3,.8),rr(.4,1.3));o.rotation.y=rr(0,6);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,C('#8E877B').lerp(C('#C9C2B4'),R()));i++;}
 m.castShadow=true;m.receiveShadow=true;sc.add(m);}
// ciudad
const vent=[];{const g=new THREE.BoxGeometry(1,1,1);g.translate(0,.5,0);const cs=['#FF5BA8','#FFE14A','#5FE6D5','#F4F4F4','#C5F25A'];
 const L=[];for(let x=-30;x<108;x+=9.5){for(const z of[58,67.5,-59,-68.5]){if(Math.abs(x-74)<8)continue;if(R()<.12)continue;L.push([x+rr(-1,1),z+rr(-.8,.8)]);}}
 for(const[x,z]of L){const h=rr(4,12)*(Math.abs(z)>64?1.25:.85),m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:cs[Math.floor(R()*5)],roughness:1}));m.position.set(x,Math.max(suelo(x,z),1)-1.5,z);m.scale.set(rr(6,8),h,rr(6,8));m.castShadow=m.receiveShadow=true;sc.add(m);
  for(let k=0;k<3;k++)if(R()<.75){const w=new THREE.Mesh(new THREE.PlaneGeometry(.9,1.1),new THREE.MeshBasicMaterial({color:'#F3E9CF',transparent:true,opacity:0}));w.position.set(m.position.x+m.scale.x/2+.04,m.position.y+rr(.45,.9)*h,z+rr(-2.4,2.4));w.rotation.y=Math.PI/2;sc.add(w);vent.push(w);}}}
// puente vehicular
const postes=[],lampM=new THREE.MeshBasicMaterial({color:'#8b8f8a'}),focos=[];{const m=new THREE.MeshStandardMaterial({color:'#C9C6BC',roughness:1}),b=(x,y,z,a,h,c,mm=m)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(a,h,c),mm);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;sc.add(q);return q};
 b(74,8.2,0,10,1.3,LZ*2-.2);b(69.2,9.4,0,.4,1.2,LZ*2-.2);b(78.8,9.4,0,.4,1.2,LZ*2-.2);for(const z of[-24,-7,18,34])b(74,3,z,7,10,2.4);
 b(74,8.88,0,8.6,.1,LZ*2-.3,new THREE.MeshStandardMaterial({color:'#5C6160',roughness:1}));
 for(const z of[-52,-26,0,26,52]){postes.push(b(69.4,13,z,.28,8,.28));const f=new THREE.Mesh(new THREE.SphereGeometry(.7,12,8),lampM);f.position.set(68.4,17,z);sc.add(f);postes.push(f);const l=new THREE.PointLight('#F5E6C4',0,75,1.6);l.position.set(66,16,z);sc.add(l);focos.push(l);}}
// ---------- aves ----------
function unir(L){const P=[],N=[],K=[];for(const[g0,c]of L){const g=g0.toNonIndexed();g.computeVertexNormals();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);const k=C(c);for(let i=0;i<g.attributes.position.count;i++)K.push(k.r,k.g,k.b);}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));return g;}
const el=(rx,ry,rz,x,y,z,r=0)=>{const g=new THREE.SphereGeometry(1,10,7);g.scale(rx,ry,rz);g.rotateZ(r);g.translate(x,y,z);return g},co=(r,l,x,y,z,rz)=>{const g=new THREE.ConeGeometry(r,l,6);g.rotateZ(rz);g.translate(x,y,z);return g},pa=(h,x,z)=>{const g=new THREE.CylinderGeometry(.035,.035,h,4);g.translate(x,h/2,z);return g};
const PI=Math.PI; // las aves miran hacia +x
const GEO={
 gav:unir([[el(.72,.36,.36,0,.75,0,.1),'#F4F3EE'],[el(.66,.2,.34,-.12,.95,0,.06),'#8D9594'],[co(.16,.6,-.85,.86,0,PI/2),'#3A3E3F'],[el(.24,.23,.21,.62,1.12,0),'#F4F3EE'],[co(.07,.3,.92,1.08,0,-PI/2),'#4A4F55'],[pa(.45,.05,.1),'#4A4F55'],[pa(.45,.05,-.1),'#4A4F55']]),
 ray:unir([[el(.78,.3,.36,0,.42,0,.04),'#F4F3EE'],[el(.8,.22,.36,-.08,.58,0,.03),'#1E1E1E'],[co(.13,1.0,-1.05,.56,0,PI/2),'#1E1E1E'],[el(.25,.22,.2,.68,.68,0),'#1E1E1E'],[el(.12,.13,.17,.82,.62,0),'#F4F3EE'],[co(.07,.5,1.1,.6,0,-PI/2),'#7E4A4A']]),
 cor:unir([[el(.36,.7,.32,0,.95,0,-.25),'#23272A'],[el(.13,.4,.13,.28,1.65,0,-.2),'#23272A'],[el(.2,.14,.13,.42,2.02,0),'#23272A'],[co(.05,.34,.7,2.02,0,-PI/2),'#8D8A6E'],[co(.14,.7,-.35,.35,0,2.5),'#23272A']]),
 gar:unir([[el(.55,.28,.24,0,1.25,0,.35),'#FBFAF6'],[el(.09,.45,.09,.42,1.75,0,-.25),'#FBFAF6'],[el(.17,.11,.1,.56,2.18,0),'#FBFAF6'],[co(.045,.46,.92,2.16,0,-PI/2),'#1E1E1E'],[pa(1.05,.05,.08),'#1E1E1E'],[pa(1.05,-.05,-.08),'#1E1E1E']]),
 pel:unir([[el(1.25,.62,.6,0,.7,0,.08),'#6B645A'],[el(.18,.7,.18,.95,1.45,0,-.12),'#E9E4D6'],[el(.3,.22,.2,1.12,2.1,0),'#E9E4D6'],[co(.15,1.5,1.75,1.72,0,-PI/2-.5),'#9A8F6E']])};
const ALA=(()=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([.42,0,0,-.38,0,0,.12,.06,1.0, -.38,0,0,-.3,.04,1.0,.12,.06,1.0, .12,.06,1.0,-.3,.04,1.0,-.35,0,1.95],3));g.computeVertexNormals();return g})();
const E=1.14; // tamaño de las aves en la maqueta
const aves=[]; const ocup=[];
function sitio(B,agua,dm){for(let k=0;k<6000;k++){const a=rr(0,2*PI),q=Math.sqrt(R())*(agua?1.75:.93),x=B.x+Math.cos(a)*B.a*q,z=B.z+Math.sin(a)*B.b*q*(agua?.92:1),h=banco(B,x,z);if(agua?(h>-.12||suelo(x,z)>-.05):h<.06)continue;const d=dm*(k>4000?.8:1);if(ocup.some(o=>(o[0]-x)**2+(o[1]-z)**2<d*d))continue;ocup.push([x,z]);return[x,agua?-.28:suelo(x,z)-.05,z];}return null}
const poner=(t,n,B,agua,dm,f)=>{for(let i=0;i<n;i++){const p=sitio(B,agua,dm);if(!p){console.log('SIN SITIO',t,i);continue}aves.push(Object.assign({t,p,r:rr(-PI,PI),f:R()*9,agua},f?f(i):{}));}};
// tarde: 328 aves contadas (190 gaviotas, 110 rayadores, 20 cormoranes, 7 garzas, 1 pelícano)
poner('pel',1,BP,true,4);poner('cor',20,BP,false,1.7);poner('ray',110,BP,false,1.45,()=>({r:PI*.5+rr(-.16,.16)}));poner('gar',7,BP,true,2.2);poner('gav',95,BP,false,1.3);poner('gav',95,BP,true,1.35);
const nTarde=aves.length;
// anochecer: ~390 en el banco del puente (62 más) y ~320 en el banco del mar
const llega=()=>({t0:rr(13.6,17.6),d:rr(2.9,4.0),o:[rr(-300,-190),rr(26,62),rr(-95,60)]});
poner('gav',62,BP,true,1.25,llega);poner('gav',200,BM,false,1.2,llega);poner('gav',120,BM,true,1.2,llega);
window.CONTEO={tarde:nTarde,total:aves.length};
const inst={},alaD={},porT={};const matA=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.9});
for(const a of aves)(porT[a.t]??=[]).push(a);
for(const t in porT){const m=new THREE.InstancedMesh(GEO[t],matA,porT[t].length);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;sc.add(m);inst[t]=m;}
const vuelan=aves.filter(a=>a.t0),matL=new THREE.MeshStandardMaterial({color:'#B9BEBC',roughness:.9,side:THREE.DoubleSide});
const alas=new THREE.InstancedMesh(ALA,matL,vuelan.length*2);alas.castShadow=true;alas.frustumCulled=false;sc.add(alas);vuelan.forEach((a,i)=>a.iv=i);
const o=new THREE.Object3D(),oa=new THREE.Object3D(),M=new THREE.Matrix4(),v1=new THREE.Vector3();
const bez=(a,t)=>{const p0=a.o,p3=a.p,p1=[mix(p0[0],p3[0],.45),p0[1]*.95,mix(p0[2],p3[2],.2)],p2=[p3[0]-13,p3[1]+11,p3[2]-3];const u=1-t;return[0,1,2].map(i=>u*u*u*p0[i]+3*u*u*t*p1[i]+3*u*t*t*p2[i]+t*t*t*p3[i])};
function moverAves(t){const nn={};for(const a of aves){const k=(nn[a.t]=(nn[a.t]??-1)+1);let e=E,x=a.p[0],y=a.p[1],z=a.p[2],r=a.r,vue=0,pit=0;
  if(a.agua)y+=.05*Math.sin(t*1.7+a.f);
  if(a.t0){const q=(t-a.t0)/a.d;if(q<=0)e=0;else if(q<1){const s=q<.5?q*1.08:1-Math.pow(1-q,1.35)*1.17;const u=cl(1-Math.pow(1-q,1.45)),p=bez(a,u),p2=bez(a,Math.min(1,u+.01));[x,y,z]=p;vue=1;r=Math.atan2(-(p2[2]-z),p2[0]-x);const giro=sm(.9,1,q);r=mix(r,a.r*.25,giro);pit=cl((p2[1]-y)*.12,-.35,.2);e=E*sm(0,.05,q);}else r=a.r*.25;}
  else { r+= .10*Math.sin(t*.5+a.f); }
  o.position.set(x,y,z);o.rotation.set(0,r,pit,'YZX');o.scale.setScalar(Math.max(e,1e-4));o.updateMatrix();inst[a.t].setMatrixAt(k,o.matrix);
  if(a.t0){const ab=vue?Math.sin(t*15+a.f)*.62+.12:0,ea=vue?1:1e-4;for(const s of[1,-1]){oa.position.set(.05,.92,.16*s);oa.rotation.set(-ab*s,0,0);oa.scale.set(ea,ea,ea*s);oa.updateMatrix();M.multiplyMatrices(o.matrix,oa.matrix);alas.setMatrixAt(a.iv*2+(s>0?0:1),M);}}}
 for(const t2 in inst)inst[t2].instanceMatrix.needsUpdate=true;alas.instanceMatrix.needsUpdate=true;}
// ---------- bañistas ----------
const ban=[];{const ropa=['#4A4F55','#7E9C83','#5B4B8A','#8B8F8A','#2F5D46','#6B645A','#4A4F55','#7E9C83'];const P=[[-9,14],[-7.5,17],[-10,-9],[-8,-13],[-30,20],[-49,26],[-51,22],[-50,-4]];
 P.forEach((p,i)=>{const g=new THREE.Group(),piel=new THREE.MeshStandardMaterial({color:i%2?'#A9805F':'#8F6A4E',roughness:1}),c=new THREE.Mesh(new THREE.CapsuleGeometry(.52,1.5,4,10),new THREE.MeshStandardMaterial({color:ropa[i],roughness:1})),h=new THREE.Mesh(new THREE.SphereGeometry(.48,12,10),piel);c.position.y=2.1;h.position.y=3.75;g.add(c,h);const L=[];for(const s of[1,-1]){const l=new THREE.Mesh(new THREE.CylinderGeometry(.2,.17,1.5,7),piel);l.position.set(0,.75,.24*s);g.add(l);L.push(l);const b=new THREE.Mesh(new THREE.CylinderGeometry(.14,.12,1.5,6),piel);b.position.set(0,2.2,.66*s);b.rotation.x=-.22*s;g.add(b);}
  g.traverse(m=>{m.castShadow=true});g.userData={p,i,L};g.scale.setScalar(1.12);sc.add(g);ban.push(g);});}
function moverBan(t){for(const g of ban){const{p,i,L}=g.userData,t0=10.4+i*.22,q=cl((t-t0)/5.0);let x=p[0]+.5*Math.sin(t*.7+i*2),z=p[1]+.5*Math.cos(t*.6+i);const via=[[x,z],[-48,Math.max(z,14)+4],[-48,46],[-44,66]];let r=Math.sin(t*.4+i)*1.2;
  if(q>0){const d=[0];for(let k=1;k<4;k++)d.push(d[k-1]+Math.hypot(via[k][0]-via[k-1][0],via[k][1]-via[k-1][1]));const s=q*d[3];let k=1;while(k<3&&s>d[k])k++;const u=(s-d[k-1])/(d[k]-d[k-1]||1);x=mix(via[k-1][0],via[k][0],u);z=mix(via[k-1][1],via[k][1],u);r=Math.atan2(-(via[k][1]-via[k-1][1]),via[k][0]-via[k-1][0]);}
  const h=suelo(x,z);g.position.set(x,Math.max(h,-1.5),z);g.rotation.y=r;const an=q>0&&q<1?Math.sin(t*11+i)*.5:0;L[0].rotation.z=an;L[1].rotation.z=-an;g.scale.setScalar(1.12*(1-sm(.93,1,q))+1e-4);g.visible=q<1;}}
// ---------- luces ----------
const hemi=new THREE.HemisphereLight('#fff','#b9ae99',1);sc.add(hemi);const dl=new THREE.DirectionalLight('#fff',2);dl.castShadow=true;dl.shadow.mapSize.set(4096,4096);Object.assign(dl.shadow.camera,{left:-135,right:135,top:110,bottom:-110,near:10,far:520});dl.shadow.bias=-.0006;dl.shadow.normalBias=.25;dl.shadow.radius=4;sc.add(dl,dl.target);
const K=(a,b,q)=>C(a).lerp(C(b),q);
function luz(t){const q=sm(11,17.5,t),m=Math.sin(PI*cl((t-11)/6.5)); // 0 tarde · 1 anochecer · m = atardecer
  sky.material.uniforms.a.value=K('#19E3CB','#0B0B0D',q).lerp(C('#FFB800'),m*.35);sky.material.uniforms.b.value=K('#FFE500','#5B1480',q).lerp(C('#FF2D92'),m*.9);
  const e=mix(.62,.05,q);dl.position.set(-230*Math.cos(e),300*Math.sin(e)+6,60);dl.color=K('#FFF4E0','#E8D3C6',m).lerp(C('#A9C0C6'),q*q);dl.intensity=mix(2.7,1.15,q);
  if(q>.6){const w=sm(.6,1,q);dl.position.lerp(new THREE.Vector3(-150,190,-60),w);}
  hemi.color=K('#EDF3F2','#B4C6CA',q);hemi.groundColor=K('#C9BDA6','#4D5450',q);hemi.intensity=mix(1.5,2.05,q);
  sun.position.set(-430,mix(118,-60,sm(9.5,16.5,t)),-40);sun.material.color=K('#FBF6EA','#EBD8CB',m);
  aguaM.color=K('#3F9C94','#4C6468',q);mesaM.color=K('#FFDD00','#2A0F3D',q).lerp(C('#FF4FA3'),m*.85);
  const l=sm(15.2,17.2,t);lampM.color=K('#8b8f8a','#FFF3D6',l);for(const f of focos)f.intensity=l*260;for(const w of vent)w.material.opacity=l*.95;
  for(const f of esp){f.position.x=1.6*Math.sin(t*.9+f.userData.k*2.1)-f.userData.k*3.4;f.material.opacity=(.75-.2*f.userData.k)*mix(1,.55,q);}
  const p=agG.attributes.position;for(let i=0;i<p.count;i++){const x=ag0[i*3],z=ag0[i*3+2],mar=sm(-58,-74,x);p.setY(i,.12*Math.sin(x*.5+t*1.1)*Math.cos(z*.4+t*.8)*(.5+3.2*mar)+.35*mar*Math.sin(x*.22-t*1.3));}p.needsUpdate=true;agG.computeVertexNormals();}
// ---------- cámara (posición, mira) ----------
const CAM=[[0,[235,120,150],[-20,20,26]],[3.6,[205,98,118],[-14,16,20]],[7.2,[118,40,34],[4,0,4]],[10.6,[96,33,14],[-10,0,3]],[13.8,[112,38,8],[-24,6,0]],[18.6,[122,44,-14],[-14,2,2]],[22,[100,34,-6],[-4,0,3]],[25.4,[112,45,4],[-6,2,2]],[29.6,[196,92,60],[-6,0,0]]];
function camara(t){let i=0;while(i<CAM.length-2&&t>CAM[i+1][0])i++;const cr=(j,s,c)=>CAM[cl(j,0,CAM.length-1)][s][c],u=cl((t-CAM[i][0])/(CAM[i+1][0]-CAM[i][0])),f=(s,c)=>{const a=cr(i-1,s,c),b=cr(i,s,c),d=cr(i+1,s,c),e=cr(i+2,s,c),m1=(d-a)*.42,m2=(e-b)*.42,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*b+(u3-2*u2+u)*m1+(-2*u3+3*u2)*d+(u3-u2)*m2};
  cam.position.set(f(1,0),f(1,1),f(1,2));cam.lookAt(f(2,0),f(2,1),f(2,2));cam.updateMatrixWorld();}
// ---------- rótulos ----------
const sv=document.getElementById('sv');
const T=(html,x,y,size,peso,a,b,o={})=>{const d=document.createElement('div');d.className='t'+(o.p||o.e?' e':'')+(o.g?' g':'');d.innerHTML=html;Object.assign(d.style,{fontSize:size+'px',fontWeight:peso,left:x+'px',top:y+'px',color:o.c||(o.p||o.e?'#FFFFFF':'#0B0B0D'),textShadow:o.sh||'none'});document.body.appendChild(d);return{d,x,y,a,b,o}};
const cl1='#FFFFFF',R_=[
 T('¿Qué pasa en la laguna<br>cuando se va el sol?',100,80,104,400,.5,4.4,{g:1,c:'#FFFFFF',sh:'5px 5px 0 #0B0B0D,8px 8px 0 #0B0B0D'}),
 T('Desembocadura del río Osmore, Ilo<br>21 de diciembre de 2026',106,322,42,400,.9,4.4),
 T('<b style="font-size:58px">Tarde, 16:30 a 17:00 h</b><br>En la maqueta hay un ave por cada ave contada',70,56,38,400,5.0,10.6,{e:1}),
 T('<b>~330 aves</b><br>banco del puente',0,0,50,400,6.0,10.4,{p:[20,2,30],dx:-520,dy:150}),
 T('<b>0 aves</b><br>banco del mar,<br>con bañistas al lado',0,0,50,400,7.2,10.4,{p:[-19,1.4,1],dx:330,dy:-205}),
 T('<b style="font-size:58px">18:20 h, se pone el sol</b><br>Recreación: entre las 17:00 y las 18:30 h no contamos',70,56,38,400,11.6,17.2,{e:1}),
 T('<b style="font-size:58px">18:45 h, ~710 aves</b><br>Más del doble que en la tarde',70,56,38,400,20.8,24.6,{e:1}),
 T('<b>~320 aves</b><br>banco del mar',0,0,50,400,19.2,24.4,{p:[-19,2,-14],dx:190,dy:-270}),
 T('<b>~390 aves</b><br>banco del puente',0,0,50,400,19.9,24.4,{p:[20,2,30],dx:-420,dy:170}),
 T('La laguna también<br>es un dormidero',100,42,100,400,25.0,40,{g:1,c:'#FFE500',sh:'5px 5px 0 #FF2D92,9px 9px 0 #FF2D92'}),
 T('Falta probar si los bañistas explican el banco vacío',104,290,44,400,25.8,40,{e:1}),
 T('Maqueta sin escala. Conteos propios ±25 %. Al anochecer no se distinguían las especies: las dibujadas son ilustrativas.',70,975,34,400,25.8,40,{e:1})];
function rotulos(t){let s='';for(const r of R_){const LN=t>14?'#FFFFFF':'#1E1E1E',a=sm(r.a,r.a+.45,t)*(1-sm(r.b-.35,r.b,t));r.d.style.opacity=a;let col=r.o.c||'#1E1E1E';if(r.o.c2){const k=sm(13.2,14.6,t);col='#'+K('#1E1E1E','#FFFFFF',k).getHexString();r.d.style.color=col;}
  if(r.o.p&&a>0){v1.set(...r.o.p).project(cam);const px=(v1.x+1)*W/2,py=(1-v1.y)*H/2,x=cl(px+r.o.dx,60,W-60-r.d.offsetWidth),y=cl(py+r.o.dy,60,H-190);r.d.style.left=x+'px';r.d.style.top=y+'px';s+=`<g opacity="${a}"><path d="M${px} ${py} L${px<x?x:x+r.d.offsetWidth} ${y+r.d.offsetHeight/2}" stroke="${LN}" stroke-width="3" fill="none"/><circle cx="${px}" cy="${py}" r="7" fill="${LN}"/></g>`;}}
 sv.innerHTML=s;}
window.cuadro=t=>{luz(t);camara(t);moverBan(t);moverAves(t);rotulos(t);ren.render(sc,cam);ren.getContext().finish();return true};
await document.fonts.load('40px Shr');await document.fonts.load('40px Bar');window.listo=true;

// ---------- imagen fija: franja de protección (maqueta sin escala) ----------
window.franja=()=>{luz(5);moverAves(29);moverBan(29);document.querySelectorAll('.t').forEach(d=>d.style.opacity=0);sv.innerHTML='';
 const m=new THREE.MeshBasicMaterial({color:'#FFFFFF'}),n=76;for(let i=0;i<n;i++){const a=i/n*2*PI,x=-3+Math.cos(a)*61,z=3+Math.sin(a)*52,b=new THREE.Mesh(new THREE.BoxGeometry(2.6,.5,.8),m);b.position.set(x,Math.max(suelo(x,z),.2)+1.0,z);b.rotation.y=-Math.atan2(Math.cos(a)*40,-Math.sin(a)*45);b.castShadow=true;sc.add(b);}
 for(const p of postes)p.visible=false;cam.position.set(140,122,3);cam.lookAt(-1,0,3);cam.updateMatrixWorld();ren.render(sc,cam);ren.getContext().finish();return true};
