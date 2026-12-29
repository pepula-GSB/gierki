typedef struct {
    int x, y, z;
} V;
typedef struct {
    V p;
    int yaw, pitch, s, c, sp, cp;
} Frame;
static Frame path[3460];
static V origin;
static int texture, skyId;
#define C(r, g, b) RGB15(r, g, b)
#define WHITE C(31, 31, 31)
#define TEAL C(0, 29, 30)
#define NAVY C(2, 4, 11)
#define PINK C(31, 6, 16)
#define SUN C(31, 24, 1)
#define RED C(31, 9, 1)
#define GRASS C(9, 24, 2)
#define OCEAN C(0, 19, 28)
static inline V add(V v, int x, int y, int z) { return (V){v.x + x, v.y + y, v.z + z}; }
static inline V rel(V v, V p) { return add(v, -p.x, -p.y, -p.z); }
static inline int mul(int a, int b) { return a * b >> 12; }
static void roadInit(void) {
    int yaw = 0;
    path[0].c = path[0].cp = 4096;
    for (int i = 1; i < 3460; i++) {
        int p = 0, d = 0;
        if (i >= 150 && i < 263)
            d = 41;
        if (i >= 290 && i < 400)
            d = -44;
        if (i >= 400 && i < 950)
            d = mul(38, sinLerp((i - 400) * 119));
        if (i >= 950 && i < 1400)
            d = mul(33, sinLerp((i - 950) * 146));
        if (i >= 1400 && i < 1850)
            d = mul(49, sinLerp((i - 1400) * 146));
        if (i >= 1850 && i < 2350) {
            d = mul(58, sinLerp((i - 1850) * 131));
            p = 488;
        }
        if (i >= 2350 && i < 2470)
            p = -2340;
        if (i >= 2470 && i < 2580)
            p = (i - 2470) * 32768 / 110;
        if (i >= 2750 && i < 3000)
            d = -21;
        // Smooth hill profiles, with level approaches to the lagoon and loop.
        if (i < 400)
            p = mul(710, sinLerp(i * 32768 / 200));
        if (i >= 400 && i < 950)
            p = mul(422, sinLerp((i - 400) * 65536 / 550));
        if (i >= 950 && i < 1400)
            p = mul(602, sinLerp((i - 950) * 65536 / 450));
        if (i >= 2750 && i < 3200)
            p = mul(640, sinLerp((i - 2750) * 65536 / 450));
        if (i >= 1850 && i < 2350)
            p = 488 + mul(340, sinLerp((i - 1850) * 98304 / 500));
        if (i >= 2320 && i < 2380)
            p = 488 - (i - 2320) * 2828 / 60;
        if (i >= 2440 && i < 2470)
            p = -2340 * (2470 - i) / 30;
        yaw += d;
        V a = path[i - 1].p;
        path[i] = (Frame){add(a, -mul(mul(128, sinLerp(yaw)), cosLerp(p)), sinLerp(p) / 32,
                              -mul(mul(128, cosLerp(yaw)), cosLerp(p))),
                          yaw,
                          p,
                          sinLerp(yaw),
                          cosLerp(yaw),
                          sinLerp(p),
                          cosLerp(p)};
    }
}
static inline V place(int m, int x, int y) {
    Frame *f = path + m;
    int dx = mul(y, f->sp), s = f->s, c = f->c;
    return add(rel(f->p, origin), mul(x, c) + mul(dx, s), mul(y, f->cp), mul(-x, s) + mul(dx, c));
}
static inline void pt(V v) { glVertex3v16(v.x, v.y, v.z); }
static void quad(int color, V a, V b, V c, V d) {
    glColor(color);
    pt(a);
    pt(b);
    pt(c);
    pt(d);
}
static void panel(int color, V v, int w, int h) {
    quad(color, add(v, -w, 0, 0), add(v, w, 0, 0), add(v, w, h, 0), add(v, -w, h, 0));
}
static void box(V v, int w, int h, int d, int col) {
    V a = add(v, -w, 0, d), b = add(v, w, 0, d), c = add(v, w, 0, -d), e = add(v, -w, 0, -d);
    V A = add(a, 0, h, 0), B = add(b, 0, h, 0), D = add(c, 0, h, 0), E = add(e, 0, h, 0);
    quad(col, a, b, B, A);
    int dark = (col >> 1) & C(15, 15, 15);
    quad(dark, b, c, D, B);
    quad(dark, e, a, A, E);
    quad(col, A, B, D, E);
    quad(col, e, E, D, c);
}
static void arch(int m, int col) {
    int w = width(m) * M;
    for (int s = -1; s <= 1; s += 2)
        box(place(m, s * w, 0), 62, 715, 48, col);
    box(place(m, 0, 680), w, 142, 58, col);
    for (int i = -5; i <= 5; i++)
        panel(i % 2 ? NAVY : WHITE, add(place(m, 0, 705), i * 110, 0, 67), 55, 95);
}
static void field(int m, int n, int left, int right, int y, int col) {
    quad(col, place(m, left, y), place(m, right, y), place(n, right, y), place(n, left, y));
}
// Hide the exit where it shares the loop entrance until the camera is inside.
static int visibleEnd(int m, int length) {
    int stop = m + length;
    if (m < 2500 && stop > 2550)
        stop = 2550;
    return stop;
}
static void road(int m, int n) {
    int w = width(m) * M, b = width(n) * M, alt = (m / 4) % 2;
    V a = place(m, -w, 0), c = place(n, -b, 0), d = place(n, b, 0), e = place(m, w, 0);

    for (int s = -1; s <= 1; s += 2) {
        V f = s == 1 ? e : a, g = s == 1 ? d : c;
        quad(m >= 2350 && m < 2750 ? RED
             : alt                 ? WHITE
                                   : TEAL,
             f, g, place(n, s * (b + 55), 0), place(m, s * (w + 55), 0));
        if (m < 950 || m >= 2750) {
            quad(s < 0     ? GRASS
                 : m < 400 ? C(8, 24, 4)
                           : C(31, 28, 18),
                 place(m, s * (w + 55), 0), place(n, s * (b + 55), 0), place(n, s * (b + 680), -36),
                 place(m, s * (w + 680), -36));
        }
        if ((m >= 950 && m < 1400) || (m >= 1850 && m < 2350) || m >= 2750) {
            quad(m < 1400 ? C(25, 15, 5) : WHITE, place(m, s * w, 96), place(n, s * b, 96),
                 place(n, s * b, 131), place(m, s * w, 131));
            if (!(m % 8))
                panel(m < 1400 ? C(14, 7, 3) : OCEAN, f, 29, 157);
        }
        if (m >= 2350 && m < 2750)
            quad(alt ? OCEAN : TEAL, f, g, place(n, s * b, 92), place(m, s * w, 92));
    }
    if (m >= 950 && m < 1400)
        field(m, m + 1, -w, w, 2, C(19, 10, 3));
    if (m < 400 || m >= 2750)
        field(m, m + 2, -12, 12, 4, WHITE);
    if (m >= 400 && m < 950 && m % 8 == 0)
        for (int j = 0; j < 4; j++) {
            int x = (m * 317 + j * 731) % (2 * w - 120) - w;
            field(m, m + 1, x, x + 31, 3, C(30, 22, 11));
        }
    if (m >= 1850 && m < 2350) {
        if (m >= 2100 && m < 2240) {
            quad(C(8, 10, 9), place(m, -w, 480), place(n, -b, 480), place(n, -b / 2, 480),
                 place(m, -w / 2, 480));
            quad(m < 2116 ? TEAL : C(8, 11, 8), place(m, -w / 2, 0), place(n, -b / 2, 0),
                 place(n, -b / 2, 480), place(m, -w / 2, 480));
        }
    }
}
static void scenery(int m) {
    if (m > 3199)
        return;
    int w = width(m) * M;
    if (m >= 1400 && m < 1850 && m % 16 == 0)
        box(place(m, (m % 32 ? 1 : -1) * (w + 494), -86), 530, 115, 502, C(31, 26, 14));
    if (m % 24 == 0 && m >= 950 && m < 1400) {
        V v = place(m, w + 95, 0);
        panel(WHITE, v, 11, 492);
        panel(m % 48 ? RED : OCEAN, add(v, 80, 378, 0), 80, 115);
    }
    if (m == 600) {
        V v = place(600, -w * 3 / 4, 0);
        box(v, 375, 90, 47, C(21, 11, 5));
        box(add(v, 0, 512, 0), 412, 95, 297, SUN);
        for (int s = -1; s <= 1; s += 2)
            box(add(v, s * 330, 0, 0), 20, 530, 25, C(16, 7, 2));
    }
}
#include "detail.h"
#include "coast.h"
#include "scenery.h"
#include "festival.h"
static void pineapple(Fruit f) {
    int h = 112 + sinLerp(clockTick * 340 + f.m * 117) / 160;
    V v = place(f.m, f.x, h);
    int r = f.type ? 76 : 56;
    int c = f.type == 2 ? TEAL : f.type ? SUN : C(31, 18, 0);
    int z = cosLerp(clockTick * 210 + f.m * 73) / 120;
    V top = add(v, 0, 85, 0), bottom = add(v, 0, -68, 0), l = add(v, -r, 0, z), b = add(v, 0, 0, r),
      a = add(v, r, 0, -z);
    quad(c, top, l, b, top);
    quad(f.type == 2 ? WHITE : SUN, top, b, a, top);
    quad(c, l, b, bottom, l);
    quad(f.type == 2 ? OCEAN : RED, b, a, bottom, b);
    quad(c, top, a, bottom, l);
    for (int i = -1; i < 2; i++)
        quad(f.type ? WHITE : GRASS, add(top, -18, -20, 0), add(top, 18, -20, 0),
             add(top, i * 69, 89 - abs(i) * 31, 0), add(top, 0, 12, 0));
}
static void rival(int i) {
    int m = ai[i] / M;
    if (ai[i] < pos - 75 || ai[i] > pos + 66 * M || m >= 3200)
        return;
    int c = i == 0 ? C(22, 31, 1) : i == 1 ? C(25, 8, 2) : C(10, 4, 2);
    int stripe = i == 0 ? C(19, 5, 31) : i == 1 ? PINK : SUN;
    int bob = sinLerp(clockTick * 1310 + i * 10700) / 160;
    V v = place(m, botX[i], abs(bob));
    oval(add(v, 0, 94, 0), 55, 66, 48, i == 1 ? TEAL : c);
    oval(add(v, 0, 177, 0), 72, 60, 64, c);
    box(add(v, 0, 179, 0), 68, 18, 58, stripe);
    for (int s = -1; s <= 1; s += 2) {
        oval(add(v, s * 35, 21, bob * s), 35, 23, 51, stripe);
        panel(WHITE, add(v, s * 35, 6, bob * s + 52), 25, 9);
        box(add(v, s * 58, 61, -bob * s), 14, 65, 21, c);
        if (i)
            box(add(v, s * 64, i == 1 ? 196 : 154, 0), 26, 50, 24, c);
    }
    if (!i) {
        box(add(v, 0, 209, 0), 20, 39, 48, c);
        box(add(v, 49, 65, 65), 45, 71, 22, GRASS);
    }
    if (i == 1) {
        box(add(v, 0, 41, 0), 68, 36, 49, PINK);
        oval(add(v, 67, 146, 105), 51, 79, 31, c);
        jewel(add(v, 43, 203, 105), 46, 36, 30, WHITE);
    }
}
static void drawWorld(void) {
    int m = pos / M, rem = pos % M;
    Frame f = path[m];
    V delta = rel(path[m + 1].p, f.p);
    origin = add(f.p, delta.x * rem / M, delta.y * rem / M, delta.z * rem / M);
    int pitch = f.pitch;
    if (m >= 2470 && m < 2580)
        pitch += rem * 298 / M;
    int yaw = f.yaw + (path[m + 1].yaw - f.yaw) * rem / M;
    if (m < 2469 || m >= 2580)
        pitch += (path[m + 1].pitch - f.pitch) * rem / M;
    int tilt = (pitch > 16384 ? pitch - 32768 : pitch);
    horizon(373 - yaw / 34 + m / 6, 49 + CLAMP(tilt / 95, -32, 2) - air / 64);
    int height = air + rampY;
    int cameraY = 324 + height * 4 / 5;
    int cameraZ = 478 + drive / 2;
    int shake = crash > 21 ? (crash - 21) * sinLerp(crash * 10200) / 420 : 0;
    int cameraTilt = 1190 - steer * 2 + shake;
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    int fr = 66 + drive / 5 + kickFX / 3;
    glFrustumf32(-fr, fr, -fr * 3 / 4, fr * 3 / 4, 80, 30000);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    glRotateZi(-steer * 15);
    glRotateXi(cameraTilt);
    glTranslatef32(-lane, -cameraY, -cameraZ);
    glRotateXi(-pitch);
    glRotateYi(-yaw);
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE | POLY_FOG);
    glBegin(GL_QUADS);
    if (m < 8)
        quad(C(29, 25, 20), place(0, -1280, 0), place(0, 1280, 0),
             add(place(0, 1280, 0), 0, 0, 1200), add(place(0, -1280, 0), 0, 0, 1200));
    int lo = m < 8 ? 0 : (m - 8) & ~3;
    glEnd();
    int farStart = surface(lo, m);
    cargoDraw(m);
    backdrop(m, lo);
    festivalDraw(m, lo);
    decorate(m, lo);
    oceanAndCliff(lo, m);
    glBegin(GL_QUADS);
    distanceRoad(farStart, visibleEnd(m, 220));
    shoreline(lo, m);
    extras(m);
    for (int k = lo; k < visibleEnd(m, 100);) {
        int step = k >= 2464 && k < 2584 ? 2 : 4;
        road(k, k + step);
        if (!(k % 8) && k < m + 78)
            scenery(k);
        k += step;
    }
    for (int j = 0; j < 4; j++)
        if (cps[j] > m - 6 && cps[j] < m + 165)
            arch(cps[j], OCEAN);
    if (m < 10)
        arch(0, RED);
    if (m > 3010)
        arch(3200, SUN);
    obstacles(m);
    for (int k = 0; k < COUNT; k++)
        if (fruit[k].type == 2 && !fruit[k].taken && fruit[k].m >= m - 1 && fruit[k].m < m + 63)
            pineapple(fruit[k]);
    for (int k = 0; k < 3; k++)
        rival(k);
    for (int j = 0; j < 3; j++)
        if (j != 1 && starts[j] - m < 56 && starts[j] - m > 0) {
            int x = gates[j] * width(starts[j]) * M * 3 / 4;
            field(starts[j] - 5, starts[j] + 1, x - 170, x + 170, 14, PINK);
        }
    glEnd();
    glLoadIdentity();
    glRotateZi(-steer * 15);
    glRotateXi(cameraTilt);
    glTranslatef32(0, -cameraY, -cameraZ);
    glBegin(GL_QUADS);
    quad(C(8, 10, 14), (V){-86, 7, 48}, (V){86, 7, 48}, (V){68, 7, -54}, (V){-68, 7, -54});
    splinters(height);
    if (rail) {
        // Hot sparks fan out from the contact point. A wider spray marks touchdown.
        int hit = kickFX > 9;
        for (int i = 0; i < (hit ? 32 : 19); i++) {
            int t = (clockTick * (7 + i % 5) + i * 37) % 120;
            int sign = i & 1 ? 1 : -1;
            int x = sign * (14 + t * (4 + i % 7 + hit * 5) / 8);
            int y = height + 6 + t * (120 - t) * (1 + i % 5 + hit * 3) / 160;
            int z = 12 + t * 3 / 2;
            int w = 5 + (120 - t) / 28;
            int c = t < 35 ? WHITE : t < 73 ? SUN : C(31, 10, 0);
            V h = {x, y, z}, tail = {x + sign * (9 + i % 12), y + 9 - t / 6, z + 29};
            quad(c, add(h, -w, 0, 0), add(h, w, 0, 0), add(tail, 1, 0, 0), add(tail, -1, 0, 0));
            if (t < 50 && i % 3 == 0)
                quad(WHITE, add(h, -13, 0, 0), add(h, 0, 4, 0), add(h, 13, 0, 0), add(h, 0, -4, 0));
        }
    } else if (velocity > 9)
        for (int i = 0; i < (drive > 53 ? 16 : 7); i++) {
            int q = (clockTick * (4 + velocity / 12) + i * 31) % 120;
            int x = (i % 2 ? -1 : 1) * (39 + q * (i % 4 + 1) / 4), z = 30 + q * 2;
            int y = height + 14 + (q * (120 - q) / 120) * (1 + i % 3);
            int c = drive > 56              ? (i % 2 ? TEAL : WHITE)
                    : m >= 1400 && m < 1850 ? WHITE
                                            : C(31, 26, 16);
            if (air && drive < 54)
                continue;
            int r = velocity > 55 ? 6 : 4;
            quad(c, (V){x - r, y, z}, (V){x + r, y, z}, (V){x + r, y + 8, z + 10},
                 (V){x - r, y + 8, z + 10});
        }
    glEnd();
    glTranslatef32(0, height + (surf ? 85 : 0), 0);
    glRotateYi(16384 - steer * 54 +
               (stunt ? (leapTicks < 30 ? leapTicks * 1092 : 0) : (rail ? 4100 : 0)));
    glRotateZi(steer * 59 + hitSide * crash * 58);
    if (crash)
        glRotateXi(-crash * 102);
    if (!surf && !rail)
        glRotateXi(drive * 10);
    if (surf)
        glRotateXi(7700);
    glScalef32(128, 128, 128);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_BACK);
    pinguiniDraw(texture, 1, velocity && !surf && !rail ? runPhase / 256 : -1);
    glFlush(0);
}
