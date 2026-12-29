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
// The deck points along local +Z, before turning the rider sideways.
static void shortboard(int spray) {
    static const int z[] = {-158, -115, -68, 58, 107, 146, 176};
    static const int half[] = {39, 60, 67, 65, 49, 26, 2};
    static const int rise[] = {10, 2, 0, 0, 6, 19, 37};
    static const int paint[] = {RED, SUN, TEAL, WHITE, SUN, RED};
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    for (int j = 0; j < 6; j++) {
        V a = {-half[j], rise[j], z[j]}, b = {half[j], rise[j], z[j]};
        V c = {half[j + 1], rise[j + 1], z[j + 1]}, d = {-half[j + 1], rise[j + 1], z[j + 1]};
        quad(paint[j], a, b, c, d);
        quad(NAVY, add(a, 0, -13, 0), add(b, 0, -13, 0), add(c, 0, -13, 0), add(d, 0, -13, 0));
        quad(WHITE, a, d, add(d, 0, -13, 0), add(a, 0, -13, 0));
        quad(WHITE, b, c, add(c, 0, -13, 0), add(b, 0, -13, 0));
        if (!j)
            quad(SUN, a, b, add(b, 0, -13, 0), add(a, 0, -13, 0));
    }
    for (int s = -1; s <= 1; s += 2) {
        quad(NAVY, (V){0, 3, -97}, (V){s * 49, 4, -125}, (V){s * 49, 5, -111}, (V){0, 3, -79});
        if (!spray)
            continue;
        for (int j = 0; j < 6; j++) {
            int t = (clockTick * 6 + 19 * j + s * 8 + 108) % 108;
            V p = {s * (54 + t / 2), 5 + t * (108 - t) * (j % 3 + 1) / 160, -62 - 2 * t};
            quad(j % 3 ? WHITE : TEAL, add(p, -9, 0, 0), add(p, 9, 0, 0), add(p, 6, 7, -24),
                 add(p, -3, 7, -24));
        }
    }
    glEnd();
}
static void drawCrew(int id, int lod, int running, int board) {
    int lean = board ? sinLerp(clockTick * 340) / 9 : 0;
    if (board) {
        glTranslatef32(0, 23, 0);
        glRotateYi(1040 + lean);
        glRotateZi(lean / 2);
        shortboard(gallery || (!bots[id].y && !bots[id].slope));
        glRotateYi(6820);
    }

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
        if (board) {
            int side = (j == 3 || j == 5) ? -1 : 1;
            int leg = j == 5 || j == 6;
            glTranslatef32(part->x + (leg ? side * 17 : 0), part->y - (leg ? 0 : 13), part->z);
            if (j <= 1)
                glRotateYi(-5150 + lean);
            if (j == 3 || j == 4)
                glRotateZi(side * 5570 + lean);
            if (leg)
                glRotateYi(side * 1050);
        } else {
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
    int board = i == 2 && m >= 1400 && m < 1850 && !b->grind;
    if (elapsed > 0 && !board)
        glRotateXi(670);
    drawCrew(i, ai[i] - pos > 9 * M, elapsed > 0, board);
    glPopMatrix(1);
}
static void showroom(void) {
    horizon(380 + turn / 45, 35);
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glFrustumf32(-68, 68, -51, 51, 80, 9000);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    int board = gallery == 3 && pose == 2;
    glRotateXi(board ? 1960 : 670);
    glTranslatef32(0, board ? -296 : -173, board ? -418 : -353);
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    for (int i = 0; !board && i < 16; i++) {
        int a = i * 2048, b = a + 2048;
        V p = {cosLerp(a) / 27, 0, sinLerp(a) / 27}, q = {cosLerp(b) / 27, 0, sinLerp(b) / 27};
        quad(i % 2 ? TEAL : WHITE, p, q, add(q, 0, -13, 0), add(p, 0, -13, 0));
        quad(C(5, 11, 23), p, q, (V){0, 0, 0}, (V){0, 0, 0});
    }
    glEnd();
    glRotateYi(turn + (board ? -5660 : 0));
    drawCrew(gallery - 1, 0, pose, board);
    glFlush(0);
}
