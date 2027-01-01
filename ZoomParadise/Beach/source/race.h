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
#include "paradise_beach.h"
enum { ALT_RAIL = 9, HOP = 24 };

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
static const char *msg[] = {"",         "CHECKPOINT", "BAR DASH",   "RAIL GRIND", "HIDDEN TUNNEL",
                            "GOLD +25", "CRYSTAL",    "PERFECT",    "FINAL RUSH", "BOOST PAD",
                            "SPLASH",   "TRICK",      "10 COMBO",   "SLIDE",      "LOOP 360",
                            "WET SAND", "TAKE OFF",   "RAIL BOOST", "KICK OFF",   "CLEAN EXIT",
                            "CRASH!",   "DRIFT BOOST", "BOOST HIT!", "WIPEOUT!", "STUNNED!"};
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
#include "path.h"
enum { DRIFT_READY = 1500, DRIFT_MAX = 9000 };
static int driftEntry, driftLock, driftTicks, driftSpeed, driftFade, driftLost;
// Positive yaw points towards negative lane coordinates. Ignore pitch in the loop.
static int curveAt(int m) {
    if (m <= 0 || m >= END / M || (!pirate && m >= 2470 && m < 2580))
        return 0;
    int d = path[m - 1].yaw - path[m].yaw;
    return abs(d) >= 16 ? d : 0;
}
static int driftTier(int points) { return points < DRIFT_READY ? 0 : points < 5000 ? 1 : 2; }
static int addDrift(int current, int entry, int bend) {
    int points = entry * CLAMP(abs(bend), 0, 60) / 40;
    return CLAMP(current + points, 0, DRIFT_MAX);
}
static void driftReward(int points, int *speed, int *ticks) {
    int extra = points - DRIFT_READY;
    *speed = 58 + extra * 28 / (DRIFT_MAX - DRIFT_READY);
    *ticks = 12 + extra * 60 / (DRIFT_MAX - DRIFT_READY);
}
static void fireDrift(void) {
    if (drift >= DRIFT_READY && !driftLock) {
        driftReward(drift, &driftSpeed, &driftTicks);
        if (velocity < driftSpeed)
            velocity = driftSpeed;
        power(drift * 100 / DRIFT_MAX);
        kickFX = 14;
        driftLock = 1;
        tell(21, 30);
    }
    drift = driftEntry = 0;
}
enum { FLIP = 26, GUARD = 84 };
static int tumble, immunity, bumpSide, impact;
static int pierFlight, pierSpray, waterSlide;
static void leavePier(int *height, int *speed, int falling) {
    if (!*height && !*speed && !falling)
        *speed = PIER_KICK;
    *height += PIER_DROP;
}
#include "cargo.h"
#include "bots.h"

