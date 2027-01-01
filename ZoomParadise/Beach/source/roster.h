// Stable save and portrait IDs. The penguin uses a separate mesh renderer.
enum { PENGUIN = 3, KANGO, RACER_COUNT, HUMAN_SLOT = 3 };
static const char *racers[RACER_COUNT] = {"COOLEON", "SQUIRRY", "CHIMPS", "PINGUINI", "KANGO"};
static const int cards[RACER_COUNT] = {PENGUIN, 0, 1, 2, KANGO};
static int player = PENGUIN, picking;
static int cardIndex(int id) {
    for (int i = 0; i < RACER_COUNT; i++)
        if (cards[i] == id)
            return i;
    return 0;
}
static int nextRacer(int id, int step) {
    return cards[(cardIndex(id) + RACER_COUNT + step) % RACER_COUNT];
}
// Three opponents follow the selected portrait in circular order.
static int racerId(int slot) {
    return slot == HUMAN_SLOT ? player : nextRacer(player, slot + 1);
}
