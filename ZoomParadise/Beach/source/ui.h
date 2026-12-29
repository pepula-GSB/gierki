static unsigned short screen[192 * 256] __attribute__((aligned(4)));
static unsigned char hud[192 * 256] __attribute__((aligned(4)));
static int top;
enum { BLUE = 220, INK, ICE, ORANGE, YELLOW, SNOW, LIME, ROSE, AQUA, BROWN, SKY };
static const u16 colors[] = {C(1, 10, 26), NAVY, TEAL,         RED,         SUN,         WHITE,
                             GRASS,        PINK, C(0, 22, 25), C(17, 8, 2), C(9, 24, 31)};
static inline void dot(int x, int y, int c) {
    if ((unsigned)x >= 256 || (unsigned)y >= 192)
        return;
    if (top)
        hud[y * 256 + x] = c;
    else
        screen[y * 256 + x] = BIT(15) | colors[c - 220];
}
static void rect(int x, int y, int w, int h, int c) {
    for (int i = y; i < y + h; i++)
        for (int j = x; j < x + w; j++)
            dot(j, i, c);
}
static void bar(int x, int y, int w, int h, int c) {
    for (int k = 0; k < h; k++) {
        int l = x + (h - k) / 5;
        rect(l, y + k, w, 1, k == 0 ? SNOW : k == h - 1 ? INK : c);
    }
}
static void label(int x, int y, const char *s, int c, int scale) {
    for (; *s; s++, x += 8 * scale) {
        int ch = *s - 32;
        if (ch < 0 || ch >= 59)
            continue;
        const unsigned char *p = font + ch * 140;
        for (int j = 0; j < 14; j++)
            for (int i = 0; i < 10; i++)
                if (*p++) {
                    if (scale == 1)
                        dot(x + i, y + j, c);
                    else
                        rect(x + 2 * i, y + 2 * j, 2, 2, c);
                }
    }
}
static void center(int y, const char *s, int c, int scale) {
    int x = 127 - strlen(s) * 4 * scale;
    label(x + 1, y + 1, s, INK, scale);
    label(x, y, s, c, scale);
}
static int routeX(int m) { return 51 + sinLerp(m * 24) / 175 + sinLerp(m * 40) / 410; }
static int routeY(int m) { return 141 - m * 104 / 3200; }
static void pin(int d, int c) {
    if (d > END)
        d = END;
    int x = routeX(d / M), y = routeY(d / M);
    rect(x - 4, y - 4, 9, 9, INK);
    rect(x - 3, y - 3, 7, 7, SNOW);
    rect(x - 2, y - 2, 5, 5, c);
}
static void ui(void) {
    static int old = -1, previous = -12;
    if (old == state && clockTick >= previous && clockTick - previous < 5)
        return;
    previous = clockTick;
    old = state;
    for (int i = 0; i < 11; i++)
        BG_PALETTE[220 + i] = colors[i];
    char buf[64], tm[16];
    int cs = elapsed * 100 / 60;
    snprintf(tm, sizeof tm, "%02d:%02d.%02d", cs / 6000, cs / 100 % 60, cs % 100);
    top = 1;
    memset(hud, 0, sizeof hud);
    if (!state) {
        bar(13, 7, 226, 32, BLUE);
        center(8, "ZOOM PARADISE", YELLOW, 2);
        bar(46, 156, 160, 20, INK);
        center(159, "A  START RACE", SNOW, 1);
    } else if (state == 3 || state == 4) {
        bar(26, 42, 197, 97, BLUE);
        center(47, state == 4 ? "FINISH" : "PAUSED", YELLOW, 2);
        if (state == 4) {
            snprintf(buf, sizeof buf, "%d/4   %s", rank, tm);
            center(79, buf, SNOW, 1);
            center(96,
                   cs <= 12000   ? "PLATINUM"
                   : cs <= 13500 ? "GOLD"
                   : cs <= 16000 ? "SILVER"
                   : cs <= 19000 ? "BRONZE"
                                 : "KEEP TRAINING",
                   YELLOW, 1);
            center(115, "A  PLAY AGAIN", SNOW, 1);
        } else {
            center(81, "START  RESUME", SNOW, 1);
            center(105, "SELECT  QUIT", ICE, 1);
        }
    } else {
        bar(1, 3, 44, 19, ORANGE);
        snprintf(buf, sizeof buf, "%d/4", rank);
        label(10, 5, buf, SNOW, 1);
        bar(173, 3, 76, 19, INK);
        label(179, 5, tm, SNOW, 1);
        bar(1, 170, 57, 18, INK);
        rect(10, 175, 8, 10, YELLOW);
        rect(12, 172, 4, 4, LIME);
        snprintf(buf, sizeof buf, "X%03d", score);
        label(21, 172, buf, SNOW, 1);
        bar(180, 170, 70, 18, BLUE);
        snprintf(buf, sizeof buf, "%3d KM/H", velocity * 27 / 16);
        label(184, 172, buf, YELLOW, 1);
        if (flash)
            for (int i = 0; i < 5; i++) {
                int x = 128 + (sinLerp(i * 6554) * (20 + 13 - flash) >> 12),
                    y = 112 + (cosLerp(i * 6554) * 19 >> 12) - 16 + flash;
                rect(x - 2, y, 5, 1, YELLOW);
                rect(x, y - 2, 1, 5, SNOW);
            }
        if (state == 1) {
            snprintf(buf, sizeof buf, "%d", 1 + (timer - 1) / 60);
            center(64, buf, YELLOW, 2);
        } else if (elapsed < 35)
            center(46, "GO", YELLOW, 2);
        else if (noticeTTL)
            center(23, msg[notice], YELLOW, 1);
    }
    top = 0;
    for (int y = 0; y < 192; y++) {
        u16 col = BIT(15) | C(0, 6 + y / 18, 19 + y / 17);
        u32 fill = col | (col << 16);
        for (int x = 0; x < 128; x++)
            ((u32 *)screen)[128 * y + x] = fill;
    }
    bar(3, 3, 245, 21, INK);
    bar(3, 3, 33, 21, ORANGE);
    label(12, 6, "01", SNOW, 1);
    label(46, 6, "PARADISE BEACH", SNOW, 1);
    snprintf(buf, sizeof buf, "%d M", 3200 - pos / M);
    label(189, 6, buf, ICE, 1);
    rect(5, 28, 95, 122, INK);
    rect(7, 30, 91, 118, AQUA);
    for (int j = 0; j < 3; j++)
        for (int y = 0; y <= 104; y++) {
            int x = routeX(y * 3200 / 104), w = j == 0 ? 14 : j == 1 ? 4 : 2;
            rect(x - w, 141 - y, w * 2 + 1, 2, j == 0 ? LIME : j == 1 ? INK : SNOW);
        }
    for (int j = 0; j < 4; j++)
        rect(routeX(cps[j]) - 3, routeY(cps[j]), 7, 2, YELLOW);
    for (int k = 0; k < 8; k++)
        rect(routeX(3200) - 5 + (k % 4) * 3, 31 + 3 * (k / 4), 3, 3, (k + k / 4) % 2 ? INK : SNOW);
    pin(ai[0], LIME);
    pin(ai[1], ROSE);
    pin(ai[2], BROWN);
    pin(pos, ORANGE);
    if (state == 0 || state == 3) {
        label(107, 31, "T1   3200 M", YELLOW, 1);
        const char *help[] = {"A RUN   B JUMP", "Y BOOST X SLIDE", "L DRIFT R TRICK", "PAD STEER",
                              "START PAUSE"};
        for (int i = 0; i < 5; i++)
            label(106, 51 + i * 19, help[i], SNOW, 1);
    } else {
        int d[4] = {ai[0], ai[1], ai[2], pos};
        const char *racers[] = {"COOLEON", "SQUIRRY", "CHIMPS", "PINGUINI"};
        for (int i = 0; i < 4; i++) {
            int k = 0;
            for (int j = 1; j < 4; j++)
                if (d[j] > d[k])
                    k = j;
            bar(105, 29 + i * 23, 140, 21, k == 3 ? ORANGE : INK);
            snprintf(buf, sizeof buf, "%d  %s", i + 1, racers[k]);
            label(115, 32 + 23 * i, buf, SNOW, 1);
            d[k] = -1;
        }
        label(106, 121, names[section], YELLOW, 1);
        snprintf(buf, sizeof buf, "CP %d/4  GEM %d/3", checkpoint, crystals);
        label(106, 136, buf, ICE, 1);
    }
    bar(4, 156, 241, 28, INK);
    label(11, 162, "BOOST", YELLOW, 1);
    for (int i = 0; i < 20; i++)
        bar(58 + i * 9, 161, 8, 18, energy >= i * 50 + 25 ? (i < 15 ? YELLOW : ORANGE) : BLUE);
    DC_FlushRange(hud, sizeof hud);
    DC_FlushRange(screen, sizeof screen);
    dmaCopy(hud, BG_BMP_RAM(8), sizeof hud);
    dmaCopy(screen, BG_BMP_RAM_SUB(0), sizeof screen);
}
