// wspólna scena: teren, hala z rampą, postacie. Współrzędne UE (cm): three = (X/100, Z/100, Y/100), obrót three.y = -yaw
const NPC={Kamyk:[21315.6,-17450.5,-306.5,-20.53,'Rampa',0],Bastula:[21446.7,-17499.7,-306.5,-20.53,'Rampa',14],Sordyl:[21582.5,-17550.5,-306.5,-20.53,'Rampa',24],PCK:[21663.9,-17703.8,-306.5,14.99,'Stoi',1.5],Matew:[21178.7,-17516.7,-306.5,-56.06,'Stoi',3]};
const UE=(x,y,z)=>new THREE.Vector3(x/100,z/100,y/100);
function wczytaj(L,f){return new Promise(r=>L.load(f,r))}
async function scena(S){const L=new THREE.GLTFLoader();const out={};
 for(const f of ['teren.glb','rampa.glb']){const g=await wczytaj(L,f);g.scene.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true;}});S.add(g.scene)}
 for(const n of [...Object.keys(NPC),'Wladys']){const g=await wczytaj(L,'SB4Life_'+n+'.glb');const G=new THREE.Group();G.add(g.scene);g.scene.traverse(o=>{o.frustumCulled=false;if(o.isMesh)o.castShadow=true});S.add(G);
  const X=new THREE.AnimationMixer(g.scene);const A={};for(const c of g.animations)A[c.name]=X.clipAction(c);out[n]={G,X,A,root:g.scene};
  if(NPC[n]){const p=NPC[n];G.position.copy(UE(p[0],p[1],p[2]));G.rotation.y=-p[3]*Math.PI/180}}
 return out}
