static void onBend(int m, int speed) {
    startRace();
    pos = m * M;
    velocity = speed;
}
static void testDrift(void) {
    int left = KEY_A | KEY_L | KEY_LEFT, right = KEY_A | KEY_L | KEY_RIGHT;
    assert(curveAt(170) == -41 && curveAt(320) == 44);
    for (int i = 2470; i < 2580; i++)
        assert(!curveAt(i));
    onBend(10, 40);
    advance(left, 0);
    assert(!drift);
    onBend(165, 35);
    advance(left, 0);
    assert(!drift);
    onBend(165, 40);
    advance(right, 0);
    assert(!drift);
    onBend(165, 36);
    advance(left, 0);
    assert(drift == 36 && lane == steer + 13);
    advance(left, 0);
    assert(drift == 72);
    advance(KEY_A, 0);
    assert(!driftTicks);
    onBend(320, 40);
    advance(right, 0);
    assert(drift == 44 && lane == steer - 13);
    for (int i = 1; i < 40; i++)
        advance(right, 0);
    assert(drift == 1760);
    advance(KEY_A, 0);
    assert(driftTicks == 14 && driftLock && driftSpeed == 58);
    for (int i = 0; i < 10; i++)
        advance(right, 0);
    assert(!drift);
    onBend(2615, 80);
    advance(right, 0);
    assert(drift == 120);
    for (int i = 0; i < 90; i++)
        advance(right, 0);
    assert(drift == DRIFT_MAX);
    int e = energy;
    advance(KEY_A, 0);
    assert(driftSpeed == 86 && driftTicks == 72 && energy == e + 100);
    onBend(262, 40);
    pos += 120;
    drift = 1500;
    driftEntry = 40;
    advance(left, 0);
    assert(!drift && driftTicks == 12 && velocity == 58 && !driftLock);
    for (int i = 0; i < 4; i++) {
        onBend(170, 40);
        drift = 3000;
        driftEntry = 40;
        if (i == 2) {
            rail = 1;
            air = 150;
        }
        if (i == 3) {
            pos = 191 * M;
            lane = -3 * M;
        }
        advance(KEY_A | (i == 0 ? KEY_Y : 0), i == 1 ? KEY_B : 0);
        assert(!drift && !driftTicks && !driftLock);
        if (i == 3)
            assert(crash && driftFade);
    }
    puts("Drift entry, sign, score, cap, exit, lockout and cancellation OK");
}
