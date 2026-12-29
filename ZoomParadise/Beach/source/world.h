typedef struct {
    int x, y, z;
} V;
typedef struct {
    V p;
    int yaw, pitch, s, c, sp, cp;
} Frame;
static Frame path[3352];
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
    for (int i = 1; i < 3352; i++) {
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
            p = -1985;
        if (i >= 2470 && i < 2580)
            p = (i - 2470) * 32768 / 110;
        if (i >= 2750 && i < 3000)
            d = -21;
        yaw += d;
        V a = path[i - 1].p;
        path[i] = (Frame){add(a, -mul(mul(128, sinLerp(yaw)), cosLerp(p)), mul(128, sinLerp(p)),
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
static void palm(V v, int id) {
    int h = 780 + (id % 5) * 68;
    V u = add(v, 90, h, 0);
    quad(C(17, 9, 4), add(v, -44, -100, 0), add(v, 44, -100, 0), add(u, 22, 0, 0),
         add(u, -22, 0, 0));
    for (int i = 0; i < 7; i++) {
        int a = i * 4681 + id * 71 + sinLerp(clockTick * 105) / 13;
        int x = mul(455, cosLerp(a)), z = mul(455, sinLerp(a));
        V p = add(u, x / 2, 120, z / 2);
        quad(i % 2 ? GRASS : C(1, 17, 6), u, add(p, z / 5, 0, -x / 5), add(u, x, -94, z),
             add(p, -z / 5, 0, x / 5));
    }
}
static void hotel(V v) {
    box(v, 640, 1230, 750, WHITE);
    box(add(v, 0, 1230, 0), 689, 128, 790, RED);
    for (int j = 0; j < 4; j++) {
        box(add(v, 0, 148 + j * 258, 0), 645, 130, 760, C(2, 15, 25));
        box(add(v, 0, 122 + j * 258, 0), 675, 31, 780, C(27, 30, 31));
    }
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
        quad(alt ? C(11, 14, 9) : C(14, 16, 10), place(m, -w - 50, -40), place(n, -b - 50, -40),
             place(n, -b - 311, 1300), place(m, -w - 311, 1300));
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
    if (m < 950 || m >= 2750) {
        if (!(m % 16))
            palm(place(m, -w - 135, 0), m);
        if (m % 32 == 8 && (m < 400 || m > 2750))
            palm(place(m, w + 144, 0), m + 1);
        if (m % 48 == 0 && (m < 465 || m > 2750))
            hotel(place(m, -w - 1140, -100));
        if (m >= 400 && m < 950 && m % 24 == 0) {
            V v = place(m, w + 227, 0);
            panel(WHITE, v, 10, 267);
            for (int i = -2; i <= 2; i++)
                panel(i % 2 ? WHITE : PINK, add(v, i * 77, 260 - abs(i) * 31, 0), 39, 50);
        }
        if (m >= 2750 && m % 32 == 0) {
            V v = place(m, w + 1200, -40);
            box(v, 360, 154, 180, WHITE);
            panel(NAVY, v, 10, 1040);
            quad(WHITE, add(v, 0, 980, 0), add(v, -333, 215, 0), add(v, -5, 215, 0),
                 add(v, 0, 980, 0));
            panel(RED, add(v, 80, 926, 0), 81, 85);
        }
    }
    if (m >= 1400 && m < 1850 && m % 16 == 0) {
        int s = m % 32 ? 1 : -1;
        V v = place(m, s * (w + 494), -86);
        box(v, 530, 115, 502, C(31, 26, 14));
        palm(v, m);
        if (m % 48 == 0) {
            box(v, 184, 625, 133, C(19, 13, 8));
            panel(NAVY, add(v, 0, 411, 142), 152, 61);
            box(add(v, 0, 247, 151), 48, 216, 54, C(23, 16, 11));
            panel(NAVY, add(v, 0, 143, 142), 110, 32);
        }
    }
    if (m >= 1850 && m < 2350 && m % 16 == 0)
        palm(place(m, -w - 220, 832), m);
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
    int yaw = f.yaw;
    bgSetScroll(skyId, (215 - yaw / 49 + m / 7 + 512) % 512,
                47 + CLAMP((pitch > 16384 ? pitch - 32768 : pitch) / 110, -25, 14));
    bgUpdate();
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    int fr = boost || burst ? 81 : 72;
    glFrustumf32(-fr, fr, -fr * 3 / 4, fr * 3 / 4, 80, 15500);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    glRotateXi(1350);
    glTranslatef32(-lane, -360 - air * 2 / 3, -635);
    glRotateXi(-pitch);
    glRotateYi(-yaw);
    glBindTexture(0, 0);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
    glBegin(GL_QUADS);
    if (m < 8)
        quad(C(29, 25, 20), place(0, -1280, 0), place(0, 1280, 0),
             add(place(0, 1280, 0), 0, 0, 1200), add(place(0, -1280, 0), 0, 0, 1200));
    int lo = m < 8 ? 0 : (m - 8) & ~3;
    glEnd();
    surface(lo, m);
    glBegin(GL_QUADS);
    extras(m);
    for (int k = lo; k < m + 100;) {
        int step = k >= 2464 && k < 2584 ? 2 : 4;
        road(k, k + step);
        if (!(k % 8) && k < m + 78)
            scenery(k);
        k += step;
    }
    for (int j = 0; j < 4; j++)
        if (cps[j] > m - 6 && cps[j] < m + 85)
            arch(cps[j], OCEAN);
    if (m < 10)
        arch(0, RED);
    if (m > 3090)
        arch(3200, SUN);
    for (int i = 0; i < 14; i++) {
        int k = pads[i];
        if (k < m - 6 || k > m + 90)
            continue;
        field(k, k + 5, -339, 339, 12, OCEAN);
        for (int j = 0; j < 2; j++)
            for (int s = -1; s <= 1; s += 2) {
                int l = k + 2 * j;
                quad(WHITE, place(l, 240 * s, 18), place(l + 1, 0, 18), place(l + 2, 0, 18),
                     place(l + 1, 240 * s, 18));
            }
    }
    for (int i = 0; i < 6; i++) {
        int k = ramps[i];
        if (k < m - 6 || k > m + 84)
            continue;
        field(k - 4, k, -380, 380, 11, RED);
        field(k - 2, k - 1, -330, 330, 16, SUN);
    }
    for (int k = 0; k < COUNT; k++)
        if (!fruit[k].taken && fruit[k].m >= m - 1 && fruit[k].m < m + 63)
            pineapple(fruit[k]);
    for (int k = 0; k < 3; k++)
        rival(k);
    for (int j = 0; j < 3; j++)
        if (starts[j] - m < 56 && starts[j] - m > 0) {
            int x = gates[j] * width(starts[j]) * M * 3 / 4;
            field(starts[j] - 5, starts[j] + 1, x - 170, x + 170, 14, PINK);
        }
    if (m > 1040 && m < 1257)
        for (int k = 1096; k < 1250; k += 4)
            if (k > m - 9 && k < m + 56)
                quad(SUN, place(k, 480, 0), place(k, 480, 80), place(k + 4, 480, 80),
                     place(k + 4, 480, 0));
    glEnd();
    glLoadIdentity();
    glRotateXi(1350);
    glTranslatef32(0, -360 - air * 2 / 3, -635);
    glBegin(GL_QUADS);
    quad(C(8, 10, 14), (V){-86, 7, 48}, (V){86, 7, 48}, (V){68, 7, -54}, (V){-68, 7, -54});
    if (boost || burst)
        for (int i = 0; i < 10; i++) {
            int x = (i % 2 ? -1 : 1) * (50 + i * 7), z = (clockTick * 48 + i * 117) % 490;
            quad(i % 3 ? TEAL : WHITE, (V){x, air + 31, z}, (V){x + 8, air + 32, z},
                 (V){x + 7, air + 34, z + 110}, (V){x, air + 34, z + 110});
        }
    glEnd();
    glTranslatef32(0, air + (rail ? 80 : 0) + (surf ? 85 : 0), 0);
    glRotateYi(16384 - steer * 54 + (stunt ? elapsed * 785 : 0));
    glRotateZi(steer * 59);
    if (surf)
        glRotateXi(7700);
    glScalef32(128, 128, 128);
    glPolyFmt(POLY_ALPHA(31) | POLY_CULL_BACK);
    pinguiniDraw(texture, 1, velocity && !surf ? (clockTick / 2) % 12 : -1);
    glFlush(0);
}
