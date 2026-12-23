const fs=require('fs');const {chromium}=require('/opt/npm-tools/node_modules/playwright');const W_=1280,H_=720,FPS=30;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:W_,height:H_}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(!m.text().includes('GL'))console.log(m.text())});
const T='/home/claude/t/node_modules/three/';fs.writeFileSync('f.html',`<body style="margin:0"><script src="${T}build/three.min.js"></script><script src="${T}examples/js/loaders/GLTFLoader.js"></script><script src="scena.js"></script><script>
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(${W_},${H_});R.outputEncoding=THREE.sRGBEncoding;R.shadowMap.enabled=true;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;document.body.append(R.domElement);
const S=new THREE.Scene();S.background=new THREE.Color(0xa9c4dc);S.fog=new THREE.Fog(0xa9c4dc,60,220);S.add(new THREE.HemisphereLight(0xffffff,0x6b6250,.95));const Lg=new THREE.DirectionalLight(0xfff1dd,1.7);Lg.position.set(232,32,-150);Lg.target.position.set(214,-3,-172);S.add(Lg,Lg.target);Lg.castShadow=true;Object.assign(Lg.shadow.camera,{left:-16,right:16,top:16,bottom:-16,near:1,far:90});Lg.shadow.mapSize.set(2048,2048);Lg.shadow.bias=-.0005;
const C=new THREE.PerspectiveCamera(38,${W_/H_},.1,500);const L=new THREE.GLTFLoader();let P,BUT,ODL=[];const g=9.81;
const KOLEJ=['Matew','Kamyk','Bastula','Sordyl','PCK'],T0=1.6,DT=2.6,REL=.47,LOT=.55,UPAD=.45,LEZ=3.0;
const W=UE(21420,-16760,0);
function kosc(n,k){let o;P[n].root.traverse(q=>{if(q.isBone&&q.name.replace(/_[0-9]+$/,'').endsWith(k))o=q});return o}
const tmp=new THREE.Vector3();const wp=b=>b.getWorldPosition(new THREE.Vector3());
scena(S).then(async pp=>{P=pp;
 const ray=new THREE.Raycaster(new THREE.Vector3(W.x,20,W.z),new THREE.Vector3(0,-1,0));let tr;S.traverse(o=>{if(o.isMesh&&o.name.includes('Teren'))tr=o});const h=ray.intersectObject(tr,true);W.y=h.length?h[0].point.y:-4.2;P.Wladys.G.position.copy(W);
 for(const n in NPC){const a=P[n].A[NPC[n][4]];a.play();P[n].baza=a;P[n].t0=NPC[n][5]}
 P.Wladys.A['Stoi'].play();
 BUT=(await wczytaj(L,'SB4Life_Butelka.glb')).scene;S.add(BUT);const od=(await wczytaj(L,'SB4Life_Odlamki.glb')).scene;const ms=[];od.traverse(o=>{if(o.isMesh)ms.push(o)});
 for(let i=0;i<8;i++){const m=ms[i%ms.length].clone();m.castShadow=true;m.visible=false;S.add(m);ODL.push({m,v:new THREE.Vector3(),w:new THREE.Vector3()})}
 window.H={};for(const n of [...KOLEJ,'Wladys'])H[n]={reka:kosc(n,'RightHand'),palec:kosc(n,'RightHandMiddle1'),kciuk:kosc(n,'RightHandThumb1'),biodra:kosc(n,'Hips'),klatka:kosc(n,'Spine2')};
 window.ok=1});
const ease=u=>u<0?0:u>1?1:u*u*(3-2*u);let lot=null,odlT=-9,stan={};
function waga(n,akcje){for(const [k,a] of Object.entries(P[n].A)){const w=akcje[k]||0;if(w>0){if(!a.isRunning())a.play();a.setEffectiveWeight(w)}else{a.setEffectiveWeight(0)}}}
function klatka(t,dt){
 // postacie na rampie: siedzą/stoją, po trafieniu padają na plecy, leżą, wstają, stoją
 KOLEJ.forEach((n,i)=>{const th=T0+i*DT+REL+LOT,A=P[n].A,bz=NPC[n][4];
  if(t<th){waga(n,{[bz]:1});A[bz].time=P[n].t0+t}
  else if(t<th+UPAD+LEZ){const u=ease((t-th)/UPAD);waga(n,{[bz]:1-u*u,Wstaje_plecy:u*u});A.Wstaje_plecy.time=0;A[bz].time=P[n].t0+Math.min(t,th)}
  else if(t<th+UPAD+LEZ+2.6){waga(n,{Wstaje_plecy:1});A.Wstaje_plecy.time=t-th-UPAD-LEZ}
  else{const u=ease((t-th-UPAD-LEZ-2.6)/.3);waga(n,{Wstaje_plecy:1-u,Stoi:u});A.Wstaje_plecy.time=2.6;A.Stoi.time=t-th}
  P[n].X.update(0)});
 // Władys: obrót do celu, rzut, stoi
 let cel=KOLEJ[Math.min(4,Math.max(0,Math.floor((t-T0+1.0)/DT)))];const i=KOLEJ.indexOf(cel),ts=T0+i*DT;
 const ce=wp(H[cel].klatka);const yaw=Math.atan2(ce.x-W.x,ce.z-W.z);const G=P.Wladys.G;let dy=yaw-G.rotation.y;while(dy>Math.PI)dy-=2*Math.PI;while(dy<-Math.PI)dy+=2*Math.PI;G.rotation.y+=dy*Math.min(1,dt*7);
 const tr=t-ts;const A=P.Wladys.A;
 if(tr>=0&&tr<1.0){const u=ease(tr/.12)*(1-ease((tr-.85)/.15));waga('Wladys',{Rzut:u,Stoi:1-u});A.Rzut.time=tr}else{waga('Wladys',{Stoi:1});}
 A.Stoi.time=t;P.Wladys.X.update(0);P.Wladys.root.updateMatrixWorld(true);
 // butelka: w ręce do puszczenia, potem lot po łuku w klatkę piersiową celu
 const wR=H.Wladys;if(tr>-0.8&&tr<REL){const r=wp(wR.reka),pa=wp(wR.palec),kc=wp(wR.kciuk);const X=pa.clone().sub(r).normalize();let k=kc.clone().sub(r).normalize();k.sub(X.clone().multiplyScalar(k.dot(X))).normalize();const Z=k.multiplyScalar(.8).sub(X).normalize();const Y=new THREE.Vector3().crossVectors(Z,X);
   const M=new THREE.Matrix4().makeBasis(X,Z,Y.negate());BUT.quaternion.setFromRotationMatrix(M);BUT.position.copy(r).add(pa.sub(r).multiplyScalar(.6));BUT.visible=true;lot={p0:BUT.position.clone(),t0:ts+REL,cel}}
 else if(lot&&t<lot.t0+LOT){const u=t-lot.t0;const p1=wp(H[lot.cel].klatka);const v=p1.clone().sub(lot.p0).divideScalar(LOT);v.y+=.5*g*LOT;BUT.position.set(lot.p0.x+v.x*u,lot.p0.y+v.y*u-.5*g*u*u,lot.p0.z+v.z*u);BUT.rotateOnWorldAxis(new THREE.Vector3(v.z,0,-v.x).normalize(),-dt*13);BUT.visible=true;lot.v=v.clone().setY(v.y-g*u)}
 else{if(lot&&t>=lot.t0+LOT){odlT=t;const pc=BUT.position.clone();ODL.forEach(o=>{o.m.position.copy(pc).add(new THREE.Vector3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(.06));o.v.set(Math.random()-.5,Math.random()*.7+.3,Math.random()-.5).multiplyScalar(2.6).add(lot.v.clone().multiplyScalar(.15));o.w.set(Math.random(),Math.random(),Math.random()).multiplyScalar(14);o.m.visible=true});lot=null}BUT.visible=false}
 // odłamki: proste spadanie na wierzch rampy
 ODL.forEach(o=>{if(!o.m.visible)return;if(t-odlT>5){o.m.visible=false;return}o.v.y-=g*dt;o.m.position.addScaledVector(o.v,dt);if(o.m.position.y<-3.06){o.m.position.y=-3.06;o.v.multiplyScalar(.3);o.v.y=Math.abs(o.v.y)*.3;o.w.multiplyScalar(.5)}o.m.rotation.x+=o.w.x*dt;o.m.rotation.y+=o.w.y*dt;o.m.rotation.z+=o.w.z*dt});
 // kamera: zza pleców Władysa, potem podjazd z boku pod rampę
 const kA=new THREE.Vector3(208.0,-1.9,-163.6).add(new THREE.Vector3(.5,-.1,-.6).multiplyScalar(t/14)),cA=new THREE.Vector3(214.0,-3.0,-170.6);const kB=new THREE.Vector3(219.6,-1.1,-169.6),cB=new THREE.Vector3(214.7,-2.7,-175.4);const u=ease((t-13.6)/3.4);
 C.position.copy(kA.clone().lerp(kB,u));C.lookAt(cA.clone().lerp(cB,u));R.render(S,C);return R.domElement.toDataURL('image/jpeg',.9)}
</script>`);
await p.goto('file:///home/claude/film/f.html');await p.waitForFunction('window.ok',null,{timeout:180000});
const od=+(process.argv[2]||0),N=+(process.argv[3]||660),krok=+(process.argv[4]||1);fs.mkdirSync('kl',{recursive:true});
let tp=-1/FPS;for(let k=0;k<od;k++){}  // klatki liczone od zera, żeby stan (obrót, odłamki) był ciągły
for(let k=0;k<N;k++){const t=k/FPS;const d=await p.evaluate(([t,dt,zap])=>{const r=klatka(t,dt);return zap?r:null},[t,1/FPS,k>=od&&(k-od)%krok==0]);if(d)fs.writeFileSync('kl/'+String(k).padStart(4,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}
await b.close()})()
