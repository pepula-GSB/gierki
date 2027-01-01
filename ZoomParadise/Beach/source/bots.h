// Each racer reads the same ordered course as the player, with independent cursors.
typedef struct {
    int tumble, immunity, side, pierFlight, pierSpray;
    int penalty, speed, y, dy, slope, grind, aim, surge, charge, turbo;
    int pad, ramp, box, padsUsed, jumps, rides, high, boosts;
    int drift, entry, locked, driftSpeed, driftTicks, releases;
} Bot;
static Bot bots[3];

static int landingRail(int i, int lip) {
    for (int j = 0; j < ALT_RAIL; j++) {
        int gap = rails[j].begin - lip;
        if (gap < 12 || gap > 22)
            continue;
        // Split the pack on paired rails. Rotate who takes the high line.
        if ((i + j) % 3 == 1)
            for (int k = ALT_RAIL; k < NUM(rails); k++)
                if (rails[k].begin == rails[j].begin)
                    return k + 1;
        return j + 1;
    }
    return 0;
}
static void runBot(int i) {
    Bot *b = &bots[i];
    int p = ai[i], x = botX[i];
    if (p >= END)
        return;
    if (b->pierSpray)
        b->pierSpray--;
    if (b->immunity)
        b->immunity--;
    if (b->tumble)
        b->tumble--;
    int m = p / M, edge = width(m) * M - 65;
    const Pad *pad = b->pad < NUM(pads) ? pads + b->pad : NULL;
    const Ramp *r = b->ramp < NUM(ramps) ? ramps + b->ramp : NULL;
    int dp = pad ? pad->m * M - p : END, dr = r ? r->m * M - p : END;
    int bias = (i - 1) * 202;
    int goal = (i - 1) * edge / 3 + sinLerp(elapsed * 48 + i * 9100) / 30;
    if (dr < 44 * M)
        goal = r->x * M + bias;
    if (dp < 46 * M && dp < dr && (b->pad == 0 || (b->pad + 2 * i) % 6 != 0))
        goal = pad->x * M + bias;
    if (b->aim)
        goal = railX(b->aim - 1, p);
    int bend = curveAt(m), side = (bend > 0) - (bend < 0);
    // Leave room to steer into the next pad or ramp before committing to a slide.
    int canTurn = side && (goal - x) * side < 160 && !b->locked && !b->grind &&
                  !b->penalty && !b->y && !b->dy && (m < 1400 || m >= 1850);
    if (canTurn && (b->drift || b->speed >= 36)) {
        if (!b->drift)
            b->entry = b->speed;
        b->drift = addDrift(b->drift, b->entry, bend);
    }
    if (b->tumble) {
        x = CLAMP(x + b->side * 9, -edge, edge);
    } else if (!b->grind) {
        if (b->drift && canTurn) {
            int outward = side * 13;
            x += CLAMP(goal - x + outward, -19, 19) - outward;
        } else {
            x += CLAMP(goal - x, -16, 16);
        }
        x = CLAMP(x, -edge, edge);
    }
    // Jump only if the landing won't interfere with the next ramp.
    while (b->box < NUM(cargo) && cargo[b->box].m * M < p - 145)
        b->box++;
    if (!b->tumble && !b->grind && !b->y && !b->dy && dr > 22 * M)
        for (int k = b->box; k < NUM(cargo) && cargo[k].m * M - p <= b->speed * 19; k++)
            if (!smashed[k] && abs(x - cargo[k].x * M) < 266) {
                b->dy = 23;
                break;
            }
    if (b->surge)
        b->surge--;
    if (b->turbo)
        b->turbo--;
    if (!b->penalty && b->charge >= 4 && !b->grind && !b->y && !b->surge && !b->turbo && dp > 22 * M &&
        dr > 25 * M) {
        b->turbo = 44 - i * 4;
        b->charge -= 4;
        b->boosts++;
    }
    const int pace[] = {40, 38, 36};
    int cruise = pace[i] + ((elapsed / 140 + i * 5) % 7) - 3;
    int target = m < 76 ? 43 - i : cruise;
    if (b->surge || b->turbo)
        target = m < 76 ? 80 - 2 * i : 68 - i;
    if (b->driftTicks) {
        if (target < b->driftSpeed)
            target = b->driftSpeed;
        b->driftTicks--;
    }
    if (b->grind)
        target = 86;
    if (b->penalty) {
        b->penalty--;
        target = b->tumble ? 12 : 18;
    }
    b->speed += CLAMP(target - b->speed, b->tumble > FLIP - 10 ? -1 : b->tumble ? -7 : -2, 3);
    p += b->speed;
    b->slope = 0;
    if (!b->grind && (b->y || b->dy)) {
        int prev = b->y;
        b->y += b->dy--;
        if (b->aim && b->dy < 0) {
            int k = b->aim - 1;
            if (p >= rails[k].begin * M && p < rails[k].end * M) {
                int h = railY(k, p);
                if (prev >= h - 3 && b->y <= h && abs(x - railX(k, p)) <= 188) {
                    b->grind = k + 1;
                    b->rides++;
                    b->high += k >= ALT_RAIL;
                    b->charge += 2;
                    b->speed = 84;
                    b->aim = b->dy = 0;
                }
            }
        }
        if (b->y <= 0) {
            b->y = b->dy = b->aim = 0;
            if (b->pierFlight) {
                b->pierFlight = 0;
                b->pierSpray = SPRAY_TIME;
            }
        }
    }
    if (ai[i] < PIER_END * M && p >= PIER_END * M) {
        leavePier(&b->y, &b->dy, b->tumble);
        b->pierFlight = 1;
    }
    if (b->grind) {
        int k = b->grind - 1, end = rails[k].end * M;
        x = railX(k, p);
        b->y = railY(k, p > end ? end : p);
        if (p >= end) {
            b->dy = dr < 30 * M ? 15 : 19;
            b->grind = 0;
            b->surge = 18;
        }
    }
    if (pad && p >= pad->m * M) {
        b->pad++;
        if (!b->tumble && !b->y && abs(x - pad->x * M) < 322) {
            b->padsUsed++;
            b->charge++;
            b->surge = m < 76 ? 56 : 36;
            b->speed = 78;
        }
    }
    if (r) {
        int d = r->m * M - p;
        if (!b->y && !b->dy && abs(x - r->x * M) <= 326) {
            if (d <= 0 && !b->tumble) {
                b->y = 192;
                b->dy = r->launch;
                b->aim = landingRail(i, r->m);
                b->jumps++;
                b->surge = 24;
                if (b->speed < 65)
                    b->speed = 65;
            } else if (d > 0 && d < 9 * M)
                b->slope = (9 * M - d) / 6;
        }
        if (d <= 0)
            b->ramp++;
    }
    // A missed jump costs speed. Leave the player's crates intact.
    if (!b->grind && b->y <= 208 && !b->penalty) {
        for (int k = b->box; k < NUM(cargo) && cargo[k].m * M <= p + 158; k++) {
            if (!smashed[k] && abs(x - cargo[k].x * M) <= 148) {
                b->speed = 14;
                b->penalty = 32;
                b->surge = b->turbo = 0;
                break;
            }
        }
    }
    // A landing, jump or collision takes precedence over a release on this tick.
    int exitBend = bend * curveAt(p / M) <= 0;
    if (b->penalty || b->dy || b->y || b->grind) {
        b->drift = b->driftTicks = 0;
    } else if (exitBend || !canTurn || b->drift >= DRIFT_MAX - i * 2000) {
        if (b->drift >= DRIFT_READY && !b->locked) {
            driftReward(b->drift, &b->driftSpeed, &b->driftTicks);
            if (b->speed < b->driftSpeed)
                b->speed = b->driftSpeed;
            b->locked = 1;
            b->releases++;
        }
        b->drift = 0;
    }
    if (exitBend)
        b->locked = 0;
    botX[i] = x;
    ai[i] = p >= END ? END + 36000 - CLAMP(elapsed, 0, 36000) : p;
}
