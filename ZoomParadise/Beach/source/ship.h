// Local coordinates follow the deck even on the curved parts of the ship.
static V shipPoint(int k, int x, int h, int z) {
    return add(place(k, x, h), mul(z, path[k].s), 0, mul(z, path[k].c));
}
static void canvas(int k, int x, int y, int w, int h, int z, int color) {
    quad(color, shipPoint(k,x,y,z), shipPoint(k,x+w,y,z),
         shipPoint(k,x+w,y+h,z), shipPoint(k,x,y+h,z));
}
static void mast(int k) {
    int w = width(k)*M;
    for (int s=-1; s<=1; s+=2) {
        box(place(k,s*(w+15),0),45,1870,45,C(13,6,2));
        for (int i=0;i<3;i++)
            box(place(k,s*(w+15),460+i*550),56,43,56,SUN);
        quad(C(8,4,2),place(k-9,s*w,40), place(k-9,s*w,68),
             place(k,s*w,1730),place(k,s*w,1702));
    }
    canvas(k,-w-90,1650,2*w+180,66,0,C(15,8,2));
    for (int j=-3;j<3;j++) {
        int x=j*240, y=620+abs(j*2+1)*28;
        canvas(k,x,y,240,1650-y,30, j==-3 || j==2 ? C(26,2,4) : C(3,3,7));
        canvas(k,x,y,240,30,36,SUN);
    }
    // Skull, eye sockets, teeth and crossed bones on the black mainsail.
    for (int s=-1;s<=1;s+=2) {
        quad(WHITE,shipPoint(k,-360,921+s*112,48),shipPoint(k,-360,972+s*112,48),
             shipPoint(k,360,972-s*112,48),shipPoint(k,360,921-s*112,48));
        for (int q=-1;q<=1;q+=2)
            canvas(k,s*368-44,905+q*112,88,84,54,WHITE);
    }
    canvas(k,-225,1180,450,295,54,WHITE);
    canvas(k,-159,1475,318,64,54,WHITE);
    for (int s=-1;s<=1;s+=2) canvas(k,s*111-61,1230,122,120,64,NAVY);
    for (int j=-1;j<=1;j++) canvas(k,j*93-36,1090,72,98,57,WHITE);
}
static void battery(int i) {
    int k=cannonPos[i], s=i%2?1:-1, w=width(k)*M;
    V base=place(k,s*(w+65),0);
    box(base,148,91,135,C(16,6,1));
    int hot = i==gun && gunPhase;
    // Six-sided barrel with brass rings and a dark bore.
    for(int j=0;j<6;j++){
        int y=mul(96,cosLerp(j*5461)), z=mul(96,sinLerp(j*5461));
        int a=mul(96,cosLerp((j+1)*5461)), b=mul(96,sinLerp((j+1)*5461));
        V l=shipPoint(k,s*(w-130),170+y,z), r=shipPoint(k,s*(w-130),170+a,b);
        quad(j==0 || j==5 ? C(11,12,16) : NAVY,l,r,
             shipPoint(k,s*(w+223),170+a,b),shipPoint(k,s*(w+223),170+y,z));
        V u=shipPoint(k,s*(w-135),170+y*2/3,z*2/3);
        V v=shipPoint(k,s*(w-135),170+a*2/3,b*2/3);
        quad(hot?RED:SUN,l,r,v,u);
        V p=place(k,s*(w-136),170);
        quad(hot?SUN:C(1,1,2),u,v,p,p);
    }
    if (!hot) return;
    int color = clockTick & 4 ? RED : SUN;
    for (int side=-1;side<=1;side+=2)
        field(k-2,k+2,aimX+side*147-13,aimX+side*147+13,12,color);
    for (int j=-2;j<=1;j+=3)
        field(k+j,k+j+1,aimX-147,aimX+147,10,color);
    if(gunPhase>=2){
        int age=gunPhase-2;
        if(age<9) jewel(place(k,muzzleX(),170),140-age*9,155-age*8,115,SUN);
        V p=place(k,shotX,112+age*(SHOT_TICKS-age)/4);
        oval(p,84,84,84,C(4,4,8));
        jewel(add(p,-18,46,46),28,21,24,WHITE);
        for(int j=1;j<=3;j++)
            jewel(place(k,shotX+s*j*56,126),34-j*5,34-j*5,38,j==1?RED:SUN);
    }
}
static void shipScene(int lo,int m) {
    // Tile the sea in world coordinates, below both the deck and the helix.
    glEnd();
    glBindTexture(0,tile[3]);
    glBegin(GL_QUADS);
    int y = -80-origin.y;
    int u = (origin.x + clockTick) & 1023, v = origin.z & 1023;
    glColor(C(4,23,29));
    for (int x=-16384;x<16384;x+=8192)
        for (int z=-16384;z<16384;z+=8192) {
            glTexCoord2t16(u,v); pt((V){x,y,z});
            glTexCoord2t16(u+8192,v); pt((V){x+8192,y,z});
            glTexCoord2t16(u+8192,v+8192); pt((V){x+8192,y,z+8192});
            glTexCoord2t16(u,v+8192); pt((V){x,y,z+8192});
        }
    glEnd();
    glBindTexture(0,0);
    glBegin(GL_QUADS);
    for(int k=lo;k<m+112;k+=4){
        int w=width(k)*M,b=endWidth(k+4);
        for(int s=-1;s<=1;s+=2){
            V a=place(k,s*w,0),d=deckEnd(k+4,s*b,0);
            if(deck(k)){
                quad(C(12,5,2),add(a,0,-80,0),add(d,0,-80,0),add(d,0,107,0),add(a,0,107,0));
                quad(k%8?SUN:RED,add(a,0,107,0),add(d,0,107,0),add(d,0,136,0),add(a,0,136,0));
                if(!(k%8)) box(a,27,178,27,C(20,10,3));
            } else {
                quad(k%8?TEAL:WHITE,a,d,place(k+4,s*(b+54),0),place(k,s*(w+54),0));
            }
        }
        if(k%48==4 && !(k>=HELIX-20 && k<PIER_END))
            island(k,(k%96==4?1:-1)*(w+2300),850,730);
    }
    const int sails[]={22,84,194,274,414,502,575,660,745,829,913,1044,
                       2372,2440,2540,2660,2750,2840,2980,3070,3160};
    for(int i=0;i<NUM(sails);i++)
        if(sails[i]>=m-4 && sails[i]<m+115) mast(sails[i]);
    if(m>HELIX-110 && m<PIER_END){
        V p=place(HELIX,-4320,0);
        box(p,446,4750,446,C(14,6,2));
        for(int j=0;j<6;j++) box(add(p,0,400+j*750,0),482,82,482,SUN);
        box(add(p,0,3340,0),910,250,910,C(18,9,3));
        panel(RED,add(p,832,4010,480),790,505);
    }
    for(int i=0;i<NUM(cannonPos);i++)
        if(cannonPos[i]>=m-4 && cannonPos[i]<m+86) battery(i);
}
