const R3=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R3.setSize(1280,720);R3.outputEncoding=THREE.sRGBEncoding;R3.shadowMap.enabled=true;R3.toneMapping=THREE.ACESFilmicToneMapping;R3.toneMappingExposure=1.05;document.body.append(R3.domElement);
const S=new THREE.Scene();S.background=new THREE.Color(0xa9c4dc);S.fog=new THREE.Fog(0xa9c4dc,60,220);S.add(new THREE.HemisphereLight(0xffffff,0x6b6250,.95));const Lg=new THREE.DirectionalLight(0xfff1dd,1.7);Lg.position.set(232,32,-150);Lg.target.position.set(214,-3,-172);S.add(Lg,Lg.target);Lg.castShadow=true;Object.assign(Lg.shadow.camera,{left:-16,right:16,top:16,bottom:-16,near:1,far:90});Lg.shadow.mapSize.set(2048,2048);Lg.shadow.bias=-.0005;
const C=new THREE.PerspectiveCamera(38,1280/720,.1,500);const L=new THREE.GLTFLoader();let P,BUT,ODL=[];const g=9.81;
const KOLEJ=['Matew','Kamyk','Bastula','Sordyl','PCK'],T0=1.6,DT=2.6,REL=.47,LOT=.55,LEZY=4.5;const W=UE(21420,-16760,0);
const ease=u=>u<0?0:u>1?1:u*u*(3-2*u);let lot=null,odlT=-9;const RAG=[];const ST={};
function kosc(n,k){let o;P[n].root.traverse(q=>{if(q.isBone){const s=q.name.replace(/_[0-9]+$/,'');if(s.endsWith(k)&&(!o||s.length<o.name.length))o=q}});return o}
function waga(n,akcje){for(const [k,a] of Object.entries(P[n].A)){const w=akcje[k]||0;if(w>0){if(!a.isRunning())a.play();a.setEffectiveWeight(w)}else a.setEffectiveWeight(0)}}
statyka(GRUNT_Y,true);scena(S).then(async pp=>{P=pp;
 const ray=new THREE.Raycaster(new THREE.Vector3(W.x,20,W.z),new THREE.Vector3(0,-1,0));let tr;S.traverse(o=>{if(o.isMesh&&o.name.includes('Teren'))tr=o});const h=ray.intersectObject(tr,true);W.y=h.length?h[0].point.y:-4.2;P.Wladys.G.position.copy(W);
 for(const n in NPC){P[n].t0=NPC[n][5];ST[n]={faza:0}}
 BUT=(await wczytaj(L,'SB4Life_Butelka.glb')).scene;BUT.traverse(o=>{if(o.isMesh)o.castShadow=true});S.add(BUT);const od=(await wczytaj(L,'SB4Life_Odlamki.glb')).scene;const ms=[];od.traverse(o=>{if(o.isMesh)ms.push(o)});
 for(let i=0;i<8;i++){const m=ms[i%ms.length].clone();m.castShadow=true;m.visible=false;S.add(m);ODL.push({m,v:new THREE.Vector3(),w:new THREE.Vector3()})}
 window.H={};for(const n of [...KOLEJ,'Wladys'])H[n]={reka:kosc(n,'RightHand'),palec:kosc(n,'RightHandMiddle1'),kciuk:kosc(n,'RightHandThumb1'),biodra:kosc(n,'Hips'),klatka:kosc(n,'Spine2')};
 window.ok=1});
function wstan(n){console.log('wstaje',n,klatkaPiersiowa(ST[n].rag).ch.y.toFixed(2));const s=ST[n],R=s.rag;const {up,ch}=klatkaPiersiowa(R);const plecy=ch.y>0;const d2=new THREE.Vector3(up.x,0,up.z).normalize();const fw=plecy?d2.clone().negate():d2;
 const hip=H[n].biodra.getWorldPosition(new THREE.Vector3());usunRagdoll(R);RAG.splice(RAG.indexOf(R),1);
 const G=P[n].G;G.rotation.y=Math.atan2(fw.x,fw.z);G.position.set(hip.x,naRampie(hip.x,hip.z)?RAMPA_Y:GRUNT_Y,hip.z);s.anim=plecy?'Wstaje_plecy':'Wstaje_brzuch';s.dl=plecy?2.6:2.8;
 waga(n,{[s.anim]:1});P[n].A[s.anim].time=0;P[n].X.update(0);G.updateMatrixWorld(true);const hh=H[n].biodra.getWorldPosition(new THREE.Vector3());G.position.x+=hip.x-hh.x;G.position.z+=hip.z-hh.z;
 const na=naRampie(hip.x,hip.z);for(let k=0;k<40;k++){const v=new THREE.Vector3(G.position.x,0,G.position.z).sub(K0);const nn=v.dot(KN);if(na&&!(naRampie(G.position.x,G.position.z)&&nn<-.35))G.position.addScaledVector(KN,-.05);else if(!na&&naRampie(G.position.x,G.position.z))G.position.addScaledVector(KN,.05);else break}
 s.faza=2;s.tw=0}
