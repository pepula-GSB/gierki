static int pirate;
enum { PIER_END = 1400, PIER_KICK = 15, SPRAY_TIME = 24 };
#define PIER_DROP ((pirate ? 18 : 3) * M)
static const int ends[] = {400, 950, 1400, 1850, 2350, 2750, 3200};
static const char *names[] = {"RESORT AVENUE", "COCONUT BEACH", "PALM PIER",    "DOLPHIN LAGOON",
                              "SUNSET CLIFFS", "PARADISE LOOP", "MARINA SPRINT"};
static const int starts[] = {594, 1096, 2112}, exits[] = {710, 1250, 2240};
static const int gates[] = {-1, 1, -1};
// Coordinates in metres along and across the road. Strip ends at the lip.
typedef struct {
    int m, x;
} Pad;
typedef struct {
    int m, x, launch;
} Ramp;
typedef struct {
    int begin, end, x, offset;
} Rail;
#define NUM(a) ((int)(sizeof(a) / sizeof((a)[0])))
static const Pad beachPads[] = {{23, 0},    {162, -3},  {268, 2},  {365, 0},  {450, 4},   {540, -5},
                           {747, 0},   {808, 3},   {903, -2}, {994, 0},  {1138, -2}, {1258, 0},
                           {1350, -1}, {1450, -4}, {1555, 0}, {1720, 2}, {1880, 0},  {2010, 3},
                           {2060, -2}, {2264, 1},  {2360, 0}, {2400, 0}, {2440, 0},  {2600, 0},
                           {2778, -3}, {2920, 2},  {3030, 0}, {3140, 0}};
static Pad pads[NUM(beachPads)];
static const Ramp beachRamps[] = {{76, 0, 28},   {301, 2, 34},   {483, 4, 30},  {780, 0, 33},
                             {914, -3, 26}, {1060, 2, 29},  {1288, 0, 34}, {1480, -4, 30},
                             {1590, 0, 33}, {1786, 2, 31},  {1940, 0, 28}, {2280, 1, 29},
                             {2650, 0, 43}, {2820, -3, 29}, {3056, 0, 32}};
static Ramp ramps[NUM(beachRamps)];
static const Rail beachRails[] = {{90, 140, 0, -3},    {499, 562, 4, 2},    {798, 865, 0, 4},
                             {1075, 1228, 2, 1},  {1495, 1565, -4, 4}, {1955, 2020, 0, 3},
                             {2670, 2740, 0, -3}, {2835, 2910, -3, 4}, {3071, 3128, 0, 0},
                             {90, 158, 4, -2},    {798, 878, -4, 2},   {1075, 1206, -2, -1},
                             {1495, 1570, 2, 2},  {2835, 2934, 3, 3}};
static Rail rails[NUM(beachRails)];
static const int cps[] = {400, 950, 1850, 2750};
typedef struct {
    int m, x, type, taken;
} Fruit;
static Fruit fruit[COUNT];
static int width(int m) {
    if (pirate) return m < 400 ? 8 : m < 950 ? 7 : m < 1400 ? 5 : m < 1850 ? 9 : 7;
    if (m < 400)
        return 10;
    if (m < 950)
        return 12;
    if (m < 1400)
        return 5;
    if (m < 1850)
        return 9;
    if (m < 2350)
        return 6;
    if (m < 2750)
        return 7;
    return 10;
}
// Fixed rows in metres. Only the crates actually touched break.
typedef struct {
    int m, x;
} Cargo;
static const Cargo beachCargo[] = {
    {48, -5},   {48, -7},   {48, 5},    {192, -3},  {192, -5},  {192, 4},   {252, -8},  {252, -6},
    {252, 5},   {343, 6},   {343, 8},   {431, 0},   {431, -2},  {431, -4},  {468, -6},  {468, -4},
    {575, 2},   {575, 4},   {638, 5},   {638, 7},   {725, -6},  {725, -8},  {754, 5},   {754, 7},
    {885, 0},   {885, 2},   {885, 4},   {937, -7},  {978, -3},  {978, -1},  {1030, 3},  {1030, 1},
    {1246, 0},  {1246, -2}, {1359, 2},  {1359, 4},  {1430, -4}, {1430, -2}, {1578, 4},  {1578, 2},
    {1684, 0},  {1684, -2}, {1684, -4}, {1753, 5},  {1753, 3},  {1830, -5}, {1830, -3}, {1900, 2},
    {1900, 4},  {2050, 0},  {2050, -3}, {2148, -5}, {2148, -3}, {2253, -4}, {2253, -2}, {2328, 2},
    {2328, 4},  {2386, -5}, {2386, -3}, {2622, 3},  {2622, 5},  {2762, -1}, {2762, 1},  {2762, 3},
    {2800, 6},  {2800, 8},  {2955, 0},  {2955, -2}, {2955, -4}, {2998, 4},  {2998, 6},  {3166, -6},
    {3166, -4}, {3166, 4},  {3166, 6}};
static Cargo cargo[NUM(beachCargo)];

static const int exitLane[] = {-3, 0, 3};
static const int shortcutSpeed[] = {73, 0, 56};
static const int medalLimits[] = {16000, 14500, 13400, 12500};
static const char *medalNames[] = {"KEEP TRAINING", "BRONZE", "SILVER", "GOLD", "PLATINUM"};
static int medalFor(int ticks) {
    int n = 0;
    while (n < NUM(medalLimits) && ticks * 100 / 60 <= medalLimits[n])
        n++;
    return n;
}

#include "corsair.h"
