// Fixed positions along the course; animation time follows the race clock.
enum { JUICE = 9, FANS, TOWER, LIGHTHOUSE, DOLPHIN, FALLS, MASK, BALLOON, SURF };
static int nearby(int k, int m, int ahead) { return k >= m - 6 && k < m + ahead; }
static V wheelPoint(int k, int x, int a, int radius) {
    return place(k, x + mul(cosLerp(a), radius), 1750 + mul(sinLerp(a), radius));
}
static void ferris(int k, int side) {
    int x = side * (width(k) * M + 1570);
    V hub = place(k, x, 1750);
    box(place(k, x, -path[k].p.y - 95), 1450, path[k].p.y + 155, 620, OCEAN);
    for (int s = -1; s <= 1; s += 2) {
        quad(WHITE, place(k, x + s * 890, 60), place(k, x + s * 660, 60), add(hub, -68, 0, 0),
             add(hub, 68, 0, 0));
    }
    for (int j = 0; j < 16; j++) {
        int a = clockTick * 27 + j * 2048;
        V p = wheelPoint(k, x, a, 1440), q = wheelPoint(k, x, a + 2048, 1440);
        quad(j % 2 ? PINK : SUN, p, q, wheelPoint(k, x, a + 2048, 1340), wheelPoint(k, x, a, 1340));
        if (j % 2)
            continue;
        int col = j % 6 == 0 ? RED : j % 6 == 2 ? TEAL : PINK;
        int dx = mul(sinLerp(a), 27), dy = -mul(cosLerp(a), 27);
        quad(WHITE, add(hub, -dx, -dy, 0), add(hub, dx, dy, 0), add(p, dx, dy, 0),
             add(p, -dx, -dy, 0));
        panel(NAVY, add(p, 0, -227, 49), 155, 236);
        panel(col, add(p, 0, -208, 57), 134, 196);
        panel(C(17, 30, 31), add(p, 0, -127, 65), 104, 94);
    }
    jewel(add(hub, 0, 0, 80), 262, 262, 118, SUN);
}
static void skyRide(int k) {
    int w = width(k) * M;
    for (int s = -1; s <= 1; s += 2) {
        int x = s * (w + 430);
        V a = place(k, x, -85);
        box(a, 75, 1890, 80, OCEAN);
        box(add(a, 0, 1600, 0), 140, 198, 120, SUN);
    }
    for (int j = -4; j < 4; j++) {
        int a = j * 1230, b = a + 1230, y = 1580 + j * j * 29, z = 1580 + (j + 1) * (j + 1) * 29;
        quad(NAVY, place(k, a, y), place(k, b, z), place(k, b, z + 35), place(k, a, y + 35));
    }
    for (int j = 0; j < 3; j++) {
        int x = (clockTick * 10 + k * 49 + j * 3240) % 9720 - 4860,
            y = 1580 + (x / 100) * (x / 100) / 5;
        V a = place(k, x, y - 420);
        panel(NAVY, a, 24, 441);
        box(a, 237, 326, 163, j == 0 ? RED : j == 1 ? TEAL : SUN);
        panel(NAVY, add(a, 0, 91, 177), 205, 205);
        panel(C(15, 28, 31), add(a, 0, 117, 185), 187, 158);
        panel(WHITE, add(a, 0, 110, 194), 11, 175);
    }
}
// A suspended footbridge follows the slope, with sagging cables and stays.
static void bridge(int k, int m) {
    if (k > m + 143 || k + 64 < m - 8)
        return;
    for (int s = -1; s <= 1; s += 2) {
        int x = s * (width(k) * M + 65);
        for (int i = 0; i <= 64; i += 32) {
            V p = place(k + i, x, -115);
            box(p, 74, 1260, 99, C(30, 8, 2));
            box(add(p, 0, 1166, 0), 96, 122, 116, SUN);
            if (s == 1) {
                quad(RED, place(k + i, -x, 945), place(k + i, x, 945), place(k + i, x, 1085),
                     place(k + i, -x, 1085));
                quad(WHITE, place(k + i, -x, 984), place(k + i, x, 984), place(k + i, x, 1016),
                     place(k + i, -x, 1016));
            }
        }
        for (int i = 0; i < 64; i += 4) {
            int u = i % 32 - 16, v = u + 4, y = 377 + 3 * u * u, z = 377 + 3 * v * v;
            quad(SUN, place(k + i, x, y), place(k + i + 4, x, z), place(k + i + 4, x, z + 46),
                 place(k + i, x, y + 46));
            if (i % 32)
                quad(WHITE, place(k + i, x - 14, 99), place(k + i, x + 14, 99),
                     place(k + i, x + 14, y), place(k + i, x - 14, y));
        }
    }
}
static void hoops(int m) {
    // Three luminous arches mark the run into and out of the vertical loop.
    for (int i = 0; i < 6; i++) {
        int k = (i < 3 ? 2396 : 2688) + i % 3 * 16;
        if (!nearby(k, m, 118) || outside(place(k, 0, 0), 1500))
            continue;
        for (int j = 0; j < 12; j++) {
            int a = 16384 * j / 12, b = 16384 * (j + 1) / 12;
            int c = (clockTick / 7 + j + i) % 4 == 0 ? WHITE : i % 2 ? TEAL : SUN;
            quad(c, place(k, mul(1120, cosLerp(a)), mul(1360, sinLerp(a))),
                 place(k, mul(1120, cosLerp(b)), mul(1360, sinLerp(b))),
                 place(k, mul(1230, cosLerp(b)), mul(1470, sinLerp(b))),
                 place(k, mul(1230, cosLerp(a)), mul(1470, sinLerp(a))));
        }
    }
}
typedef struct {
    int k, id, side, gap, width, height;
} Sight;
static const Sight sights[] = {
    {32, JUICE, -1, 408, 542, 879},          {61, SURF, 1, 345, 444, 643},
    {128, MASK, 1, 288, 370, 954},           {178, JUICE, -1, 477, 620, 986},
    {277, SURF, -1, 304, 495, 671},          {365, MASK, -1, 262, 404, 1032},
    {424, TOWER, 1, 360, 575, 1233},         {456, SURF, -1, 205, 473, 700},
    {515, JUICE, -1, 410, 633, 998},         {565, TOWER, 1, 347, 559, 1188},
    {635, JUICE, -1, 420, 593, 954},         {678, SURF, 1, 288, 444, 677},
    {744, TOWER, -1, 300, 518, 1175},        {798, SURF, -1, 351, 557, 749},
    {846, JUICE, -1, 440, 620, 1042},        {918, TOWER, 1, 343, 549, 1170},
    {1010, LIGHTHOUSE, -1, 1941, 936, 2750}, {1190, LIGHTHOUSE, 1, 2021, 886, 2650},
    {1392, MASK, -1, 224, 403, 969},         {1472, FALLS, -1, 1331, 1471, 2406},
    {1533, MASK, 1, 310, 433, 1024},         {1614, FALLS, 1, 1472, 1549, 2512},
    {1710, FALLS, -1, 1240, 1315, 2330},     {1801, MASK, -1, 301, 429, 1024},
    {1856, MASK, 1, 236, 369, 982},          {1912, FALLS, -1, 502, 745, 2315},
    {1988, MASK, 1, 304, 469, 1193},         {2078, FALLS, -1, 571, 778, 2424},
    {2155, FALLS, -1, 541, 719, 2640},       {2278, FALLS, -1, 453, 645, 2225},
    {2344, MASK, 1, 321, 509, 1219},         {2633, MASK, -1, 311, 447, 1086},
    {2775, LIGHTHOUSE, 1, 2208, 1254, 3560}, {2870, JUICE, -1, 482, 661, 1001},
    {2947, SURF, 1, 358, 513, 692},          {3060, LIGHTHOUSE, 1, 2186, 1105, 3385},
    {3114, JUICE, -1, 421, 561, 947}};
