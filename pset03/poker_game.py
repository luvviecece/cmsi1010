from cards import Deck, classify_hand, format_hand

MIN_PLAYERS = 2
MAX_PLAYERS = 10
HAND_SIZE = 5
EXIT_COMMANDS = {"bye", "exit"}


def parse_player_count(raw_input):
    """Return an integer player count if valid, otherwise None."""
    cleaned = raw_input.strip()
    if not cleaned:
        return None

    # Reject floats/signs-as-strings cleanly without raising exceptions.
    try:
        count = int(cleaned)
    except ValueError:
        return None

    if MIN_PLAYERS <= count <= MAX_PLAYERS:
        return count
    return None


def deal_and_print_hands(num_players):
    """Shuffle a deck, deal 5-card hands to each player, and print results."""
    deck = Deck()
    deck.shuffle()

    # Ensure enough cards exist before dealing (10 * 5 = 50 <= 52).
    needed = num_players * HAND_SIZE
    if len(deck) < needed:
        print("Not enough cards in the deck to deal that many players.")
        return

    hands = [[] for _ in range(num_players)]
    for _ in range(HAND_SIZE):
        for player_index in range(num_players):
            hands[player_index].append(deck.draw())

    for hand in hands:
        hand_text = format_hand(hand)
        classification = classify_hand(hand)
        print(f"{hand_text} is a {classification}")


def main():
    """Run the interactive poker hand-dealing loop."""
    while True:
        try:
            user_input = input("Enter the number of players(2-10): ")
        except (EOFError, KeyboardInterrupt):
            break

        command = user_input.strip().lower()
        if command in EXIT_COMMANDS:
            break

        num_players = parse_player_count(user_input)
        if num_players is None:
            print(
                f"Invalid input. Please enter a whole number between "
                f"{MIN_PLAYERS} and {MAX_PLAYERS}, or 'bye'/'exit' to quit."
            )
            continue

        deal_and_print_hands(num_players)


if __name__ == "__main__":
    main()
