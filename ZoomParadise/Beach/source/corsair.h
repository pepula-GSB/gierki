// T2 follows the same distance and checkpoint convention as T1.
static const char *portNames[] = {"SKULL HARBOR", "GUN DECK", "CROWS NEST", "SHARK BAY",
                                  "TREASURE KEY", "BROADSIDES", "BLACK FLAG"};
static const Pad portPads[] = {
    {32,0},{130,2},{244,-3},{336,1},{421,0},{533,-3},{654,3},{810,-2},{919,3},
    {1010,0},{1120,-2},{1210,2},{1315,-2},{1380,0},{1465,2},{1570,-2},{1705,3},
    {1810,-3},{1910,0},{2045,2},{2160,-2},{2300,0},{2440,2},{2580,-2},{2710,1},
    {2855,-3},{2980,3},{3120,0}};
static const Ramp portRamps[] = {
    {94,2,27},{291,-3,26},{475,1,29},{680,3,28},{872,-2,26},{1040,0,26},
    {1490,2,29},{1650,-2,28},{1780,3,27},{1960,0,28},{2120,2,27},{2260,-2,28},
    {2490,2,29},{2670,-2,26},{3020,3,29}};
static const Rail portRails[] = {
    {110,181,2,-4},{309,372,-3,4},{493,552,1,-4},{698,760,3,-4},
    {1508,1572,2,-4},{1668,1734,-2,4},{1978,2030,0,-3},{2508,2570,2,-4},
    {3038,3102,3,-5},{110,192,-1,4},{309,386,0,3},{698,771,0,-4},
    {1508,1580,-1,-4},{3038,3111,0,-5}};
static const Cargo portCargo[] = {
    {64,3},{64,5},{219,0},{219,-2},{269,4},{383,-5},{449,-5},{449,-3},
    {558,3},{558,5},{657,-4},{791,4},{858,3},{926,-4},{968,0},{968,2},
    {1080,-3},{1160,3},{1160,1},{1250,-2},{1344,3},{1460,-4},{1600,0},
    {1600,2},{1751,-4},{1840,0},{1840,2},{1883,-4},{1883,-2},{2076,3},
    {2184,0},{2184,2},{2320,-4},{2365,4},{2470,-3},{2590,4},{2730,1},
    {2730,-1},{2830,-3},{2950,0},{2950,2},{3000,-4},{3172,3},{3172,5}};
static void setCourse(int second) {
    pirate = second;
    for (int i = 0; i < NUM(pads); i++) pads[i] = pirate ? portPads[i] : beachPads[i];
    for (int i = 0; i < NUM(ramps); i++) ramps[i] = pirate ? portRamps[i] : beachRamps[i];
    for (int i = 0; i < NUM(rails); i++) rails[i] = pirate ? portRails[i] : beachRails[i];
    for (int i = 0; i < NUM(cargo); i++)
        cargo[i] = !pirate ? beachCargo[i] : i < NUM(portCargo) ? portCargo[i] : (Cargo){4000,0};
}
static int deck(int m) { return m < 1400 || m >= 2350; }
static int cannonPos[] = {71, 235, 395, 458, 586, 635, 799, 849, 945, 1020,
                          2388, 2455, 2610, 2660, 2770, 2820, 2895, 2960, 3140};
enum { HELIX = 1090, CREST = 1355, SHOT_TICKS = 24 };
static int gun, gunPhase, aimX, shotX, stun, gunSound;
static int gunSide(void) { return gun % 2 ? 1 : -1; }
static int muzzleX(void) { return gunSide() * (width(cannonPos[gun]) * M - 130); }
