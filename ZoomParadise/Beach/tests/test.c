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
int cosLerp(int t) { return sinLerp(t + 8192); }
#include "race.h"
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
    int fired[3] = {0};
    while (elapsed < 11000 && (!finished[0] || !finished[1] || !finished[2])) {
        advance(0, 0);
        for (int i = 0; i < 3; i++) {
            Bot *b = &bots[i];
            if (b->drift) {
                assert(!b->penalty && !b->dy && !b->y && !b->grind);
                assert(curveAt(ai[i] / M) && b->entry >= 36);
            }
            if (b->releases != fired[i]) {
                assert(!b->drift && b->driftTicks >= 12 && b->driftTicks <= 72);
                assert(b->driftSpeed >= 58 && b->driftSpeed <= 86);
                fired[i] = b->releases;
            }
            if (b->grind) {
                int k = b->grind - 1;
                touched |= 1u << k;
                assert(ai[i] >= rails[k].begin * M && ai[i] < rails[k].end * M);
                assert(botX[i] == railX(k, ai[i]) && b->y == railY(k, ai[i]));
            }
            if (!finished[i] && ai[i] >= END) {
                finished[i] = elapsed;
                printf("Bot %d: %.2f sec, %d pads, %d ramps, %d rails (%d high), %d boosts, %d drifts\n", i,
                       elapsed / 60.0, b->padsUsed, b->jumps, b->rides, b->high, b->boosts, b->releases);
                assert(b->releases >= 6 && b->padsUsed >= 18 && b->jumps == NUM(ramps));
                assert(b->rides == ALT_RAIL && b->high && b->boosts >= 7);
            }
        }
    }
    assert(finished[0] >= 125 * 60 && finished[0] <= 128 * 60);
    assert(finished[0] < finished[1] && finished[1] < finished[2]);
    assert(touched == (1u << NUM(rails)) - 1);
    assert(!pos && !score && !breaks && energy == 300);
    startRace();
    for (int i = 0; i < 3; i++) {
        assert(!bots[i].drift && !bots[i].releases && !bots[i].driftTicks);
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
    pos = 1600 * M;
    advance(KEY_DOWN, KEY_DOWN);
    for (int i = 0; i < 31; i++)
        advance(KEY_RIGHT, i == 0 ? KEY_RIGHT : 0);
    assert(lane > 0 && waterSlide);
    assert(surf && velocity == 49 && !boost);
    advance(KEY_B, KEY_B);
    assert(!surf && air);
    for (int i = 0; i < 60; i++)
        advance(KEY_LEFT, 0);
    assert(surf && velocity == 49 && lane < 0);
    advance(KEY_DOWN, KEY_DOWN);
    for (int i = 0; i < 6; i++)
        advance(KEY_DOWN, 0);
    assert(!waterSlide && !surf);
    advance(0, 0);
    advance(KEY_DOWN, KEY_DOWN);
    assert(waterSlide && surf);
    pos = 1850 * M - 1;
    advance(0, 0);
    assert(!waterSlide && !surf);
    advance(KEY_DOWN, KEY_DOWN);
    assert(surf);
    advance(0, 0);
    assert(!surf);
    startRace();
    pos = PIER_END * M - 1;
    velocity = 40;
    advance(KEY_DOWN, KEY_DOWN);
    assert(waterSlide && pierFlight && !surf);
    startRace();
    assert(!waterSlide && !surf);
    puts("A run, tap X, brake, slide and jump OK");
}
#include "drift.h"
static void testCorsair(void) {
    pirate = 1;
    roadInit();
    assert(path[CREST].yaw - path[HELIX].yaw == 40960);
    assert(path[CREST].p.y == 18 * M && path[PIER_END].p.y == 0);
    for (int i = HELIX; i <= CREST; i++) {
        assert(path[i].p.y >= path[i-1].p.y);
        assert(abs(path[i].yaw-path[i-1].yaw) <= 155);
    }
    for (int i=0;i<NUM(cannonPos);i++) {
        startRace();
        gun=i;
        pos=(cannonPos[i]-29)*M;
        velocity=40;
        runGuns();
        assert(gunPhase==1);
        lane=3*M;
        for(int t=0;t<105;t++){
            pos+=40;
            runGuns();
        }
        assert(!stun && gun==i+1);
    }
    for (int evade=0;evade<2;evade++) {
        startRace();
        int hits=0, shots=0, flight=0, landed=0;
        for (int tick=0;pos<END && tick<13000;tick++) {
            int jump=evade && gunSound;
            advance(KEY_A | (jump?KEY_B:0),jump?KEY_B:0);
            if(gunSound) shots++;
            if(stun==36) hits++;
            if(stun) assert(!velocity);
            flight |= pierFlight;
            landed |= !!pierSpray;
            assert(!cut && pos>=0);
        }
        printf("Corsair: %.2fs %d shots %d hits\n",elapsed/60.,shots,hits);
        assert(pos==END && checkpoint==4 && flight && landed && shots==NUM(cannonPos));
        assert(evade ? hits<4 : hits==NUM(cannonPos));
    }
    startRace();
    assert(!gun && !gunPhase && !stun);
    pirate=0;
    roadInit();
    assert(pads[0].m==23 && rails[0].begin==90 && PIER_DROP==3*M);
}
static void testPier(void) {
    assert(roadDelta(PIER_END - 1).y == 0);
    assert(deckEnd(PIER_END, 0, 0).y - place(PIER_END, 0, 0).y == PIER_DROP);
    int distanceRun = 0;
    for (int fast = 0; fast <= 1; fast++) {
        startRace();
        pos = PIER_END * M - 12;
        velocity = fast ? 72 : 40;
        advance(KEY_A | (fast ? KEY_X : 0), fast ? KEY_X : 0);
        assert(pierFlight && air == PIER_DROP && vy == PIER_KICK && !pierSpray);
        int ticks = 0;
        while (pierFlight && ticks < 80) {
            advance(KEY_A | (ticks == 10 ? KEY_DOWN : 0), ticks == 10 ? KEY_DOWN : 0);
            ticks++;
        }
        assert(ticks == 48 && !air && !vy && surf && pierSpray == SPRAY_TIME);
        int length = pos - PIER_END * M;
        printf("Pier: %d ticks, %.2f m, boost %d\n", ticks, length / (double)M, fast);
        assert(length > distanceRun);
        distanceRun = length;
        for (int i = 0; i < SPRAY_TIME; i++)
            advance(KEY_A, 0);
        assert(!pierSpray);
    }
    startRace();
    pos = PIER_END * M - 10;
    velocity = 40;
    air = 143;
    vy = -6;
    advance(KEY_A, 0);
    assert(pierFlight && air == PIER_DROP + 137 && vy == -7);
    startRace();
    assert(!pierFlight && !pierSpray);
    int jumped = 0, landed = 0;
    for (int t = 0; t < 5500 && landed != 7; t++) {
        advance(0, 0);
        for (int i = 0; i < 3; i++) {
            if (bots[i].pierFlight)
                jumped |= 1 << i;
            if (bots[i].pierSpray)
                landed |= 1 << i;
        }
    }
    assert(jumped == 7 && landed == 7);
}
static void testBoostContact(void) {
    // Real start: A + X catches the middle runner before the first pad.
    startRace();
    for (int t = 0; t < 25 && !impact; t++)
        advance(KEY_A | KEY_X, t ? 0 : KEY_X);
    assert(impact && boost && !tumble && bots[1].tumble == FLIP && notice == 22);
    for (int t = 0; t < FLIP; t++)
        advance(KEY_A, 0);
    assert(!bots[1].tumble && bots[1].immunity && bots[1].speed < 24);

    // A faster bot catches the human from behind.
    startRace();
    pos = 10 * M;
    velocity = 40;
    ai[1] = pos - 150;
    botX[1] = lane;
    bots[1].speed = 67;
    bots[1].turbo = 40;
    advance(KEY_A, 0);
    assert(impact && tumble == FLIP && notice == 23 && velocity < 15);
    assert(!bots[1].tumble && bots[1].turbo);
    for (int t = 1; t < FLIP; t++) {
        advance(KEY_A | KEY_X | KEY_B, KEY_X | KEY_B);
        assert(!impact && !boost && !air);
    }
    advance(KEY_A, 0);
    assert(!tumble && immunity && velocity > 12);
    ai[1] = pos - 40;
    botX[1] = lane;
    boostContact(1, -70);
    assert(!impact && !tumble);

    startRace();
    assert(!immunity && !bots[1].immunity && !impact);
    pos = 10 * M;
    ai[1] = pos + 50;
    botX[1] = lane;
    boostContact(1, 100); // no boost
    boost = 1;
    bots[1].turbo = 10;
    boostContact(1, 100); // both boosted
    bots[1].turbo = 0;
    boostContact(1, 30); // pulling away
    air = 250;
    boostContact(1, 100);
    air = 0;
    botX[1] = 220;
    boostContact(1, 100);
    botX[1] = 0;
    cut = 1;
    boostContact(1, 100);
    cut = 0;
    bots[1].grind = 1;
    boostContact(1, 100);
    bots[1].grind = 0;
    assert(!impact && !bots[1].tumble && !tumble);
    ai[1] = pos - 12;
    boostContact(1, 17); // passed within a tick
    assert(bots[1].tumble == FLIP);
    startRace();
    assert(!bots[1].tumble && !bots[1].immunity);
    puts("Boost contacts, immunity, recovery and restart OK");
}
static int timedRun(int style, int mask) {
    startRace();
    int last = 0, entered = 0, fired = 0;
    while (pos < END && elapsed < 15000) {
        int m = pos / M, keys = KEY_A;
        if (style && !burning && energy >= 250 && !rail && !crash && !destination)
            keys |= KEY_X;
        if (style >= 2 && m >= 1400 && m < 1850)
            keys |= KEY_DOWN;
        if ((mask & 1) && m >= 529 && m < 594) {
            if (lane > -9 * M)
                keys |= KEY_LEFT;
            if (m >= 589)
                keys |= KEY_B;
        }
        if ((mask & 2) && m >= 2030 && m < 2112 && lane > -4 * M)
            keys |= KEY_LEFT;
        if (style == 3 && m >= 310 && m < 342)
            keys |= KEY_L | KEY_RIGHT;
        if (style == 3 && m >= 342 && m < 393 && lane > -3 * M + 32)
            keys |= KEY_LEFT;
        advance(keys, keys & ~last);
        last = keys;
        if (cut)
            entered |= cut == 1 ? 1 : 2;
        if (driftTicks)
            fired = 1;
        assert(energy >= 0 && energy <= 1000);
    }
    assert(pos == END && checkpoint == 4 && entered == mask);
    if (style == 3)
        assert(fired);
    printf("style %d cuts %d: %.2f sec, rank %d, crates %d, drift %d\n", style, mask, elapsed / 60.,
           rank, breaks, fired);
    return elapsed;
}
static void testBalance(void) {
    for (int style = 0; style < 4; style++) {
        int mainTime = timedRun(style, 0);
        if (!style)
            assert(rank == 4 && medalFor(mainTime) == 1);
        for (int mask = 1; mask <= 3; mask++) {
            int gain = mainTime - timedRun(style, mask);
            int count = mask == 3 ? 2 : 1;
            assert(gain >= 120 * count && gain <= 180 * count);
        }
    }
}
#include <stdint.h>
#include <string.h>
#include <unistd.h>
#include "roster.h"
#include "records.h"
static void testResults(void) {
    char dir[] = "/tmp/beach-records-XXXXXX";
    char *cwd = getcwd(NULL, 0);
    assert(cwd && mkdtemp(dir) && !chdir(dir));
    const int seconds[] = {160, 145, 134, 125};
    for (int i = 0; i < 4; i++) {
        assert(medalFor(seconds[i] * 60) == i + 1);
        assert(medalFor(seconds[i] * 60 + 1) == i);
    }
    assert(medalFor(138 * 60) == 2);
    finishRun(0, 160 * 60);
    assert(recordStatus == -1 && best.medals[0] == 1);
    storage = 1;
    finishRun(0, 145 * 60);
    assert(recordStatus == 1 && best.medals[0] == 2);
    finishRun(1, 134 * 60);
    assert(recordStatus == 1 && best.medals[1] == 3);
    finishRun(0, 125 * 60);
    assert(recordStatus == 1 && best.medals[0] == 4);
    finishRun(0, 145 * 60);
    assert(!recordStatus);
    memset(&best, 0, sizeof best);
    loadResults();
    assert(best.ticks[0] == 125 * 60 && best.ticks[1] == 134 * 60);
    FILE *f = fopen(savePath[saveSlot], "wb");
    assert(f && !fclose(f));
    memset(&best, 0, sizeof best);
    loadResults();
    assert(best.ticks[0] == 145 * 60 && best.ticks[1] == 134 * 60);
    LegacyResults old = {1, {9600, 8700, 8040, 7500}, {1, 3, 4, 4}, 0};
    old.check = 0x5a503101;
    for (int i = 0; i < 4; i++)
        old.check = old.check * 33u + old.ticks[i] * 7u + old.medals[i];
    assert(!remove(savePath[0]) && !remove(savePath[1]));
    f = fopen(savePath[0], "wb");
    assert(f && fwrite(&old, sizeof old, 1, f) == 1 && !fclose(f));
    memset(&best, 0, sizeof best);
    loadResults();
    assert(!memcmp(best.ticks, old.ticks, sizeof old.ticks));
    for (int i = 0; i < 4; i++)
        assert(best.medals[i] == i + 1);
    assert(!best.ticks[KANGO]);
    finishRun(KANGO, 7200);
    memset(&best, 0, sizeof best);
    loadResults();
    assert(best.ticks[KANGO] == 7200 && best.medals[KANGO] == 4);
    assert(!memcmp(best.ticks, old.ticks, sizeof old.ticks));
    for (player = 0; player < RACER_COUNT; player++) {
        assert(nextRacer(nextRacer(player, 1), -1) == player);
        assert(racerId(HUMAN_SLOT) == player);
        int mask = 0;
        for (int slot = 0; slot <= HUMAN_SLOT; slot++) {
            int id = racerId(slot);
            assert(id >= 0 && id < RACER_COUNT && !(mask & (1 << id)));
            mask |= 1 << id;
        }
    }
    finishRun(1, 8699);
    assert(recordStatus == 1 && best.medals[0] == 1);
    assert(!remove(savePath[0]) && !remove(savePath[1]) && !chdir(cwd) && !rmdir(dir));
    free(cwd);
    puts("Medals, reload, slower time, RAM fallback and interrupted write OK");
}
int main(void) {
    testResults();
    roadInit();
    testDrift();
    testControls();
    testPier();
    testBoostContact();
    testBots();
    testLoop();
    testCargo();
    testRails();
    testRailBoost();
    testTransfer();
    testBalance();
    testCorsair();
}
