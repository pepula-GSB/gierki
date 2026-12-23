const fs=require('fs');const {chromium}=require('/opt/npm-tools/node_modules/playwright');const W_=1280,H_=720,FPS=30;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:W_,height:H_}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(!m.text().includes('GL'))console.log(m.text())});
const T='/home/claude/t/node_modules/';fs.writeFileSync('fb.html',`<body style="margin:0"><script src="${T}three/build/three.min.js"></script><script src="${T}three/examples/js/loaders/GLTFLoader.js"></script><script src="${T}cannon/build/cannon.min.js"></script><script src="scena.js"></script><script src="ragdoll.js"></script><script src="rezyser_bas.js"></script>`);
await p.goto('file:///home/claude/film/fb.html');await p.waitForFunction('window.ok',null,{timeout:180000});
const od=+(process.argv[2]||0),N=+(process.argv[3]||660),krok=+(process.argv[4]||1);fs.mkdirSync(process.argv[5]||'kl2',{recursive:true});
for(let k=0;k<N;k++){const t=k/FPS;const d=await p.evaluate(([t,dt,zap])=>{const r=klatka(t,dt,zap);return zap?r:null},[t,1/FPS,k>=od&&(k-od)%krok==0]);if(d)fs.writeFileSync((process.argv[5]||'kl2')+'/'+String(k).padStart(4,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}
await b.close()})()
