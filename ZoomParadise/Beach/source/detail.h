// Small repeating textures for the race surface, generated once at boot.
static int tile[7];
static u16 pixels[64 * 64] __attribute__((aligned(4)));
static void makeTiles(void) {
    unsigned seed = 163;
    for (int k = 0; k < 7; k++) {
        glGenTextures(1, &tile[k]);
        glBindTexture(0, tile[k]);
        for (int y = 0; y < 64; y++)
            for (int x = 0; x < 64; x++) {
                seed = seed * 1664525u + 1013904223u;
                int t = (seed >> 30), a = y % 8, b = x % 16, q = (x + sinLerp(y * 1024) / 455) & 31;
                int c = C(29 + t / 2, 25 + t / 2, 20 + t / 2);
                switch (k) {
                case 0:
                    if (x == 0 || y == 0)
                        c = C(22, 18, 14);
                    else if (x == 1 || y == 1)
                        c = WHITE;
                    break;
                case 1:;
                    int ripple = sinLerp(y * 1024 + sinLerp(x * 512) / 2) / 2500;
                    c = C(31, 25 + t / 2 + ripple, 14 + t / 2 + ripple);
                    if ((seed >> 26) == 0)
                        c = C(27, 18, 8);
                    else if ((y + q / 4) % 24 == 3)
                        c = C(31, 28, 18);
                    break;
                case 2:
                    c = C(24 + t, 14 + t, 6 + t);
                    if (a == 0)
                        c = C(15, 8, 4);
                    else if (a == 1)
                        c = C(31, 22, 12);
                    else if ((x == 2 || x == 61) && a == 4)
                        c = NAVY;
                    break;
                case 3:
                    c = C(4 + t, 25 + t, 29);
                    if ((y + sinLerp(x * 1024) / 1024) % 19 == 0 && b < 11)
                        c = C(19, 31, 31);
                    break;
                case 4:
                    c = C(20 + t, 16 + t, 11 + t);
                    if (!a || !((x + (y / 8 % 2) * 8) % 16))
                        c = C(16, 14, 9);
                    break;
                case 5:
                    c = C(25, 28, 31);
                    if (x == 0 || y == 0)
                        c = C(14, 19, 25);
                    else if (b == 8)
                        c = C(23, 26, 30);
                    break;
                default:
                    c = C(18 + t, 20 + t, 23 + t);
                    if (!b && !a)
                        c = WHITE;
                }
                pixels[y * 64 + x] = c | BIT(15);
            }
        // Every road pattern uses under 16 colours. Pack two pixels per byte
        // in place, freeing 42 KiB of bank A for the landmark textures.
        u16 pal[16] __attribute__((aligned(4))) = {0};
        unsigned used = 0;
        u8 *indices = (u8 *)pixels;
        for (int i = 0; i < 4096; i++) {
            unsigned index = 0;
            while (index < used && pal[index] != pixels[i])
                index++;
            if (index == used) {
                if (used == 16)
                    index = 0;
                else
                    pal[used++] = pixels[i];
            }
            if (i & 1)
                indices[i / 2] |= index << 4;
            else
                indices[i / 2] = index;
        }
        DC_FlushRange(indices, 2048);
        DC_FlushRange(pal, sizeof pal);
        glTexImage2D(0, 0, GL_RGB16, TEXTURE_SIZE_64, TEXTURE_SIZE_64, 0,
                     GL_TEXTURE_WRAP_S | GL_TEXTURE_WRAP_T, indices);
        glColorTableEXT(0, 0, 16, 0, 0, pal);
    }
}
static int surface(int lo, int m) {
    int last = -1;
    int k = lo;
    for (; k < m + 100;) {
        int step = k >= 2464 && k < 2584 ? 2 : 4, n = k + step;
        if (hiddenRoad(k, n)) {
            k = n;
            continue;
        }
        int w = width(k) * M, b = width(n) * M, kind = 0;
        while (kind < 6 && k >= ends[kind])
            kind++;
        if (kind != last) {
            if (last != -1)
                glEnd();
            glBindTexture(0, tile[kind]);
            glBegin(GL_QUADS);
            last = kind;
        }
        if (k < 1296 || k >= 1304) {
            glColor(WHITE);
            glTexCoord2t16(-w, 0);
            pt(place(k, -w, 0));
            glTexCoord2t16(w, 0);
            pt(place(k, w, 0));
            glTexCoord2t16(b, 1024);
            pt(place(n, b, 0));
            glTexCoord2t16(-b, 1024);
            pt(place(n, -b, 0));
        }
        k = n;
    }
    if (last != -1)
        glEnd();
    glBindTexture(0, 0);
    return k;
}
static void jewel(V v, int w, int h, int d, int col) {
    V t = add(v, 0, h, 0), b = add(v, 0, -h, 0), a = add(v, -w, 0, 0), z = add(v, 0, 0, d),
      r = add(v, w, 0, 0), l = add(v, 0, 0, -d);
    int shade = (col >> 1) & C(15, 15, 15);
    quad(col, a, z, r, t);
    quad(shade, a, b, r, z);
    quad(col, t, r, l, a);
    quad(shade, b, a, l, r);
}
static void oval(V v, int w, int h, int d, int c) {
    V a[6], b[6], u[6], l[6];
    for (int i = 0; i < 6; i++) {
        int x = mul(w, cosLerp(5461 * i)), z = mul(d, sinLerp(5461 * i));
        a[i] = add(v, x, -h / 3, z);
        b[i] = add(v, x, h / 3, z);
        u[i] = add(v, x / 2, h, z / 2);
        l[i] = add(v, x / 2, -h, z / 2);
    }
    for (int i = 0; i < 6; i++) {
        int j = (i + 1) % 6;
        int shade = (c >> 1) & C(15, 15, 15);
        quad(c, a[i], a[j], b[j], b[i]);
        quad(c, b[i], b[j], u[j], u[i]);
        quad(shade, a[i], a[j], l[j], l[i]);
    }
    quad(c, u[0], u[1], u[2], u[3]);
    quad(c, u[0], u[3], u[4], u[5]);
}
static void extras(int m) {
    if (m < 245 || (m >= 1370 && m < 1810) || m > 2950) {
        int dist = clockTick % 740;
        V a = place(m + 38, (dist - 370) * 18, 1320 + sinLerp(clockTick * 67) / 9);
        oval(a, 510, 96, 98, SUN);
        panel(RED, add(a, -378, 56, 0), 42, 156);
        box(add(a, 0, 3, 0), 99, 20, 605, SUN);
        panel(OCEAN, add(a, 127, 7, 100), 89, 82);
        panel(WHITE, add(a, -1170, 0, 0), 512, 193);
        panel(RED, add(a, -1170, 53, 20), 490, 87);
    }
    if (m > 1300 && m < 1400) {
        int wave = clockTick % 135;
        V a = place(m + 25, 1800 - 19 * wave, 78 + wave * (135 - wave) / 7);
        oval(a, 190, 66, 79, C(9, 14, 23));
        jewel(add(a, 153, 22, 0), 73, 58, 98, OCEAN);
        jewel(add(a, 0, 66, 0), 47, 67, 26, OCEAN);
    }
    if (m > 105 && m < 220) {
        V v = place(194, -1630, 10);
        box(v, 350, 112, 350, WHITE);
        box(add(v, 0, 115, 0), 325, 34, 325, TEAL);
        for (int i = -2; i <= 2; i++)
            panel(i % 2 ? TEAL : WHITE, add(v, i * 60, 147, 0), 25,
                  575 - abs(i) * 147 + sinLerp(clockTick * 453) / 40);
    }
    if (m >= 1860 && m < 2135) {
        for (int k = 2088; k < 2116; k += 4)
            if (k < m + 84) {
                V v = place(k, -814, 0);
                quad(k % 8 ? OCEAN : TEAL, v, place(k + 4, -814, 0), place(k + 4, -924, 1710),
                     place(k, -924, 1710));
                int y = (2000 - clockTick * 13 + k * 75) & 1023;
                panel(WHITE, add(v, 41, y, 0), 32, 181);
            }
    }
    for (int i = 0; i < 3; i++) {
        int k = starts[i];
        if (i == 1 || k < m || k > m + 70)
            continue;
        int x = gates[i] * width(k) * M * 3 / 4;
        for (int j = 0; j < 3; j++) {
            V a = place(k - 4 - j * 6, x, 176);
            panel(PINK, a, 93, 94);
            quad(WHITE, add(a, -52, 25, 7), add(a, 52, 25, 7), add(a, 0, 85, 7), add(a, 0, 85, 7));
        }
    }
}
