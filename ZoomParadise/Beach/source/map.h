// Lower-screen map, painted once at boot from the same samples as the 3D road.
// A new course only needs new path data. Pins and the drawn line share mapPoint.
enum { MAP_W = 91, MAP_H = 118, MAP_EDGE = 11, MAP_STEP = 16 };
static u16 mapImage[MAP_W * MAP_H] __attribute__((aligned(4)));
static struct {
    int s, c, x, y, scale;
} mapView;
static void mapTurn(int m, int *u, int *v) {
    int x = path[m].p.x >> 4, z = path[m].p.z >> 4;
    *u = (x * mapView.c - z * mapView.s) >> 12;
    *v = (x * mapView.s + z * mapView.c) >> 12;
}
static void mapPoint(int m, int *x, int *y) {
    int u, v;
    mapTurn(CLAMP(m, 0, END / M), &u, &v);
    *x = mapView.x + (int)((int64_t)u * mapView.scale >> 16);
    *y = mapView.y + (int)((int64_t)v * mapView.scale >> 16);
}
// Try whole turns in small steps. Keep the start low, and use the largest fit.
static void mapFit(void) {
    int best = 0, turn = 0;
    for (int pass = 0; pass < 2; pass++)
        for (int a = pass ? turn : 0; a < 32768; a += 256) {
            int x0 = 1 << 30, x1 = -x0, y0 = x0, y1 = x1, u, v, start;
            mapView.s = sinLerp(a);
            mapView.c = cosLerp(a);
            mapTurn(0, &u, &start);
            for (int m = 0; m <= END / M; m += MAP_STEP) {
                mapTurn(m, &u, &v);
                if (u < x0) x0 = u;
                if (u > x1) x1 = u;
                if (v < y0) y0 = v;
                if (v > y1) y1 = v;
            }
            int sx = ((MAP_W - 2 * MAP_EDGE) << 16) / (x1 - x0 + 1);
            int sy = ((MAP_H - 2 * MAP_EDGE) << 16) / (y1 - y0 + 1);
            int fit = sx < sy ? sx : sy;
            if (pass) {
                mapView.scale = fit;
                mapView.x = MAP_W / 2 - (int)((int64_t)(x0 + x1) * fit >> 17);
                mapView.y = MAP_H / 2 - (int)((int64_t)(y0 + y1) * fit >> 17);
                return;
            }
            if (fit > best && start > (y0 + 3 * y1) / 4) {
                best = fit;
                turn = a;
            }
        }
}
static void mapDot(int x, int y, int r, int c) {
    for (int j = -r; j <= r; j++)
        for (int i = -r; i <= r; i++)
            if (i * i + j * j <= r * r + (r > 1) && x + i >= 0 && x + i < MAP_W && y + j >= 0 &&
                y + j < MAP_H)
                mapImage[(y + j) * MAP_W + x + i] = c | BIT(15);
}
// Distance from the road to the shore, in pixels. Negative means water beside it.
static int landGap(int m) {
    if (pirate) return deck(m) ? 9 : m < 1850 ? 12 : 0;
    return m < 950 ? 0 : m < 1400 ? 9 : m < 1850 ? 12 : m < 2350 ? 0 : m < 2470 ? 5 : m < 2750 ? 7 : 0;
}
static void mapTerrain(void) {
    enum { N = END / M / MAP_STEP + 1 };
    static s16 px[N], py[N];
    for (int i = 0; i < N; i++) {
        int x, y;
        mapPoint(i * MAP_STEP, &x, &y);
        px[i] = x;
        py[i] = y;
    }
    unsigned seed = 4711;
    for (int y = 0; y < MAP_H; y++)
        for (int x = 0; x < MAP_W; x++) {
            int near = 1 << 30, at = 0;
            for (int i = 0; i < N; i++) {
                int dx = x - px[i], dy = y - py[i], d = dx * dx + dy * dy;
                if (d < near) {
                    near = d;
                    at = i;
                }
            }
            int p = at > 2 ? at - 3 : 0, q = at < N - 3 ? at + 3 : N - 1;
            int right = (px[q] - px[p]) * (y - py[at]) - (py[q] - py[p]) * (x - px[at]);
            int d = sqrt32(near), m = at * MAP_STEP;
            seed = seed * 1664525u + 1013904223u;
            int t = seed >> 30, wave = sinLerp((x * 5 + y * 3) * 1024) / 2400;
            int shore = right > 0 ? 5 + wave - d : d - landGap(m) - wave;
            if (right > 0 && landGap(m))
                shore = -d;
            // The loop and marina stand on a cape, with open sea behind them.
            if (m >= 2350 && right <= 0 && shore > 15 + wave - d)
                shore = 15 + wave - d;
            int c;
            if (shore < 0)
                c = shore > -3 ? C(16, 30, 30)
                    : shore > -7 ? C(2, 25 + t / 2, 28)
                    : (y * 2 + x + sinLerp(x * 2048) / 2000) % 13 == 0 ? C(4, 23, 29)
                                                                     : C(0, 17 + t / 2, 25 + t / 2);
            else if (right > 0 || shore < 4)
                c = C(30, 25 + t / 2, 15 + t);
            else if (m >= 1850 && m < 2350 && d < 14)
                c = (x + y * 2) % 5 == 0 ? C(12, 9, 7) : C(19 + t, 15 + t, 11 + t);
            else
                c = sinLerp(x * 900 + y * 500) + sinLerp(y * 1300 - x * 300) > 1200 ? C(9, 23, 4)
                                                                                : C(6, 20, 4);
            mapImage[y * MAP_W + x] = c | BIT(15);
        }
}
static void buildMap(void) {
    static const int surfaces[] = {WHITE, C(31, 28, 17), C(27, 17, 8), C(14, 31, 31),
                                   C(24, 21, 17), RED, WHITE};
    int x, y;
    mapFit();
    mapTerrain();
    for (int pass = 0; pass < 2; pass++)
        for (int m = 0, s = 0; m <= END / M; m += 4) {
            while (s < 6 && m >= ends[s])
                s++;
            mapPoint(m, &x, &y);
            mapDot(x, y, 2 - pass, pass ? (pirate && deck(m) ? SUN : surfaces[s]) : NAVY);
        }
    // Palm crowns on dry ground, clear of the road and the beach.
    for (int y = 5; y < MAP_H - 5; y += 9)
        for (int x = 5 + y % 2 * 5; x < MAP_W - 5; x += 11) {
            int a = x + (y * 7 + x * 3) % 5 - 2, b = y + (x * 5 + y) % 5 - 2, clear = 1;
            for (int j = -3; j <= 3 && clear; j++)
                for (int i = -3; i <= 3; i++) {
                    int c = mapImage[(b + j) * MAP_W + a + i] & 32767;
                    clear &= c == C(9, 23, 4) || c == C(6, 20, 4);
                }
            if (clear) {
                mapDot(a, b + 1, 1, C(2, 12, 4));
                mapDot(a, b, 1, C(3, 16, 3));
                mapDot(a, b, 0, C(16, 28, 6));
            }
        }
    // Landmarks: shortcuts, loop, checkpoints, start and chequered finish.
    for (int i = 0; i < 3; i++)
        if (!pirate && i != 1) {
            mapPoint(starts[i], &x, &y);
            mapDot(x, y, 1, PINK);
        }
    mapPoint(pirate ? 1250 : 2525, &x, &y);
    mapDot(x, y, 5, NAVY);
    mapDot(x, y, 4, RED);
    mapDot(x, y, 2, WHITE);
    for (int i = 0; i < NUM(cps); i++) {
        mapPoint(cps[i], &x, &y);
        mapDot(x, y, 2, NAVY);
        mapDot(x, y, 1, SUN);
    }
    mapPoint(0, &x, &y);
    mapDot(x, y, 4, WHITE);
    mapDot(x, y, 3, OCEAN);
    mapPoint(END / M, &x, &y);
    for (int j = -5; j < 5; j++)
        for (int i = -5; i < 5; i++)
            if (x + i >= 0 && x + i < MAP_W && y + j >= 0 && y + j < MAP_H)
                mapImage[(y + j) * MAP_W + x + i] =
                    BIT(15) | (i == -5 || j == -5 || i == 4 || j == 4 ? NAVY
                               : ((i + 5) / 2 + (j + 5) / 2) % 2      ? NAVY
                                                                      : WHITE);
}
