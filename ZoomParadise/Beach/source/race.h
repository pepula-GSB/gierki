// Fixed-point race simulation. Distances are in 1/128 m, speed in units per tick.
#define M 128
#define END (3200 * M)
#define BASE_FRUIT 159
#define COUNT (BASE_FRUIT + 5 * 3)
#define CLAMP(x, a, b) ((x) < (a) ? (a) : ((x) > (b) ? (b) : (x)))
static int pos, lane, velocity, steer, air, vy, energy, elapsed, rank, score, crystals, gold, chain,
    drift, boost, burning, stunt, flash;
static int ai[3], botX[3], cut, rail, clockTick, notice, noticeTTL, section, checkpoint, slow,
    burst, surf;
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
static const Pad pads[] = {{23, 0},    {162, -3},  {268, 2},  {365, 0},  {450, 4},   {540, -5},
                           {747, 0},   {808, 3},   {903, -2}, {994, 0},  {1138, -2}, {1258, 0},
                           {1350, -1}, {1450, -4}, {1555, 0}, {1720, 2}, {1880, 0},  {2010, 3},
                           {2060, -2}, {2264, 1},  {2360, 0}, {2400, 0}, {2440, 0},  {2600, 0},
                           {2778, -3}, {2920, 2},  {3030, 0}, {3140, 0}};
static const Ramp ramps[] = {{76, 0, 28},   {301, 2, 34},   {483, 4, 30},  {780, 0, 33},
                             {914, -3, 26}, {1060, 2, 29},  {1288, 0, 34}, {1480, -4, 30},
                             {1590, 0, 33}, {1786, 2, 31},  {1940, 0, 28}, {2280, 1, 29},
                             {2650, 0, 43}, {2820, -3, 29}, {3056, 0, 32}};
static const Rail rails[] = {{90, 140, 0, -3},    {499, 562, 4, 2},    {798, 865, 0, 4},
                             {1075, 1228, 2, 1},  {1495, 1565, -4, 4}, {1955, 2020, 0, 3},
                             {2670, 2740, 0, -3}, {2835, 2910, -3, 4}, {3071, 3128, 0, 0},
                             {90, 158, 4, -2},    {798, 878, -4, 2},   {1075, 1206, -2, -1},
                             {1495, 1570, 2, 2},  {2835, 2934, 3, 3}};
enum { ALT_RAIL = 9, HOP = 24 };
enum { DRIFT_READY = 21 };
static int destination, hopAge, fromX, fromY;
static int lockout, kickFX, railHits, launches, rampY, runPhase, drive, leapTicks;
static int railX(int i, int at) {
    const Rail *r = &rails[i];
    int u = CLAMP(at - r->begin * M, 0, (r->end - r->begin) * M);
    return r->x * M + r->offset * u * u / ((r->end - r->begin) * M) / (r->end - r->begin);
}
static int railY(int i, int at) {
    const Rail *r = &rails[i];
    return (i >= ALT_RAIL ? 212 : 132) +
           sinLerp((at - r->begin * M) * 128 / (r->end - r->begin)) / 56;
}
// Rails sharing a start form a pair. Leave room for all 24 airborne ticks.
static int otherRail(int current, int dir) {
    if (!current || !dir)
        return 0;
    for (int j = 0; j < NUM(rails); j++) {
        if (j == current - 1 || rails[j].begin != rails[current - 1].begin)
            continue;
        if (pos + HOP * 94 >= rails[j].end * M)
            continue;
        if ((railX(j, pos) - lane) * dir > 0)
            return j + 1;
    }
    return 0;
}
static void impulse(int speed, int duration) {
    if (velocity < speed)
        velocity = speed;
    if (burst < duration)
        burst = duration;
    kickFX = 20;
}
static const int cps[] = {400, 950, 1850, 2750};
static const char *msg[] = {"",         "CHECKPOINT", "BAR DASH",   "RAIL GRIND", "HIDDEN TUNNEL",
                            "GOLD +25", "CRYSTAL",    "PERFECT",    "FINAL RUSH", "BOOST PAD",
                            "SPLASH",   "TRICK",      "10 COMBO",   "SLIDE",      "LOOP 360",
                            "WET SAND", "TAKE OFF",   "RAIL BOOST", "KICK OFF",   "CLEAN EXIT",
                            "CRASH!",   "DRIFT BOOST"};
