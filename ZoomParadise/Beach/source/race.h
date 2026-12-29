// Fixed-point race simulation. Distances are in 1/128 m, speed in units per tick.
#define M 128
#define END (3200 * M)
#define COUNT 159
#define CLAMP(x, a, b) ((x) < (a) ? (a) : ((x) > (b) ? (b) : (x)))
static int pos, lane, velocity, steer, air, vy, energy, elapsed, rank, score, crystals, gold, chain,
    drift, boost, stunt, flash;
static int ai[3], botX[3], cut, rail, clockTick, notice, noticeTTL, section, checkpoint, slow,
    burst, surf;
static const int ends[] = {400, 950, 1400, 1850, 2350, 2750, 3200};
static const char *names[] = {"RESORT AVENUE", "COCONUT BEACH", "PALM PIER",    "DOLPHIN LAGOON",
                              "SUNSET CLIFFS", "PARADISE LOOP", "MARINA SPRINT"};
static const int starts[] = {594, 1096, 2112}, exits[] = {710, 1250, 2240};
static const int gates[] = {-1, 1, -1};
static const int pads[] = {180,  369,  807,  995,  1152, 1314, 1744,
                           2010, 2370, 2405, 2440, 2660, 2920, 3050};
static const int ramps[] = {1060, 1288, 1590, 1820, 2650, 2860};
static const int cps[] = {400, 950, 1850, 2750};
static const char *msg[] = {"",         "CHECKPOINT", "BAR DASH", "RAIL GRIND", "HIDDEN TUNNEL",
                            "GOLD +25", "CRYSTAL",    "PERFECT",  "FINAL RUSH", "BOOST PAD",
                            "SPLASH",   "TRICK",      "10 COMBO", "SLIDE",      "LOOP 360",
                            "WET SAND"};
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
}
static void tell(int id, int duration) {
    notice = id;
    noticeTTL = duration;
}
static int crossing(int old, int m) { return old < m * M && pos >= m * M; }
static void power(int k) { energy = CLAMP(energy + k, 0, 1000); }
static void startRace(void) {
    pos = lane = velocity = steer = air = vy = elapsed = score = crystals = gold = chain = drift =
        boost = stunt = flash = 0;
    cut = rail = notice = noticeTTL = section = checkpoint = slow = burst = surf = 0;
    energy = 250;
    rank = 4;
    populate();
    for (int i = 0; i < 3; i++) {
        ai[i] = (3 - i) * M;
        botX[i] = (i - 1) * 420;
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
    if (press & KEY_B && !air && !loop && !rail) {
        vy = 25;
        stunt = 0;
    }
    if (air && (press & KEY_R) && !stunt) {
        stunt = 1;
        tell(11, 26);
    }
    if (air || vy) {
        air += vy;
        vy--;
        if (air <= 0) {
            air = vy = 0;
            if (stunt) {
                power(130);
                tell(7, 38);
            }
            stunt = 0;
        }
    }
    if ((keys & KEY_L) && dir && !air && velocity > 18 && abs(lane) < w - 96) {
        drift = CLAMP(drift + 1, 0, 90);
    } else {
        if (drift > 20) {
            burst = 23;
            power(60);
        }
        drift = 0;
    }
    surf = (keys & KEY_X) && !air;
    steer += (dir * (drift ? 23 : 17) - steer) / 4;
    if (!dir && abs(steer) < 4)
        steer = 0;
    if (velocity < 8)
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
    boost = (keys & KEY_Y) && energy > 0 && velocity > 10;
    if (boost)
        power(-4);
    int target = keys & KEY_A ? 45 : 0;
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
        target += 23;
    if (burst)
        target += 16;
    if (loop && target < 40)
        target = 40;
    if (slow && !air)
        target /= 2;
    if (m >= 590 && m <= 600 && lane < -w / 2 && !air && !cut)
        target /= 2;
    if (keys & KEY_DOWN)
        target = velocity > 8 ? 8 : 0;
    if (!(keys & KEY_A) && !loop && !cut && !burst && !boost)
        target = 0;
    target = CLAMP(target, 0, 87);
    if (velocity < target)
        velocity += ((boost || burst || cut) ? 2 : 1);
    else if (velocity > target)
        velocity--;
    pos += velocity;
    for (int i = 0; i < 3; i++) {
        if (crossing(old, starts[i]) && lane * gates[i] > w / 2 && (i != 0 || air > 32)) {
            cut = i + 1;
            rail = i == 1;
            tell(2 + i, 64);
            power(80);
        }
        int speed = 46 - i + ((elapsed / 140 + i * 5) % 7) - 3;
        if (ai[i] < END) {
            ai[i] += elapsed < 44 ? elapsed : speed;
            if (ai[i] >= END)
                ai[i] = END + 36000 - CLAMP(elapsed, 0, 36000);
        }
        botX[i] = (i - 1) * width(ai[i] / M) * 58 + sinLerp(elapsed * 48 + i * 9100) / 27;
    }
    rank = 1;
    for (int i = 0; i < 3; i++)
        if (ai[i] > pos || ai[i] >= END)
            rank++;
    for (int i = 0; i < COUNT; i++) {
        Fruit *f = fruit + i;
        if (f->taken || !crossing(old, f->m))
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
    for (int i = 0; i < 14; i++)
        if (crossing(old, pads[i]) && abs(lane) < 360 && !air) {
            burst = 47;
            tell(9, 25);
        }
    for (int i = 0; i < 6; i++)
        if (crossing(old, ramps[i]) && !air && abs(lane) < 380)
            vy = i == 4 ? 46 : 32;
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