// Resolve after both have moved. Use the pre-step order even if the boost
// carried the attacker past the target. A held charge on a rail is inactive.
static void boostContact(int i, int oldGap) {
    Bot *b = &bots[i];
    int gap = ai[i] - pos;
    if (cut || rail || destination || b->grind || crash || b->penalty ||
        pos >= END || ai[i] >= END || abs(gap) > 136 ||
        abs(botX[i] - lane) > 128 || abs(air + rampY - b->y - b->slope) > 156)
        return;
    if (boost == !!b->turbo)
        return;
    int side = botX[i] > lane ? 1 : botX[i] < lane ? -1 : (i == 0 ? -1 : 1);
    if (boost) {
        if (oldGap < 0 || gap >= oldGap || b->immunity)
            return;
        b->tumble = FLIP;
        b->immunity = GUARD;
        b->side = side;
        b->penalty = FLIP + 10;
        b->aim = b->surge = b->drift = b->driftTicks = 0;
        // Carry the victim forward briefly so the flip stays in view.
        b->speed = velocity + 10;
        tell(22, 38);
    } else {
        if (oldGap > 0 || gap <= oldGap || immunity)
            return;
        tumble = FLIP;
        immunity = GUARD;
        bumpSide = -side;
        steer = drift = driftEntry = driftTicks = driftFade = burst = kickFX = stunt = surf = 0;
        velocity = CLAMP(velocity / 3, 0, 14);
        tell(23, 38);
    }
    impact = 1;
}
static int gridX(int i) {
    const int grid[] = {-489, -212, 380};
    return grid[i];
}
static void startRace(void) {
    resetCargo();
    gun = gunPhase = aimX = shotX = stun = gunSound = 0;
    pierFlight = pierSpray = waterSlide = 0;
    tumble = immunity = bumpSide = impact = 0;
    driftEntry = driftLock = driftTicks = driftSpeed = driftFade = driftLost = 0;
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
static void runGuns(void) {
    if (gun >= NUM(cannonPos)) return;
    int gap = cannonPos[gun] * M - pos;
    if (gap < -2 * M) {
        gun++;
        gunPhase = 0;
        return;
    }
    // Lock the lane early. After ignition the ball travels independently.
    if (!gunPhase && gap <= 30 * M) {
        aimX = lane;
        gunPhase = 1;
    }
    if (gunPhase == 1 && gap <= CLAMP(velocity, 14, 94) * SHOT_TICKS) {
        gunPhase = 2;
        gunSound = 1;
        shotX = muzzleX();
    } else if (gunPhase >= 2) {
        int age = ++gunPhase - 2;
        shotX = muzzleX() + (aimX - muzzleX()) * age / SHOT_TICKS;
        if (abs(gap) <= 136 && abs(lane - shotX) < 150 && air + rampY < 185 &&
            !rail && !destination && !tumble && !immunity && !crash) {
            stun = 36;
            immunity = 72;
            velocity = steer = boost = burning = burst = kickFX = 0;
            surf = drift = driftEntry = driftTicks = stunt = 0;
            impact = 1;
            tell(24, 42);
            gun++;
            gunPhase = 0;
        } else if (age >= SHOT_TICKS + 8) {
            gun++;
            gunPhase = 0;
        }
    }
}
static void advance(int keys, int press) {
    int old = pos, m = pos / M, w = width(m) * M;
    elapsed++;
    gunSound = 0;
    if (stun) {
        stun--;
        keys = press = 0;
    }
    if (pierSpray)
        pierSpray--;
    impact = 0;
    if (immunity)
        immunity--;
    if (tumble)
        tumble--;
    if (tumble) {
        keys = press = 0;
        lane = CLAMP(lane + bumpSide * 9, -w + 65, w - 65);
    }
    if (flash)
        flash--;
    if (noticeTTL)
        noticeTTL--;
    if (slow)
        slow--;
    if (burst)
        burst--;
    int loop = !pirate && m >= 2470 && m < 2580;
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
        if (!tumble && vy < 0 && !lockout && !cut) {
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
            if (pierFlight) {
                pierFlight = 0;
                pierSpray = SPRAY_TIME;
                tell(10, 24);
            }
            if (stunt) {
                power(130);
                impulse(72, 35);
                tell(7, 38);
            }
            stunt = 0;
        }
    }
    int brake = (keys & KEY_Y) && !rail && !destination;
    // Keep the lagoon toggle separate from the current grounded pose.
    int lagoon = m >= PIER_END && m < ends[3];
    if (lagoon && (press & KEY_DOWN))
        waterSlide = !waterSlide;
    int slideHeld = (lagoon ? waterSlide : (keys & KEY_DOWN)) && !brake;
    surf = slideHeld && !air && !vy && !rail && !destination;
    if (driftFade)
        --driftFade;
    int bend = curveAt(m);
    int canDrift = !air && !vy && !surf && !brake && !crash && !cut && !rail && !destination;
    int release = drift && !(keys & KEY_L);
    if (!canDrift || (!release && (!(keys & KEY_L) || dir * bend < 0 || (!drift && !dir)))) {
        drift = driftEntry = 0;
    } else if (!release && !driftLock && (drift || velocity >= 36)) {
        if (!drift)
            driftEntry = velocity;
        drift = addDrift(drift, driftEntry, bend);
    }
    steer += (dir * (drift ? 19 : 17) - steer) / 4;
    if (!dir && abs(steer) < 4)
        steer = 0;
    if (velocity < 8)
        steer = 0;
    if (rail || destination)
        steer = 0;
    lane += steer;
    if (drift && !release)
        lane -= (bend > 0 ? 1 : -1) * 13;
    lane = CLAMP(lane, -w + 65, w - 65);
    if (cut) {
        int i = cut - 1;
        if (m >= exits[i]) {
            rail = cut = 0;
            lane = exitLane[i] * M;
        } else {
            // Merge back before the next pad, even if the player leaves the D-pad neutral.
            steer = 0;
            int left = exits[i] * M - pos;
            int blend = CLAMP(left, 0, 48 * M);
            int merge = exitLane[i] * M;
            lane = merge + (gates[i] * (w * 3 / 4) - merge) * blend / (48 * M);
        }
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
    // The slide supplies forward drive across jumps. Only the ground pose slides.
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
    if (!pirate && m >= 400 && m < 950 && abs(lane) > w * 4 / 5)
        target = target * 3 / 4;
    if (abs(lane) > w - 95 && !cut)
        target = target * 2 / 3;
    if (cut)
        target = shortcutSpeed[cut - 1];
    if (boost)
        target += 32;
    if (burst)
        target += 30;
    if (driftTicks) {
        if (target < driftSpeed)
            target = driftSpeed;
        --driftTicks;
    }
    if (rail || destination)
        target = 86;
    if (loop && target < 40)
        target = 40;
    if (crash && target > 14 + (34 - crash) * 3 / 4)
        target = 14 + (34 - crash) * 3 / 4;
    if (slow && !air)
        target /= 2;
    if (!pirate && m >= 590 && m <= 600 && lane < -w / 2 && !air && !cut)
        target /= 2;
    if (brake)
        target = running && velocity > 8 ? 8 : 0;
    if (!running && !brake && !rail && !loop && !cut && !burst && !boost)
        target = 0;
    target = stun ? 0 : tumble ? 12 : CLAMP(target, 0, 94);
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
    if (crossing(old, PIER_END)) {
        leavePier(&air, &vy, tumble);
        pierFlight = 1;
        // A direction already held at takeoff counts as the first tap.
        waterSlide = !!(keys & KEY_DOWN);
        surf = 0;
    }
    if (lagoon && pos >= ends[3] * M)
        surf = waterSlide = 0;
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
    int gaps[3];
    for (int i = 0; i < 3; i++) {
        gaps[i] = ai[i] - old;
        if (!pirate && !tumble && i != 1 && crossing(old, starts[i]) && lane * gates[i] > w / 2 && (i != 0 || air > 32)) {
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
        if (!stun && !tumble && crossing(old, pads[i].m) && abs(lane - pads[i].x * M) < 322 && !air) {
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
        if (!tumble && crossing(old, r->m)) {
            surf = drift = 0;
            air = 192;
            vy = r->launch;
            stunt = 0;
            launches++;
            impulse(65, 24);
            tell(16, 26);
        }
    }
    // Resolve the release after contacts. A crate or ramp on the last tick wins.
    int charged = drift;
    collideCargo(old);
    for (int i = 0; i < 3; i++)
        boostContact(i, gaps[i]);
    int nextBend = curveAt(pos / M);
    if (tumble || crash || air || vy || rail || destination || cut) {
        if (charged && crash) {
            driftFade = 24;
            driftLost = charged;
        }
        drift = driftEntry = driftTicks = 0;
    } else if (release || bend * nextBend <= 0) {
        fireDrift();
    }
    if (bend * nextBend <= 0)
        driftLock = 0;
    if (!pirate && crossing(old, 1298) && !air) {
        slow = 70;
        tell(10, 32);
    }
    if (!pirate && crossing(old, 2470))
        tell(14, 65);
    if (crossing(old, pirate ? 3000 : 2560))
        tell(8, 96);
    for (int i = 0; i < 4; i++)
        if (crossing(old, cps[i])) {
            checkpoint = i + 1;
            tell(1, 48);
        }
    while (section < 6 && pos >= ends[section] * M)
        section++;
    if (pirate) runGuns();
    if (pos > END)
        pos = END;
}
