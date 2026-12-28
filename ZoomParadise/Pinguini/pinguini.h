#pragma once
#include <nds.h>
#include "ping_data.h"
#include "ping_light.h"

// Call once after configuring texture and palette VRAM.
static inline int pinguiniLoad(void) {
    int id = 0;
    glGenTextures(1, &id);
    if (!id) return 0;
    glBindTexture(0, id);
    if (!glTexImage2D(0, 0, GL_RGB16, TEXTURE_SIZE_256, TEXTURE_SIZE_256,
                      0, 0, pingTex)) {
        glDeleteTextures(1, &id);
        return 0;
    }
    glColorTableEXT(0, 0, 16, 0, 0, pingPal);
    return id;
}

// Caller sets modelview, polygon flags (opaque, unlit) and enables textures.
// Frame is a 30 Hz counter. Negative selects the resting pose.
static inline void pinguiniDraw(int texture, int highDetail, int frame) {
    const PingMesh *m = highDetail ? &ping500 : &ping300;
    const uint8_t *light = highDetail ? pingLight500 : pingLight300;
    if (!texture) return;
    glBindTexture(0, texture);
    glColor3b(255,255,255);
    for (int i=0; i<PING_COUNT; ++i) {
        const PingPart *p = m->parts+i;
        const int16_t *key = frame<0 ? 0 : (highDetail ? pingRun500 : pingRun300)[i][frame%12];
        glPushMatrix();
        glTranslatef32(p->x,p->y+(key?key[0]:0),p->z+(key?key[1]:0));
        if (key && key[2]) glRotateXi(key[2]);
        glBegin(GL_TRIANGLES);
        for (int j=p->start; j<p->start+p->count; ++j) {
            if (j % 3 == 0) {
                uint8_t level = light[j / 3];
                glColor3b(level,level,level);
            }
            // UVs in ping_data use a 128-unit atlas. Hardware texture is 256 wide.
            const PingVertex *v = m->vertices+m->indices[j];
            glTexCoord2t16(v->u * 2, v->v * 2);
            glVertex3v16(v->x,v->y,v->z);
        }
        glEnd();
        glPopMatrix(1);
    }
}
