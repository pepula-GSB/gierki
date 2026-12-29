typedef struct {
    s16 x, y, z;
    u8 u, v;
} RacerPoint;
typedef struct {
    u16 shade;
    RacerPoint p[4];
} RacerFace;
typedef struct {
    s16 x, y, z;
    u16 count;
    RacerFace faces[];
} RacerPart;
extern const u8 crewData[], crewUV[];
static const RacerPart *rig[2][3][8];
static int skin[3], gallery, turn, pose;
static const char *names3[] = {"COOLEON", "SQUIRRY", "CHIMPS"};
static void loadCrew(void) {
    const u8 *ptr = crewData;
    for (int lod = 0; lod < 2; lod++)
        for (int k = 0; k < 3; k++)
            for (int j = 0; j < 8; j++) {
                const RacerPart *part = (const RacerPart *)ptr;
                rig[lod][k][j] = part;
                ptr += sizeof *part + part->count * sizeof(RacerFace);
            }
    for (int k = 0; k < 3; k++) {
        const u8 *tex = crewUV + k * 2080;
        glGenTextures(1, &skin[k]);
        glBindTexture(0, skin[k]);
        glTexImage2D(0, 0, GL_RGB16, TEXTURE_SIZE_64, TEXTURE_SIZE_64, 0, 0, tex);
        glColorTableEXT(0, 0, 16, 0, 0, tex + 2048);
    }
}
static void drawCrew(int id, int lod, int running) {
    int phase = (clockTick * (id == 0 ? 1930 : id == 1 ? 2040 : 1820) + id * 9600) & 32767;
    int swing = running ? sinLerp(phase) : 0;
    if (!gallery && bots[id].grind)
        swing = 600;
    else if (!gallery && bots[id].y)
        swing = 2800;
    int bob = running ? abs(swing) / 275 : sinLerp(clockTick * 183) / 1330;
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_BACK | POLY_FOG);
    for (int j = 0; j < 8; j++) {
        const RacerPart *part = rig[lod][id][j];
        if (!part->count)
            continue;
        if (j < 2)
            glBindTexture(0, j == 0 ? skin[id] : 0);
        glPushMatrix();
        glTranslatef32(part->x, part->y + (j == 5 || j == 6 ? bob / 2 : bob), part->z);
        if (j <= 1) {
            glRotateZi(swing / 11);
            glRotateXi(running ? 350 : 0);
        }
        if (j == 2)
            glRotateYi(swing / 5);
        if (j == 3 || j == 4)
            glRotateXi(-850 + (j == 3 ? 1 : -1) * swing * (id == 2 ? 10 : 8) / 8);
        if (j == 5 || j == 6)
            glRotateXi((j == 5 ? -1 : 1) * swing);
        if (j == 7) {
            glRotateYi(sinLerp(running ? phase : clockTick * 143) / 4);
            glRotateXi(bob * 45);
        }
        glTranslatef32(-part->x, -part->y, -part->z);
        glBegin(GL_QUADS);
        for (int n = 0; n < part->count; n++) {
            const RacerFace *f = part->faces + n;
            glColor(f->shade);
            for (int a = 0; a < 4; a++) {
                const RacerPoint *p = f->p + a;
                if (!j)
                    glTexCoord2t16(8 + p->u * 16, 8 + p->v * 16);
                glVertex3v16(p->x, p->y, p->z);
            }
        }
        glEnd();
        glPopMatrix(1);
    }
}
static void rival(int i) {
    int m = ai[i] / M;
    if (ai[i] < pos - 75 || ai[i] > pos + 56 * M || m >= 3200)
        return;
    V a = place(m, botX[i], 0), v = rel(place(m + 1, botX[i], 0), a);
    int u = ai[i] % M;
    glPushMatrix();
    glTranslatef32(a.x + v.x * u / M, a.y + v.y * u / M, a.z + v.z * u / M);
    glRotateYi(path[m].yaw);
    glRotateXi(path[m].pitch);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    quad(C(8, 10, 14), (V){-66, 6, -35}, (V){66, 6, -35}, (V){74, 6, 37}, (V){-74, 6, 37});
    glEnd();
    const Bot *b = bots + i;
    glTranslatef32(0, b->y + b->slope, 0);
    if (b->grind || b->surge || b->turbo) {
        glBegin(GL_QUADS);
        for (int j = 0; j < (b->grind ? 8 : 4); j++) {
            int t = (clockTick * 9 + j * 41 + i * 25) % 112, side = j % 2 ? 1 : -1;
            int x = side * (21 + t / 2), z = 24 + t * 2;
            int y = b->grind ? 12 + t * (112 - t) * (1 + j % 4) / 180 : 27 + j * 11;
            int color = b->grind ? (t < 40   ? WHITE
                                    : t < 80 ? SUN
                                             : C(31, 11, 0))
                                 : (j < 2 ? TEAL : WHITE);
            quad(color, (V){x - 7, y, z}, (V){x + 7, y, z}, (V){x + side * 9, y + 6, z + 44},
                 (V){x + side * 9 - 3, y + 6, z + 44});
        }
        glEnd();
    }
    if (b->grind)
        glRotateZi(1100);
    else if (b->y)
        glRotateXi(-b->dy * 38);
    glRotateYi(16384);
    if (elapsed > 0)
        glRotateXi(670);
    drawCrew(i, ai[i] - pos > 9 * M, elapsed > 0);
    glPopMatrix(1);
}
static void showroom(void) {
    horizon(380 + turn / 45, 35);
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glFrustumf32(-68, 68, -51, 51, 80, 9000);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    glRotateXi(670);
    glTranslatef32(0, -173, -353);
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    for (int i = 0; i < 16; i++) {
        int a = i * 2048, b = a + 2048;
        V p = {cosLerp(a) / 27, 0, sinLerp(a) / 27}, q = {cosLerp(b) / 27, 0, sinLerp(b) / 27};
        quad(i % 2 ? TEAL : WHITE, p, q, add(q, 0, -13, 0), add(p, 0, -13, 0));
        quad(C(5, 11, 23), p, q, (V){0, 0, 0}, (V){0, 0, 0});
    }
    glEnd();
    glRotateYi(turn);
    drawCrew(gallery - 1, 0, pose);
    glFlush(0);
}
