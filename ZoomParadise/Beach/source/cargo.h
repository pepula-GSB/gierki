// Fixed rows in metres. Only the crates actually touched break.
typedef struct {
    int m, x;
} Cargo;
static const Cargo cargo[] = {
    {48, -5},   {48, -7},   {48, 5},    {192, -3},  {192, -5},  {192, 4},   {252, 0},   {252, 2},
    {252, 4},   {343, -4},  {343, -2},  {431, 0},   {431, -2},  {431, -4},  {468, -6},  {468, -4},
    {575, 2},   {575, 4},   {638, -1},  {638, 1},   {725, -6},  {725, -4},  {754, 5},   {754, 7},
    {885, 0},   {885, 2},   {885, 4},   {937, -7},  {978, -3},  {978, -1},  {1030, 3},  {1030, 1},
    {1246, 0},  {1246, -2}, {1359, 2},  {1359, 4},  {1430, -4}, {1430, -2}, {1578, 4},  {1578, 2},
    {1684, 0},  {1684, -2}, {1684, -4}, {1753, 5},  {1753, 3},  {1830, -5}, {1830, -3}, {1900, 2},
    {1900, 4},  {2050, -1}, {2050, 1},  {2148, 3},  {2148, 1},  {2253, -3}, {2253, -1}, {2328, 2},
    {2328, 4},  {2386, -5}, {2386, -3}, {2622, 3},  {2622, 5},  {2762, -1}, {2762, 1},  {2762, 3},
    {2800, 5},  {2800, 7},  {2955, 0},  {2955, -2}, {2955, -4}, {2998, 4},  {2998, 6},  {3166, -6},
    {3166, -4}, {3166, 4},  {3166, 6}};
static unsigned char smashed[NUM(cargo)];
static int crash, hitSide, breaks;
static void resetCargo(void) {
    crash = breaks = hitSide = 0;
    for (int i = 0; i < NUM(cargo); i++)
        smashed[i] = 0;
}
static void collideCargo(int old) {
    if (crash)
        crash--;
    if (air > 208 || rail || cut)
        return;
    int hit = 0;
    for (int i = 0; i < NUM(cargo); i++) {
        int z = cargo[i].m * M;
        if (z > pos + 158)
            break;
        int dx = lane - cargo[i].x * M;
        if (smashed[i] || old > z + 145 || abs(dx) > 148)
            continue;
        smashed[i] = 1;
        breaks++;
        hitSide = dx < 0 ? -1 : 1;
        hit = 1;
    }
    if (hit) {
        crash = 34;
        chain = burst = kickFX = drift = boost = 0;
        velocity = velocity * 2 / 7;
        tell(20, 34);
    }
}