typedef struct {
    int m, x, type, taken;
} Fruit;
static Fruit fruit[COUNT];
static int width(int m) {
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
static void populate(void) {
    const int qty[] = {15, 30, 25, 20, 25, 20, 15};
    int n = 0;
    for (int s = 0; s < 7; s++) {
        int from = s ? ends[s - 1] : 0;
        for (int j = 0; j < qty[s]; j++) {
            int m = from + 30 + (ends[s] - from - 60) * (j / 5) / (qty[s] / 5 - 1) + 6 * (j % 5);
            int x = (j / 5 + s) % 3 - 1;
            if (s == 0 && j < 5)
                x = 0;
            fruit[n++] = (Fruit){m, x * width(m) * M / 3, 0, 0};
        }
    }
    int specials[] = {518, 1006, 1320, 1650, 1932, 2706, 655, 1700, 2180};
    for (int j = 0; j < 9; j++) {
        int d = specials[j], x = (j % 2 ? 1 : -1) * width(d) * M * 2 / 3;
        if (j == 6 || j == 8)
            x = -width(d) * M * 3 / 4;
        fruit[n++] = (Fruit){d, x, j < 6 ? 1 : 2, 0};
    }
    for (int j = ALT_RAIL; j < NUM(rails); j++) {
        for (int i = 0; i < 3; i++) {
            int d = rails[j].end - 19 + i * 7;
            fruit[n++] = (Fruit){d, railX(j, d * M), 0, 0};
        }
    }
}
static void tell(int id, int duration) {
    notice = id;
    noticeTTL = duration;
}
static int crossing(int old, int m) { return old < m * M && pos >= m * M; }
static void power(int k) { energy = CLAMP(energy + k, 0, 1000); }
#include "cargo.h"
#include "bots.h"
static int gridX(int i) {
    const int grid[] = {-489, -212, 380};
    return grid[i];
}
static void startRace(void) {
    resetCargo();
    destination = hopAge = fromX = fromY = 0;
    pos = lane = velocity = steer = air = vy = elapsed = score = crystals = gold = chain = drift =
        boost = burning = stunt = flash = 0;
    cut = rail = notice = noticeTTL = section = checkpoint = slow = burst = surf = 0;
    lockout = kickFX = railHits = launches = rampY = runPhase = drive = leapTicks = 0;
    energy = 300;
    rank = 4;
    populate();
    for (int i = 0; i < 3; i++) {
        ai[i] = (3 - i) * M;
        botX[i] = gridX(i);
        bots[i] = (Bot){0};
    }
}
// Each branch is lane-locked only inside its entrance and exit.
static void advance(int keys, int press) {
    int old = pos, m = pos / M, w = width(m) * M;
    elapsed++;
    if (flash)
        flash--;
    if (noticeTTL)
        noticeTTL--;
    if (slow)
        slow--;
    if (burst)
        burst--;
    int loop = m >= 2470 && m < 2580;
    int dir = !!(keys & KEY_RIGHT) - !!(keys & KEY_LEFT);
    if (lockout)
        lockout--;
    if (kickFX)
        kickFX--;
    if (rail && (press & KEY_B)) {
        destination = otherRail(rail, dir);
        hopAge = 0;
        fromX = lane;
        fromY = air;
        rail = 0;
        lockout = 27;
        vy = 27;
        impulse(89, 46);
        tell(18, 28);
    }
    if ((press & KEY_B) && !air && !vy && !loop && !rail) {
        vy = 24;
        air = rampY;
        stunt = 0;
    }
    if (air && (press & KEY_R) && !stunt && !rail && !destination) {
        stunt = 1;
        leapTicks = 0;
        tell(11, 26);
    }
    if (stunt)
        leapTicks++;
    if (rail) {
        lane = railX(rail - 1, pos);
        air = railY(rail - 1, pos);
        steer = 0;
        if (elapsed % 5 == 0)
            power(2);
    } else if (!destination && (air || vy)) {
        int prevY = air;
        air += vy;
        vy--;
        if (vy < 0 && !lockout && !cut) {
            for (int j = 0; j < NUM(rails); j++) {
                const Rail *r = &rails[j];
                if (pos < r->begin * M || pos >= r->end * M)
                    continue;
                int y = railY(j, pos);
                if (prevY >= y - 3 && air <= y && abs(lane - railX(j, pos)) <= 188) {
                    rail = j + 1;
                    railHits++;
                    lane = railX(j, pos);
                    air = y;
                    vy = steer = 0;
                    power(stunt ? 210 : 110);
                    stunt = 0;
                    impulse(84, 39);
                    tell(17, 44);
                    break;
                }
            }
        }
        if (air <= 0) {
            air = vy = 0;
            if (stunt) {
                power(130);
                impulse(72, 35);
                tell(7, 38);
            }
            stunt = 0;
        }
    }
    int brake = (keys & KEY_Y) && !rail && !destination;
    int slideHeld = (keys & KEY_DOWN) && !brake;
    surf = slideHeld && !air && !vy && !rail && !destination;
    int canDrift = !air && !vy && !surf && !brake && !crash && !cut && velocity > 18;
    if (canDrift && (keys & KEY_L) && (dir || drift)) {
        // Keep the charge while the player recentres the D-pad.
        if (dir && abs(lane) < w - 96)
            drift = CLAMP(drift + 1, 0, DRIFT_READY);
    } else {
        if (canDrift && !(keys & KEY_L) && drift >= DRIFT_READY) {
            impulse(65, 23);
            power(60);
            tell(21, 30);
        }
        drift = 0;
    }
    steer += (dir * (drift ? 23 : 17) - steer) / 4;
    if (!dir && abs(steer) < 4)
        steer = 0;
    if (velocity < 8)
        steer = 0;
    if (rail || destination)
        steer = 0;
    lane += steer;
    lane = CLAMP(lane, -w + 65, w - 65);
    if (cut) {
        int i = cut - 1;
        if (m >= exits[i]) {
            rail = cut = 0;
        } else
            lane = gates[i] * w * 3 / 4;
    }
    // One X press commits the gauge. A controls thrust, not fuel consumption.
    int canBoost = (keys & KEY_A) && !brake && !crash && !rail && !destination;
    if ((press & KEY_X) && canBoost && energy && !burning) {
        burning = 1;
        kickFX = 12;
    }
    boost = burning && canBoost;
    // Keep the active charge through grinds and transfers between paired rails.
    if (burning && !rail && !destination) {
        power(-4);
        // End before processing pickups so a new charge needs a fresh press.
        if (!energy)
            burning = 0;
    }
    // Down supplies forward drive even across a jump. Only the ground pose slides.
    int running = (keys & KEY_A) || slideHeld;
    int target = running ? 40 : 0;
    if (surf && m >= 1400 && m < 1850)
        target += 9;
    else if (m >= 1400 && m < 1850 && !air)
        target = target * 9 / 10;
    if (m >= 1850 && m < 2350)
        target -= 2;
    if (m >= 2350 && m < 2470)
        target += 6;
    if (surf && m >= 2350 && m < 2470)
        target += 6;
    if (m >= 400 && m < 950 && abs(lane) > w * 4 / 5)
        target = target * 3 / 4;
    if (abs(lane) > w - 95 && !cut)
        target = target * 2 / 3;
    if (cut)
        target += 26 + 8 * (cut - 1);
    if (boost)
        target += 32;
    if (burst)
        target += 30;
    if (rail || destination)
        target = 86;
    if (loop && target < 40)
        target = 40;
    if (crash && target > 14 + (34 - crash) * 3 / 4)
        target = 14 + (34 - crash) * 3 / 4;
    if (slow && !air)
        target /= 2;
    if (m >= 590 && m <= 600 && lane < -w / 2 && !air && !cut)
        target /= 2;
    if (brake)
        target = running && velocity > 8 ? 8 : 0;
    if (!running && !brake && !rail && !loop && !cut && !burst && !boost)
        target = 0;
    target = CLAMP(target, 0, 94);
    if (velocity < target) {
        int acc = boost || burst || cut || rail ? 4 : 2;
        velocity += CLAMP(target - velocity, 0, acc);
    } else if (velocity > target && (!air || rail || elapsed % 3 == 0)) {
        int drag = brake ? 5 : 1;
        velocity -= CLAMP(velocity - target, 0, drag);
    }
    drive += (velocity - drive) / 5;
    runPhase = (runPhase + velocity * 3) % 3072;
    pos += velocity;
    if (destination) {
        int t = ++hopAge, j = destination - 1;
        int blend = t * t * (3 * HOP - 2 * t);
        lane = fromX + (railX(j, pos) - fromX) * blend / (HOP * HOP * HOP);
        air = fromY + (railY(j, pos) - fromY) * t / HOP + 2 * t * (HOP - t);
        vy = 0;
        if (t == HOP) {
            rail = destination;
            destination = lockout = 0;
            railHits++;
            impulse(89, 32);
            tell(17, 26);
        }
    }
    // Snap to the new sample before rendering, even during braking or steering.
    if (rail) {
        int j = rail - 1;
        int end = rails[j].end * M;
        lane = railX(j, pos);
        air = railY(j, pos > end ? end : pos);
        if (pos >= end) {
            rail = 0;
            lockout = 27;
            vy = 9;
            impulse(81, 32);
            tell(19, 28);
        }
    }
    for (int i = 0; i < 3; i++) {
        if (i != 1 && crossing(old, starts[i]) && lane * gates[i] > w / 2 && (i != 0 || air > 32)) {
            cut = i + 1;

            tell(2 + i, 64);
            power(80);
        }
        runBot(i);
    }
    rank = 1;
    for (int i = 0; i < 3; i++)
        if (ai[i] > pos || ai[i] >= END)
            rank++;
    for (int i = 0; i < COUNT; i++) {
        Fruit *f = fruit + i;
        if (f->taken || !crossing(old, f->m))
            continue;
        // Bonus strings sit on the upper rails. Passing underneath does not break a combo.
        if (i >= BASE_FRUIT && rail != ALT_RAIL + 1 + (i - BASE_FRUIT) / 3)
            continue;
        if (abs(lane - f->x) < (boost ? 300 : 222) && air < 380) {
            f->taken = 1;
            score++;
            flash = 13;
            if (f->type == 2) {
                crystals++;
                tell(6, 54);
            } else if (f->type) {
                gold++;
                power(250);
                tell(5, 44);
            } else {
                power(30);
                if (++chain == 10) {
                    power(100);
                    chain = 0;
                    tell(12, 40);
                }
            }
        } else if (!f->type)
            chain = 0;
    }
    for (int i = 0; i < NUM(pads); i++)
        if (crossing(old, pads[i].m) && abs(lane - pads[i].x * M) < 322 && !air) {
            impulse(78, 56);
            tell(9, 24);
        }
    rampY = 0;
    for (int i = 0; i < NUM(ramps); i++) {
        const Ramp *r = &ramps[i];
        if (air || vy || abs(lane - r->x * M) > 326)
            continue;
        if (pos >= (r->m - 9) * M && pos < r->m * M)
            rampY = (pos - (r->m - 9) * M) / 6;
        if (crossing(old, r->m)) {
            surf = drift = 0;
            air = 192;
            vy = r->launch;
            stunt = 0;
            launches++;
            impulse(65, 24);
            tell(16, 26);
        }
    }
    collideCargo(old);
    if (crossing(old, 1298) && !air) {
        slow = 70;
        tell(10, 32);
    }
    if (crossing(old, 2470))
        tell(14, 65);
    if (crossing(old, 2560))
        tell(8, 96);
    for (int i = 0; i < 4; i++)
        if (crossing(old, cps[i])) {
            checkpoint = i + 1;
            tell(1, 48);
        }
    while (section < 6 && pos >= ends[section] * M)
        section++;
    if (pos > END)
        pos = END;
}
