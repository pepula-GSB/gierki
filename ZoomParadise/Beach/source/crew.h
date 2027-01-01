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
#include "roster.h"
static const RacerPart *rig[2][RACER_COUNT - 1][8];
static int skin[RACER_COUNT - 1], gallery, turn, pose;
static void loadCrew(void) {
    const u8 *ptr = crewData;
    for (int lod = 0; lod < 2; lod++)
        for (int k = 0; k < RACER_COUNT - 1; k++)
            for (int j = 0; j < 8; j++) {
                const RacerPart *part = (const RacerPart *)ptr;
                rig[lod][k][j] = part;
                ptr += sizeof *part + part->count * sizeof(RacerFace);
            }
    for (int k = 0; k < RACER_COUNT - 1; k++) {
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
// Alternate tail mesh: root at the skirt, curved heel and a raised cream tip.
static void tailSurf(int spray, int lean) {
    // Centre y,z, half-width, and the y,z components of the section radius.
    static const int rings[][5] = {
        {54, -26, 19, 0, -18},  {54, -79, 27, 19, -9}, {25, -117, 39, 20, 5}, {-8, -102, 53, 9, 22},
        {-20, -49, 65, -19, 7}, {-21, 35, 69, -21, 0}, {-13, 95, 59, -19, 8}, {7, 137, 45, -17, 14},
        {34, 160, 29, -12, 16}, {59, 169, 0, 0, 0}};
    static const int fur[] = {C(24, 7, 1),  C(30, 10, 1), C(31, 13, 2),  C(30, 11, 1), C(31, 13, 2),
                              C(31, 16, 3), C(31, 18, 5), C(31, 29, 22), C(31, 31, 27)};
    V section[2][8];
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    for (int k = 0; k < NUM(rings); k++) {
        const int *r = rings[k];
        V *row = section[k & 1], *prev = section[1 - (k & 1)];
        for (int j = 0; j < 8; j++) {
            int t = j * 4096, c = cosLerp(t);
            row[j] = (V){r[2] * sinLerp(t) / 4096,
                         r[0] + r[3] * c / 4096 + (k > 5 ? (k - 5) * lean / 125 : 0),
                         r[1] + r[4] * c / 4096};
        }
        if (k)
            for (int j = 0; j < 8; j++) {
                int n = (j + 1) & 7;
                int shade = (j == 0 || j == 7) ? C(5, 4, 0) : (j == 1 || j == 6) ? C(2, 2, 0) : 0;
                quad(fur[k - 1] - shade, prev[j], prev[n], row[n], row[j]);
            }
    }
    if (spray)
        for (int side = -1; side <= 1; side += 2)
            for (int j = 0; j < 6; j++) {
                int t = (clockTick * 7 + j * 19 + side * 7 + 114) % 114;
                V p = {side * (54 + t / 2), -37 + t * (114 - t) * (j % 3 + 1) / 125, -29 - t * 2};
                quad(j % 3 ? WHITE : TEAL, add(p, -9, 0, 0), add(p, 9, 0, 0), add(p, 4, 8, -23),
                     add(p, -4, 8, -23));
            }
    glEnd();
}
// Two footfalls per cycle. Each fan of droplets follows the planted shoe.
static void waterSteps(int phase, int paired) {
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    for (int s = -1; s <= 1; s += 2) {
        int age = ((phase + (!paired && s > 0 ? 16384 : 0)) & 32767) / 256;
        for (int j = 0; j < 8; j++) {
            int t = age - j * 3;
            if (t < 0 || t > 95)
                continue;
            V p = {s * (40 + t * (j % 4 + 1) / 2), 6 + t * (96 - t) * (j % 3 + 1) / 83, 18 - t * 2};
            int w = 14 - t / 10;
            quad(j % 3 ? WHITE : TEAL, add(p, -w, 0, 0), add(p, w, 0, 0), add(p, 4, 11, -14),
                 add(p, -4, 11, -14));
        }
    }
    glEnd();
}
static void drawCrew(int id, int lod, int running, int water, const Bot *bot) {
    int airborne = bot ? bot->y : !gallery && air;
    int grinding = bot ? bot->grind : !gallery && rail;
    int spray = gallery || (!airborne && !(bot ? bot->slope : rampY));
    if (id == PENGUIN) {
        if (water && spray) {
            glTranslatef32(0, 85, 0);
            glRotateXi(7700);
        }
        glScalef32(128, 128, 128);
        glPolyFmt(POLY_ALPHA(31) | POLY_CULL_BACK);
        int frame = bot || gallery ? (clockTick / 2) % 12 : runPhase / 256;
        pinguiniDraw(texture, !lod, running && !grinding && !(water && spray) ? frame : -1);
        glBindTexture(0, 0);
        return;
    }
    int dash = water && id == 0 && spray;
    int kangaroo = id == KANGO;
    int model = kangaroo ? 3 : id;
    int board = water && (id == 1 || id == 2);
    int lean = board ? sinLerp(clockTick * 340) / 9 : 0;
    int phase = (clockTick * (dash      ? 2600
                              : id == 0 ? 1930
                              : id == 1 ? 2040
                                        : 1820) +
                 id * 9600) &
                32767;
    if (dash)
        waterSteps(phase, 0);
    if (board) {
        glTranslatef32(0, id == 1 ? 47 : 23, 0);
        glRotateYi((id == 1 ? -1470 : 1040) + lean);
        glRotateZi(lean / 2);
        if (id == 1)
            tailSurf(spray, lean);
        else
            shortboard(spray);
        glRotateYi(id == 1 ? 2650 : 6820);
    }
    int swing = running ? sinLerp(phase) : 0;
    if (grinding)
        swing = 600;
    else if (airborne)
        swing = 2800;
    // A visual bound only. Collision, jump and rail height stay in race.h.
    int bound = 0;
    if (kangaroo && !airborne && !grinding && (running || water)) {
        int cycle = (clockTick * (water ? 1440 : 2100)) & 32767;
        bound = (4096 - cosLerp(cycle)) / (water ? 137 : 305);
        if (water && spray)
            waterSteps(cycle, 1);
    }
    int bob = running ? abs(swing) / 275 : sinLerp(clockTick * 183) / 1330;
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_BACK | POLY_FOG);
    for (int j = 0; j < 8; j++) {
        const RacerPart *part = rig[lod][model][j];
        if (!part->count || (board && j == 7))
            continue;
        if (j < 2)
            glBindTexture(0, j == 0 ? skin[model] : 0);
        glPushMatrix();
        if (kangaroo) {
            int side = j == 3 || j == 5 ? -1 : 1;
            int tuck = airborne ? 40 : bound;
            glTranslatef32(part->x, part->y + bound, part->z);
            if (j < 2)
                glRotateXi(tuck * 12 + bob * 15);
            if (j == 3 || j == 4) {
                glRotateZi(side * (grinding ? 5400 : 700 + tuck * 47));
                glRotateXi(-1150 + tuck * 50);
            }
            if (j == 5 || j == 6)
                glRotateXi(grinding ? side * 1150 : -tuck * 50);
            if (j == 7) {
                glRotateXi(400 - tuck * 18);
                glRotateYi(sinLerp(clockTick * 430) / 4);
            }
        } else if (dash) {
            int side = (j == 3 || j == 5) ? -1 : 1;
            int leg = j == 5 || j == 6;
            int lift = side * cosLerp(phase);
            glTranslatef32(part->x,
                           part->y + (leg ? (lift > 0 ? lift / 113 : 0) : abs(swing) / 350),
                           part->z + (leg ? side * swing / 195 : 0));
            if (j <= 1)
                glRotateZi(swing / 10);
            if (j == 2)
                glRotateYi(swing / 4);
            if (j == 3 || j == 4) {
                glRotateZi(side * 2350);
                glRotateXi(1550 - side * swing / 2);
            }
            if (leg)
                glRotateXi(-side * swing * 5 / 4);
            if (j == 7) {
                glRotateXi(1650);
                glRotateYi(swing / 3);
            }
        } else if (board) {
            int side = (j == 3 || j == 5) ? -1 : 1;
            int leg = j == 5 || j == 6;
            glTranslatef32(part->x + (leg ? side * 17 : 0), part->y - (leg ? 0 : 13), part->z);
            if (j <= 1)
                glRotateYi((id == 1 ? -1700 : -5150) + lean);
            if (j == 3 || j == 4)
                glRotateZi(side * (id == 1 ? 4930 : 5570) + lean);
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
                if (id == 1 && !bot && !gallery) {
                    glScalef32(3480, 3480, 3480);
                    glRotateYi(-1650);
                }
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
// Racing frame, +Z trails behind the runner. No texture or extra VRAM.
static void boostWake(void) {
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    for (int s = -1; s <= 1; s += 2) {
        for (int j = 0; j < 3; j++) {
            int t = (clockTick * 11 + j * 37) % 96;
            int x = s * (60 + j * 14), y = 24 + j * 47;
            int z = 238 - j * 36 + t;
            V a = {x, y, -28}, b = {x + s * 17, y + 9, 54};
            V tip = {x + s * (42 + t / 3), y + 12, z};
            quad(C(0, 13, 31), a, add(b, 0, 17, 0), tip, add(b, 0, -17, 0));
            quad(C(0, 31, 31), a, add(b, 0, 11, 3), add(tip, 0, 1, 4), add(b, 0, -11, 3));
            quad(WHITE, a, add(b, 0, 5, 6), add(tip, 0, 2, 7), add(b, 0, -5, 6));
        }
    }
    glEnd();
}
static void flipPose(int left, int side) {
    int t = FLIP - left;
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    for (int j = 0; j < 9; j++) {
        int angle = j * 3641 + t * 280;
        int x = cosLerp(angle) * (75 + t * 7) / 4096;
        int y = sinLerp(angle) * (75 + t * 5) / 4096;
        int r = left / 2 + 2;
        V a = {x, 118 + y, 56};
        quad(j % 2 ? WHITE : SUN, add(a,-r,0,0), add(a,0,r,0),
             add(a,r,0,0), add(a,0,-r,0));
    }
    glEnd();
    glTranslatef32(0, 112 + t * left, 0);
    glRotateZi(side * t * 32768 / FLIP);
    glRotateXi(sinLerp(t * 16384 / FLIP) / 2);
    glTranslatef32(0, -112, 0);
}
// Render in the local road frame at the point where both feet touch down.
static void lagoonSpray(int left) {
    int t = SPRAY_TIME - left;
    for (int j = 0; j < 16; j++) {
        int a = j * 2048, radius = 62 + t * (7 + j % 4);
        int x = mul(radius, cosLerp(a)), z = mul(radius, sinLerp(a)) / 2;
        int y = 8 + t * left * (2 + j % 3) / 4;
        int r = left / 2 + 3;
        quad(j & 1 ? WHITE : TEAL, (V){x-r,y,z}, (V){x,y+r*2,z},
             (V){x+r,y,z}, (V){x*4/5,y/2,z*4/5});
    }
}
static int rivalVisible(int i) {
    if (ai[i] < pos - (bots[i].tumble ? 244 : 75) || ai[i] > pos + 56 * M || ai[i] >= END)
        return 0;
    int high = bots[i].y + bots[i].slope;
    return !outside(place(ai[i] / M, botX[i], high / 2), 650 + abs(high) / 2);
}
static void rival(int i, int crowded) {
    int m = ai[i] / M;
    V a = place(m, botX[i], 0), v = rel(deckEnd(m + 1, botX[i], 0), a);
    int u = ai[i] % M;
    glPushMatrix();
    glTranslatef32(a.x + v.x * u / M, a.y + v.y * u / M, a.z + v.z * u / M);
    glRotateYi(path[m].yaw);
    glRotateXi(path[m].pitch);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    quad(C(8, 10, 14), (V){-66, 6, -35}, (V){66, 6, -35}, (V){74, 6, 37}, (V){-74, 6, 37});
    if (bots[i].pierSpray)
        lagoonSpray(bots[i].pierSpray);
    glEnd();
    const Bot *b = bots + i;
    glTranslatef32(0, b->y + b->slope, 0);
    if (b->tumble)
        flipPose(b->tumble, b->side);
    else if (b->turbo && !b->grind)
        boostWake();
    else if (b->grind || b->surge || b->drift || b->driftTicks) {
        glBegin(GL_QUADS);
        for (int j = 0; j < (b->grind ? 8 : 4); j++) {
            int t = (clockTick * 9 + j * 41 + i * 25) % 112, side = j % 2 ? 1 : -1;
            int x = side * (21 + t / 2), z = 24 + t * 2;
            int y = b->grind ? 12 + t * (112 - t) * (1 + j % 4) / 180 : 27 + j * 11;
            int color = b->grind ? (t < 40   ? WHITE
                                    : t < 80 ? SUN
                                             : C(31, 11, 0))
                                 : (j < 2 ? TEAL : WHITE);
            if (b->drift) {
                const int hues[] = {TEAL, SUN, PINK};
                color = hues[driftTier(b->drift)];
                y = 8 + t * (112 - t) / 96;
            }
            quad(color, (V){x - 7, y, z}, (V){x + 7, y, z}, (V){x + side * 9, y + 6, z + 44},
                 (V){x + side * 9 - 3, y + 6, z + 44});
        }
        glEnd();
    }
    if (b->grind)
        glRotateZi(1100);
    else if (b->y)
        glRotateXi(-b->dy * 38);
    if (b->drift) {
        int side = curveAt(m) > 0 ? 1 : -1;
        glRotateZi(side * 840);
        glRotateYi(-side * 2300);
    }
    glRotateYi(16384);
    int water = m >= 1400 && m < 1850 && !b->grind && !b->tumble && !b->pierFlight;
    if (elapsed > 0 && !water)
        glRotateXi(670);
    drawCrew(racerId(i), crowded || ai[i] - pos > 9 * M, elapsed > 0 && !b->tumble, water, b);
    glPopMatrix(1);
}
static void showroom(void) {
    horizon(380 + turn / 45, 35);
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glFrustumf32(-68, 68, -51, 51, 80, 9000);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    int board = pose == 2;
    glRotateXi(board ? 1960 : 670);
    glTranslatef32(0, board ? (gallery == 2 ? -328 : -296) : -173,
                   gallery == KANGO + 1 ? (board ? -490 : -418) : board ? (gallery == 2 ? -456 : -418) : -353);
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
    glRotateYi(turn + (picking ? sinLerp(clockTick * 165) / 2 : 0) +
               (board ? (gallery == 2 ? 4350 : -5660) : 0));
    drawCrew(gallery - 1, 0, pose, board, NULL);
    glFlush(0);
}
