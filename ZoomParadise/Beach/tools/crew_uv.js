// Parametric facial materials in the head's cylindrical UV space. Index 0 is opaque.
const fs=require('fs');
const out=[];
for(let k=0;k<4;k++){
 const shades=['aff411 009d69 edff44 fff592 a616ea 460b8e cb81ff ff9512',
               'f36117 a62f12 ff9831 fff1cc ff1481 870351 2cefff 0095ec',
               '79381f 471c19 a85a2c ffb174 ffc800 a34800 1cf9f8 008cee',
               'f5a13e 883920 ffd479 fff0bc ff2845 92112b 23ffef 00aaff'][k].split(' ');
 const pal=[...shades,'160e24','fffdfa','1e2748','f54154','ffe385','14b7dd','6941e2','64ffed'];
 const buf=Buffer.alloc(2080);
 pal.forEach((s,i)=>{const a=parseInt(s,16);buf.writeUInt16LE(((a>>19)&31)|((a>>6)&992)|((a<<7)&31744),2048+i*2)});
 for(let y=0;y<64;y++)for(let u=0;u<64;u++){
  let x=Math.abs(u-31.5), c=0;
  if(k==0){
   if(x>9 && ((x+Math.sin(y*.19)*1.25)%9)<3)c=1;
   if(y>42+Math.min(x,18)*.49)c=3;
  }else if(k==1){
   if(y<29&&x>8&&((x+y*.22)%13)<3)c=2;
   if(y>43-Math.min(x,13)*.75&&x<17)c=3;
   if(x>18&&y>46)c=1;
  }else if(k==3){
   if(y>42-Math.min(11,x)*.45 && x<14)c=3;
   if(x>15 && y>42)c=2;
   if(x>11 && x<16 && Math.abs(y-38-x*.28)<1.6)c=4;
  }else{
   if(((x-5)/8.6)**2+((y-35)/17)**2<1||x<11&&y>38)c=3;
   if(x>13&&y>41)c=1;
  }
  let eye=((x-5.8)/4.5)**2+((y-34.7)/10.1)**2;
  let lid= k==0?35-x*1.12:k==1?29-x*.55:28-x*.35;
  if(eye<1.17&&y>lid-1)c=8;
  if(eye<.91&&y>lid+1)c=9;
  if(((x-5.65)/2.62)**2+((y-35)/7.4)**2<1&&y>lid+1)c=8;
  if(((x-5.65)/2.1)**2+((y-36)/6.5)**2<1&&y>lid+1)c=k==0?7:k==1||k==3?13:1;
  if(((x-5.65)/1.55)**2+((y-34)/4.7)**2<1&&y>lid+1)c=8;
  if(x>=4&&x<6&&y>=30&&y<=33&&y>lid+1)c=9;
  if(y>=lid-2&&y<=lid+1&&x>1&&x<11)c=8;
  if(k==0&&x<8&&y>46-x*.31&&y<54-x*x*.15)c=y>50?11:8;
  if(k==0&&x<6&&y==46)c=9;
  if(k==1&&x<4&&y>48&&y<55-x)c=y>51?11:8;
  if(k==1&&x<1.5&&y>=49&&y<=50)c=9;
  if(k==0&&x==1.5&&y==41)c=8;
  // Mirrored lenses, twin highlights and a continuous band around the back.
  let gy=15+Math.min(11,x*.52);
  if(Math.abs(y-gy)<6)c=8;
  if(Math.abs(y-gy)<4.2)c=4;
  if(Math.abs(y-gy)<1.5&&x>13)c=5;
  let r=((x-6.2)/6.8)**4+((y-16.5+x*.20)/8.2)**4;
  if(r<1.35)c=8;
  if(r<.91)c=4;
  if(r<.40)c=8;
  if(r<.21)c=y<15?6:k==0?14:7;
  if(r<.21&&((u+y*.63)%11)<2.6)c=9;
  if(x>28&&y>20&&y<32)c=(y==21||y==30||x<29)?8:4;
  if(x>29&&y>=24&&y<=27)c=9;
  let i=y*64+u;buf[i>>1]|=c<<(i%2*4);
 }
 out.push(buf);
}
fs.writeFileSync(require('path').join(__dirname,'../assets/crew_uv.bin'),Buffer.concat(out));

// Append Kango's 30 x 19 RGB555 portrait to the four original HUD icons.
const file=require('path').join(__dirname,'../assets/raceui.bin');
const icons=fs.readFileSync(file).subarray(0,4*1140);
const portrait=Buffer.alloc(1140);
const colors={'.':'071e49',k:'241530',o:'ffac42',w:'fff3c8',p:'ff8876',r:'ff193d',c:'24ebff',b:'047bc9',s:'ffffff'};
[
 'kk........kk',
 'kok......kok',
 'kopk....kpok',
 'kopok..kopok',
 '.kopokkopok.',
 '.koookkoook.',
 '..krrrrrrrrk',
 '..krkcccckrr',
 '.krkcsccbbkk',
 '.korkkkkkkrr',
 '.kooookkkkoo',
 '.koookssskko',
 '.koookssckko',
 '.korwkscbkko',
 '..kowwkkwwkk',
 '...kwwwwwkkk',
 '....kwwwwwww',
 '.....kkwwwww',
 '.......kkkkk'
].forEach((row,y)=>{
 for(let x=0;x<30;x++){
  const h=parseInt(colors[row[Math.min(x,29-x)-3]||'.'],16);
  portrait.writeUInt16LE(32768|((h>>19)&31)|((h>>6)&992)|((h<<7)&31744),2*(30*y+x));
 }
});
fs.writeFileSync(file,Buffer.concat([icons,portrait]));