// Fabric triangles on alternate sides, with an open centre above the racing line.
static void sunSails(int m, int start) {
    if (start > m + 131 || start + 48 < m - 6)
        return;
    int w = width(start) * M + 44;
    for (int j = 0; j < 5; j++) {
        int k = start + 10 * j, sign = j % 2 ? -1 : 1;
        V a = place(k, w * sign, 948), b = place(k + 10, w * sign, 948),
          tip = place(k + 5, -w * sign / 2, 814 + sinLerp(clockTick * 161 + j * 879) / 118);
        box(place(k, sign * w, -16), 36, 1054, 38, C(15, 8, 3));
        box(place(k + 10, sign * w, -16), 36, 1054, 38, C(15, 8, 3));
        int c = j % 3 == 0 ? PINK : j % 3 == 1 ? OCEAN : SUN;
        quad(c, a, b, tip, a);
        quad(WHITE, a, tip, add(tip, 0, -23, 0), add(a, 0, -42, 0));
        quad(c, b, tip, add(tip, 0, -52, 0), add(b, 0, -64, 0));
        quad(NAVY, tip, place(k + 5, -sign * w, 966), place(k + 5, -sign * w, 978),
             add(tip, 0, 13, 0));
    }
}
static void cascade(int k, int m) {
    if (!nearby(k, m, 118))
        return;
    int x = -width(k) * M;
    for (int i = 0; i < 6; i++) {
        int a = k + i;
        quad(i % 2 ? TEAL : OCEAN, place(a, x - 27, 0), place(a + 1, x - 27, 0),
             place(a + 1, x - 161, 1330), place(a, x - 161, 1330));
        int y = (12288 + i * 491 - clockTick * 19) & 1023;
        int edge = x - 18 - y / 10;
        quad(C(22, 31, 31), place(a, edge, y), place(a + 1, edge, y + 31),
             place(a + 1, edge - 21, y + 212), place(a, edge - 13, y + 145));
        panel(WHITE, place(a, x - 22, 4), 58, 75 + sinLerp(i * 7941 + clockTick * 530) / 86);
    }
}
static void festivalDraw(int m, int lo) {
    glBindTexture(0, 0);
    glBegin(GL_QUADS);
    if (nearby(151, m, 174))
        ferris(151, 1);
    if (nearby(3128, m, 174))
        ferris(3128, 1);
    if (nearby(331, m, 135))
        skyRide(331);
    if (nearby(1256, m, 135))
        skyRide(1256);
    if (nearby(3004, m, 135))
        skyRide(3004);
    sunSails(m, 536);
    sunSails(m, 674);
    sunSails(m, 864);
    cascade(1914, m);
    cascade(2076, m);
    cascade(2270, m);
    bridge(1080, m);
    bridge(1332, m);
    hoops(m);
    glEnd();
    for (int j = 0; j < NUM(sights); j++) {
        const Sight *p = sights + j;
        int k = p->k;
        if (!nearby(k, m, 164))
            continue;
        int x = p->side * (width(k) * M + p->gap);
        int y = p->id == LIGHTHOUSE ? -67 - path[k].p.y : -20;
        prop(p->id, k, x, y, p->width, p->height, j % 2, WHITE);
    }
    for (int k = lo; k < m + 124; k += 4) {
        int w = width(k) * M;
        if ((k < 32 || (k >= 368 && k < 400) || (k >= 928 && k < 950) || (k >= 2320 && k < 2350) ||
             (k >= 3152 && k <= 3200)) &&
            k % 8 == 0) {
            for (int s = -1; s <= 1; s += 2)
                prop(FANS, k, s * (w + 284), -6, 380,
                     504 + sinLerp(k * 1021 + clockTick * 530) / 112, s > 0, WHITE);
        }
        if (k % 216 == 40 && !(k >= 2360 && k < 2650)) {
            int x = (k % 432 == 40 ? 1 : -1) * 2750 + sinLerp(clockTick * 31 + k * 53) / 5;
            prop(BALLOON, k, x, 1590 + sinLerp(clockTick * 95 + k * 15) / 12, 601, 1501,
                 k % 432 == 40, WHITE);
        }
        if (k >= 1400 && k < 1850 && k % 28 == 0) {
            int side = k % 56 == 0 ? 1 : -1;
            int t = (clockTick + k * 7) % 112 - 56;
            if (abs(t) <= 44)
                prop(DOLPHIN, k, side * (w + 588 - t * 7), -169 + (1936 - t * t) / 3, 487, 560,
                     side > 0, WHITE);
        }
    }
    glBindTexture(0, 0);
}
