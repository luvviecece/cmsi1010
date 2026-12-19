from cards import deal, poker_classification

MIN_PLAYERS = 2
MAX_PLAYERS = 10
HAND_SIZE = 5
EXIT_COMMANDS = {"bye", "exit"}


def parse_player_count(raw_input):
    """Return an integer player count if valid, otherwise None."""
    cleaned = raw_input.strip()
    if not cleaned:
        return None

    # Reject non-integer strings cleanly without raising exceptions.
    try:
        count = int(cleaned)
    except ValueError:
        return None

    if MIN_PLAYERS <= count <= MAX_PLAYERS:
        return count
    return None


def deal_and_print_hands(num_players):
    """Deal 5-card hands to each player and print their classifications."""
    hands = deal(num_players, HAND_SIZE)

    for hand in hands:
        hand_text = ", ".join(str(card) for card in hand)
        classification = poker_classification(hand)
        print(f"{hand_text} is a {classification}")


def main():
    """Run the interactive poker hand-dealing loop."""
    while True:
        try:
            user_input = input("Enter the number of players (2-10): ")
        except (EOFError, KeyboardInterrupt):
            break

        command = user_input.strip().lower()
        if command in EXIT_COMMANDS:
            break

        num_players = parse_player_count(user_input)
        if num_players is None:
            print(
                "Invalid input. Please enter a whole number between "
                f"{MIN_PLAYERS} and {MAX_PLAYERS}, or 'bye'/'exit' to quit."
            )
            continue

        deal_and_print_hands(num_players)


if __name__ == "__main__":
    main()
