#include <nds.h>
#include <stdio.h>
#include "../../Pinguini/pinguini.h"

int main(void) {
    videoSetMode(MODE_0_3D);
    lcdMainOnTop();
    vramSetBankA(VRAM_A_TEXTURE);
    vramSetBankE(VRAM_E_TEX_PALETTE);
    consoleDemoInit();
    glInit();
    glEnable(GL_TEXTURE_2D | GL_ANTIALIAS);
    glClearColor(23,28,31,31);
    glClearPolyID(63);
    glClearDepth(0x7fff);
    glViewport(0,0,255,191);
    glMatrixMode(GL_TEXTURE);
    glLoadIdentity();
    const int tex=pinguiniLoad();
    if (!tex) {
        printf("Texture allocation failed");
        while(1) swiWaitForVBlank();
    }
    printf("\x1b[2;3HZOOM PARADISE / PINGUINI");
    printf("\x1b[5;4H300 TRI          500 TRI");
    printf("\x1b[10;3HA      Run / stop\n   B      Pair / 300 / 500\n   R      Front / rear\n   L      Turntable\n   D-pad  Rotate / tilt");
    int angle=0,tilt=600,run=0,mode=0,spin=0,ticks=0;
    while(1) {
        static int prev;
        int held=(~REG_KEYINPUT) & 1023;
        int down=held & ~prev;
        prev=held;
        if(down&KEY_A) run^=1;
        if(down&KEY_B) {
            mode=(mode+1)%3;
            printf("\x1b[5;4H%s", mode==0?"300 TRI          500 TRI":mode==1?"        300 TRI         ":"        500 TRI         ");
        }
        if(down&KEY_R) {angle=angle==0?16384:0;spin=0;}
        if(down&KEY_L) spin^=1;
        angle=(angle+spin*128+((held&KEY_RIGHT)?256:0)-((held&KEY_LEFT)?256:0))&32767;
        if((held&KEY_UP)&&tilt<6000)tilt+=128;
        if((held&KEY_DOWN)&&tilt>-6000)tilt-=128;
        if(down || !ticks) printf("\x1b[18;3H%s   %s   ",mode==0?"300 + 500":mode==1?"300      ":"500      ",run?"RUN ":"IDLE");
        glMatrixMode(GL_PROJECTION);
        glLoadIdentity();
        if(mode) glOrtho(-1.5,1.5,-1.125,1.125,0.1,10);
        else glOrtho(-2,2,-1.5,1.5,0.1,10);
        glMatrixMode(GL_MODELVIEW);
        glPolyFmt(POLY_ALPHA(31)|POLY_CULL_BACK);
        for(int i=0;i<(mode?1:2);i++){
            glLoadIdentity();
            glTranslatef32(mode?0:(i?4096:-4096),0,-16384);
            glRotateXi(tilt);
            glRotateYi(angle);
            glTranslatef32(0,-3727,0);
            pinguiniDraw(tex,mode?mode==2:i,run?ticks/2:-1);
        }
        glFlush(0);
        swiWaitForVBlank();
        ticks=(ticks+1)%24;
    }
}
