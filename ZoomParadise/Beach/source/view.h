// Fixed-point inverse camera rotations, matching the world modelview.
// Test whole objects before generating vertices or changing textures.
static struct {
    int sy, cy, sp, cp, st, ct, sr, cr, y, z, fr;
    int first, count;
    unsigned char hidden[32];
} view;

static int outside(V p, int radius) {
    int x = mul(view.cy, p.x) - mul(view.sy, p.z) - lane;
    int z = mul(view.sy, p.x) + mul(view.cy, p.z);
    int y = mul(view.cp, p.y) + mul(view.sp, z) - view.y;
    z = mul(view.cp, z) - mul(view.sp, p.y) - view.z;
    int depth = -mul(view.st, y) - mul(view.ct, z);
    // Guard band for rounding, plus a conservative bound on side-plane normals.
    radius += 64;
    if (depth + radius < 80)
        return 1;
    y = mul(view.ct, y) - mul(view.st, z);
    int u = mul(view.cr, x) - mul(view.sr, y);
    int v = mul(view.sr, x) + mul(view.cr, y);
    int margin = radius * 136;
    return abs(u) * 80 > depth * view.fr + margin ||
           abs(v) * 80 > depth * (view.fr * 3 / 4) + margin;
}

static void setView(int m, int yaw, int pitch, int tilt, int roll, int y, int z, int fr) {
    view.sy = sinLerp(yaw); view.cy = cosLerp(yaw);
    view.sp = sinLerp(pitch); view.cp = cosLerp(pitch);
    view.st = sinLerp(tilt); view.ct = cosLerp(tilt);
    view.sr = sinLerp(roll); view.cr = cosLerp(roll);
    view.y = y; view.z = z; view.fr = fr;
    // The loop folds back over itself. Cache one test per 8 m of road for
    // both surface passes, edges and overhead supports. Keep joins visible.
    view.first = (m - 16) & ~7;
    view.count = !pirate && m >= 2250 && m < 2600 ? NUM(view.hidden) : 0;
    for (int i = 0; i < view.count; i++) {
        int k = view.first + 8 * i;
        // Half-span <= 530, half-width 896, supports up to 722 high.
        view.hidden[i] = k >= 2352 && k + 8 < 2750 &&
                         outside(rel(path[k + 4].p, origin), 1700);
    }
}
static inline int hiddenRoad(int a, int b) {
    if (!view.count)
        return 0;
    int i = (a - view.first) >> 3;
    return (unsigned)i < (unsigned)view.count && b <= view.first + 8 * (i + 1) && view.hidden[i];
}
