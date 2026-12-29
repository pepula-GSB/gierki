#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <math.h>
enum {
    KEY_A = 1,
    KEY_B = 2,
    KEY_X = 4,
    KEY_Y = 8,
    KEY_L = 16,
    KEY_R = 32,
    KEY_LEFT = 64,
    KEY_RIGHT = 128,
    KEY_DOWN = 256
};
int sinLerp(int t) { return sin(t * 6.28318530718 / 32768) * 4096; }
#include "race.h"
int cosLerp(int t) { return sinLerp(t + 8192); }
#include "path.h"
static double distance(V a, V b) {
    V d = rel(a, b);
    return sqrt((double)d.x * d.x + (double)d.y * d.y + (double)d.z * d.z) / M;
}
static void testLoop(void) {
    roadInit();
    double gap = 1e6;
    for (int i = 2380; i <= 2670; i++) {
        double step = distance(path[i].p, path[i - 1].p);
        assert(step > .96 && step < 1.04);
        assert(abs(path[i].yaw - path[i - 1].yaw) < 150);
    }
    // Subtract the half-widths, including outer trim, from the closest
    // pair of centreline samples on opposite sides of the crossover.
    for (int i = 2390; i < 2490; i++)
        for (int j = 2560; j <= 2660; j++) {
            double margin = distance(path[i].p, path[j].p) - width(i) - width(j) - 110.0 / M;
            if (margin < gap)
                gap = margin;
        }
    printf("Loop entry/exit separation %.2f m, minimum sampled margin %.2f m, turn %.1f degrees\n",
           distance(path[2470].p, path[2580].p), gap,
           (path[2380].yaw - path[2670].yaw) * 360.0 / 32768);
    assert(gap > 5);
    assert(path[2380].yaw > path[2470].yaw && path[2580].yaw > path[2670].yaw);
    assert(path[2525].p.y > path[2470].p.y + 30 * M);
}
static void testCargo(void) {
    for (int i = 0; i < NUM(cargo); i++) {
        const Cargo *c = &cargo[i];
        assert(!i || cargo[i - 1].m <= c->m);
        assert(abs(c->x) < width(c->m));
        for (int mode = 0; mode < 3; mode++) {
            startRace();
            assert(!smashed[i] && !breaks && !crash);
            pos = (c->m - 8) * M;
            lane = mode == 2 ? (c->x < 0 ? 1 : -1) * (width(c->m) - 1) * M : c->x * M;
            velocity = 40;
            if (mode == 2) {
                for (int j = 0; j < NUM(cargo); j++)
                    if (cargo[j].m == c->m && abs(cargo[j].x * M - lane) < 150)
                        lane = 0;
                for (int j = 0; j < NUM(cargo); j++)
                    if (cargo[j].m == c->m && abs(cargo[j].x * M - lane) < 150)
                        lane = -3 * M;
            }
            int prev = pos;
            while (pos < (c->m + 2) * M && elapsed < 100) {
                int jump = mode == 1 && !elapsed ? KEY_B : 0;
                advance(KEY_A | jump, jump);
                if (crash == 34)
                    assert(velocity < 20);
                assert(pos > prev);
                prev = pos;
            }
            assert(pos >= (c->m + 2) * M);
            if (!mode)
                assert(breaks == 1 && smashed[i]);
            else
                assert(!breaks && !smashed[i]);
        }
    }
    printf("%d crates: collisions, jumps, evasion and restart OK\n", NUM(cargo));
}
static void testTransfer(void) {
    int checked = 0;
    for (int i = 0; i < ALT_RAIL; i++)
        for (int j = ALT_RAIL; j < NUM(rails); j++) {
            if (rails[i].begin != rails[j].begin)
                continue;
            for (int rev = 0; rev < 2; rev++) {
                startRace();
                int src = rev ? j : i, dst = rev ? i : j;
                rail = src + 1;
                pos = (rails[src].begin + 12) * M;
                lane = railX(src, pos);
                air = railY(src, pos);
                velocity = 86;
                int dir = railX(dst, pos) > lane ? 1 : -1;
                assert(otherRail(rail, dir) == dst + 1 && !otherRail(rail, -dir));
                int keys = KEY_B | (dir > 0 ? KEY_RIGHT : KEY_LEFT);
                burning = 1;
                int before = energy;
                advance(keys, keys);
                assert(!rail && destination == dst + 1);
                for (int t = 1; t < HOP; t++) {
                    assert(air > 0 && !rail);
                    advance(KEY_A, 0);
                }
                assert(burning && !boost && energy >= before);
                assert(!destination && rail == dst + 1 && railHits == 1 && velocity >= 84);
                assert(lane == railX(dst, pos) && air == railY(dst, pos));
                while (rail)
                    advance(KEY_A, 0);
                for (int n = 0; n < 3; n++)
                    assert(fruit[BASE_FRUIT + 3 * (j - ALT_RAIL) + n].taken == !rev);
                checked++;
            }
        }
    assert(checked == 10);
    puts("5 rail pairs: both directions and bonus fruit OK");
}
static void testRailBoost(void) {
    for (int j = 0; j < NUM(rails); j++) {
        for (int jump = 0; jump <= 1; jump++) {
            startRace();
            // Isolate consumption from fruit pickups at rail exits.
            for (int n = 0; n < COUNT; n++)
                fruit[n].taken = 1;
            pos = (rails[j].begin + 2) * M;
            lane = railX(j, pos);
            advance(KEY_A | KEY_X, KEY_X);
            assert(boost && burning && energy == 296);
            air = railY(j, pos) + 10;
            vy = -14;
            advance(KEY_A, 0);
            assert(rail == j + 1 && energy == 406 && burning && !boost);
            for (int t = 0; rail; t++) {
                assert(t < 300);
                int before = energy;
                if (jump && t == 12) {
                    advance(KEY_A | KEY_B, KEY_B);
                    assert(!rail && boost && energy == before - 4);
                } else {
                    advance(KEY_A, 0);
                    assert(energy >= before && burning && !boost);
                }
            }
            int before = energy;
            advance(KEY_A, 0);
            assert(boost && energy == before - 4);
        }
    }
    puts("Boost held on all rails and resumed on jump or exit OK");
}
static void testRails(void) {
    for (int j = 0; j < NUM(rails); j++) {
        for (int jump = 0; jump < 2; jump++) {
            startRace();
            pos = (rails[j].begin + 2) * M;
            lane = railX(j, pos);
            velocity = 40;
            advance(KEY_A, 0);
            assert(!rail);
            air = railY(j, pos) + 10;
            vy = -14;
            advance(KEY_A, 0);
            assert(rail == j + 1 && velocity >= 84);
            for (int ticks = 0; rail; ticks++) {
                assert(ticks < 300);
                assert(lane == railX(j, pos) && air == railY(j, pos) && !steer && !vy);
                int release = jump && ticks == 12 ? KEY_B : 0;
                advance(KEY_DOWN | KEY_L | KEY_X | KEY_Y |
                            (release ? 0 : (ticks % 2 ? KEY_LEFT : KEY_RIGHT)) | release,
                        release);
                if (release)
                    assert(!rail && vy > 0);
            }
            assert(jump ? pos < rails[j].end * M : pos >= rails[j].end * M);
        }
    }
    startRace();
    while (pos < 145 * M && elapsed < 1000)
        advance(KEY_A, 0);
    assert(launches == 1 && railHits == 1 && !rail);
    printf("%d pads, %d ramps, %d rails OK\n", NUM(pads), NUM(ramps), NUM(rails));
}
static void testBots(void) {
    startRace();
    int finished[3] = {0};
    unsigned touched = 0;
    while (elapsed < 11000 && (!finished[0] || !finished[1] || !finished[2])) {
        advance(0, 0);
        for (int i = 0; i < 3; i++) {
            Bot *b = &bots[i];
            if (b->grind) {
                int k = b->grind - 1;
                touched |= 1u << k;
                assert(ai[i] >= rails[k].begin * M && ai[i] < rails[k].end * M);
                assert(botX[i] == railX(k, ai[i]) && b->y == railY(k, ai[i]));
            }
            if (!finished[i] && ai[i] >= END) {
                finished[i] = elapsed;
                printf("Bot %d: %.2f sec, %d pads, %d ramps, %d rails (%d high), %d boosts\n",
                       i, elapsed / 60.0, b->padsUsed, b->jumps, b->rides, b->high, b->boosts);
                assert(b->padsUsed >= 18 && b->jumps == NUM(ramps));
                assert(b->rides == ALT_RAIL && b->high && b->boosts >= 7);
            }
        }
    }
    assert(touched == (1u << NUM(rails)) - 1);
    assert(!pos && !score && !breaks && energy == 300);
    startRace();
    for (int i = 0; i < 3; i++) {
        assert(finished[i] && !bots[i].speed && !bots[i].charge && !bots[i].rides);
    }
}
static void testControls(void) {
    startRace();
    advance(KEY_X, KEY_X);
    for (int i = 0; i < 30; i++)
        advance(KEY_X, 0);
    assert(!burning && !pos && !velocity && energy == 300);
    advance(KEY_A | KEY_X, KEY_A);
    assert(!burning && energy == 300);
    advance(KEY_A, 0);
    advance(KEY_A | KEY_X, KEY_X);
    assert(boost && burning && energy == 296);
    advance(KEY_A, 0);
    assert(boost && burning && energy == 292);
    int speed = velocity;
    advance(0, 0);
    assert(!boost && burning && energy == 288 && velocity < speed);
    advance(KEY_A, KEY_A);
    assert(boost && burning && energy == 284);
    energy = 3;
    advance(KEY_A | KEY_X, KEY_X);
    assert(!burning && !energy);
    power(30);
    advance(KEY_A | KEY_X, 0);
    assert(!boost && !burning && energy == 30);
    advance(KEY_A, 0);
    advance(KEY_A | KEY_X, KEY_X);
    assert(boost && energy == 26);
    startRace();
    assert(!boost && !burning);
    for (int i = 0; i < 25; i++)
        advance(KEY_A, 0);
    assert(velocity == 40);
    advance(KEY_Y, 0);
    assert(velocity == 35 && !surf);
    startRace();
    pos = 1410 * M;
    for (int i = 0; i < 32; i++)
        advance(KEY_DOWN, 0);
    assert(surf && velocity == 49 && !boost);
    advance(KEY_DOWN | KEY_B, KEY_B);
    assert(!surf && air);
    for (int i = 0; i < 60; i++)
        advance(KEY_DOWN, 0);
    assert(surf && velocity == 49);
    startRace();
    velocity = 40;
    for (int i = 0; i < DRIFT_READY; i++)
        advance(KEY_A | KEY_L | KEY_RIGHT, 0);
    advance(KEY_A | KEY_L, 0);
    assert(drift == DRIFT_READY && !burst);
    advance(KEY_A, 0);
    assert(!drift && burst && velocity >= 65 && energy == 360);
    puts("A run, tap X, drain, rearm, Y brake, Down solo, jump and drift OK");
}
int main(void) {
    testControls();
    testBots();
    testLoop();
    testCargo();
    testRails();
    testRailBoost();
    testTransfer();
    for (int i = 0; i < 4; i++) {
        startRace();
        int last = 0;
        while (pos < END && elapsed < 15000) {
            int m = pos / M;
            int keys = KEY_A | (i >= 2 && m >= 1400 && m < 1850 ? KEY_DOWN : 0);
            if (i && !burning && energy >= 250 && !rail && !destination && !crash)
                keys |= KEY_X;
            if (i == 3) {
                if ((m >= 534 && m < 591) || (m >= 2055 && m < 2110))
                    keys |= KEY_LEFT;
                if ((m >= 719 && m < 763) || (m >= 1030 && m < 1095) || (m >= 2250 && m < 2279))
                    keys |= KEY_RIGHT;
                if (m >= 1255 && m < 1278)
                    keys |= KEY_LEFT;
                if (m >= 589 && m < 595)
                    keys |= KEY_B;
            }
            if (i == 3 && keys != last)
                printf("frame %d keys %d at %d m\n", elapsed + 247, keys, m);
            advance(keys, keys & ~last);
            last = keys;
            assert(energy >= 0 && energy <= 1000);
        }
        assert(pos == END && checkpoint == 4);
        printf("%d: %.2f sec, rank %d, score %d, crystals %d\n", i, elapsed / 60.0, rank, score,
               crystals);
    }
}