function klatka(t,dt,zap){
 KOLEJ.forEach((n,i)=>{const s=ST[n],A=P[n].A,bz=NPC[n][4];
  if(s.faza==0){waga(n,{[bz]:1});A[bz].time=P[n].t0;P[n].X.update(0)}
  else if(s.faza==1){if(t-s.th>LEZY)wstan(n)}
  if(s.faza==2){s.tw+=dt;if(s.tw<s.dl){waga(n,{[s.anim]:1});A[s.anim].time=s.tw}else{const u=ease((s.tw-s.dl)/.3);waga(n,{[s.anim]:1-u,Stoi:u});A[s.anim].time=s.dl;A.Stoi.time=s.tw}P[n].X.update(0)}});
 krokRagdolli(RAG,dt);
 let cel=KOLEJ[Math.min(4,Math.max(0,Math.floor((t-T0+1.0)/DT)))];const i=KOLEJ.indexOf(cel),ts=T0+i*DT;
 const ce=H[cel].klatka.getWorldPosition(new THREE.Vector3());const yaw=Math.atan2(ce.x-W.x,ce.z-W.z);const G=P.Wladys.G;let dy=yaw-G.rotation.y;while(dy>Math.PI)dy-=2*Math.PI;while(dy<-Math.PI)dy+=2*Math.PI;G.rotation.y+=dy*Math.min(1,dt*7);
 const tr=t-ts;const A=P.Wladys.A;
 if(tr>=0&&tr<1.0){const u=ease(tr/.12)*(1-ease((tr-.85)/.15));waga('Wladys',{Rzut:u,Stoi:1-u});A.Rzut.time=tr}else waga('Wladys',{Stoi:1});
 A.Stoi.time=t;P.Wladys.X.update(0);P.Wladys.root.updateMatrixWorld(true);
 const wR=H.Wladys;const wp=b=>b.getWorldPosition(new THREE.Vector3());
 if(tr>-0.8&&tr<REL){const r=wp(wR.reka),pa=wp(wR.palec),kc=wp(wR.kciuk);const X=pa.clone().sub(r).normalize();let k=kc.clone().sub(r).normalize();k.sub(X.clone().multiplyScalar(k.dot(X))).normalize();const Z=k.multiplyScalar(.8).sub(X).normalize();const Y=new THREE.Vector3().crossVectors(Z,X);
   BUT.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,Z,Y.negate()));BUT.position.copy(r).add(pa.sub(r).multiplyScalar(.6));BUT.visible=true;lot={p0:BUT.position.clone(),t0:ts+REL,cel,p1:ce.clone()}}
 else if(lot&&t<lot.t0+LOT){const u=t-lot.t0;const v=lot.p1.clone().sub(lot.p0).divideScalar(LOT);v.y+=.5*g*LOT;BUT.position.set(lot.p0.x+v.x*u,lot.p0.y+v.y*u-.5*g*u*u,lot.p0.z+v.z*u);BUT.rotateOnWorldAxis(new THREE.Vector3(v.z,0,-v.x).normalize(),-dt*13);BUT.visible=true;lot.v=v.clone().setY(v.y-g*u)}
 else{if(lot&&t>=lot.t0+LOT){odlT=t;const pc=BUT.position.clone();ODL.forEach(o=>{o.m.position.copy(pc).add(new THREE.Vector3(Math.random()-.5,Math.random()-.5,Math.random()-.5).multiplyScalar(.06));o.v.set(Math.random()-.5,Math.random()*.7+.3,Math.random()-.5).multiplyScalar(2.6).add(lot.v.clone().multiplyScalar(.15));o.w.set(Math.random(),Math.random(),Math.random()).multiplyScalar(14);o.m.visible=true});
   const n=lot.cel,s=ST[n];const kier=new THREE.Vector3(lot.v.x,0,lot.v.z).normalize();if(s.faza==2){s.faza=0}s.rag=zrobRagdoll(n,P[n].root,kier);RAG.push(s.rag);s.faza=1;s.th=t;lot=null}BUT.visible=false}
 ODL.forEach(o=>{if(!o.m.visible)return;if(t-odlT>5){o.m.visible=false;return}o.v.y-=g*dt;o.m.position.addScaledVector(o.v,dt);const fy=naRampie(o.m.position.x,o.m.position.z)?RAMPA_Y+.005:GRUNT_Y+.005;if(o.m.position.y<fy){o.m.position.y=fy;o.v.multiplyScalar(.3);o.v.y=Math.abs(o.v.y)*.3;o.w.multiplyScalar(.5)}o.m.rotation.x+=o.w.x*dt;o.m.rotation.y+=o.w.y*dt;o.m.rotation.z+=o.w.z*dt});
 const kA=new THREE.Vector3(208.0,-1.9,-163.6),cA=new THREE.Vector3(214.0,-3.0,-170.6),kB=new THREE.Vector3(218.6,-2.05,-170.2).add(new THREE.Vector3(-.6,0,.3).multiplyScalar(Math.max(0,t-5)/17)),cB=new THREE.Vector3(214.5,-3.05,-175.4);const u=ease((t-3.4)/1.8);
 C.position.copy(kA.clone().lerp(kB,u));C.lookAt(cA.clone().lerp(cB,u));if(!zap)return null;R3.render(S,C);return R3.domElement.toDataURL('image/jpeg',.9)}
