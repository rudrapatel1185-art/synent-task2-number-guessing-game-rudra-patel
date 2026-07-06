
"""
Number Guessing Game
Guess the secret number with hints after each attempt.
"""

import random


DIFFICULTIES = {
    "1": ("Easy",   1, 50,  10),
    "2": ("Medium", 1, 100,  7),
    "3": ("Hard",   1, 200,  5),
}


def pick_difficulty():
    print("\n  Select difficulty:")
    for key, (name, low, high, max_attempts) in DIFFICULTIES.items():
        print(f"    [{key}] {name:6s}  —  {low}–{high}, {max_attempts} attempts")
    while True:
        choice = input("\n  Your choice (1 / 2 / 3): ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("  ✗ Please enter 1, 2, or 3.")


def get_guess(low, high):
    while True:
        raw = input(f"\n  Your guess ({low}–{high}): ").strip()
        if raw.lower() == "q":
            return None
        try:
            n = int(raw)
            if low <= n <= high:
                return n
            print(f"  ✗ Out of range — enter a number between {low} and {high}.")
        except ValueError:
            print(f"  ✗ '{raw}' is not a valid integer.")


def rating(attempts, max_attempts):
    ratio = attempts / max_attempts
    if ratio <= 0.40:
        return "★★★  Excellent!"
    if ratio <= 0.70:
        return "★★☆  Good job!"
    return "★☆☆  You made it!"


def play_round():
    name, low, high, max_attempts = pick_difficulty()
    secret = random.randint(low, high)
    attempts = 0

    print(f"\n  {'─'*38}")
    print(f"  {name} mode — guess a number from {low} to {high}.")
    print(f"  You have {max_attempts} attempts.  (type 'q' to quit)")
    print(f"  {'─'*38}")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"  Attempts left: {remaining}")

        guess = get_guess(low, high)
        if guess is None:
            print(f"\n  Quitting… the number was {secret}.")
            return False

        attempts += 1

        if guess == secret:
            print(f"\n  ✓ Correct! The number was {secret}.")
            print(f"  You got it in {attempts} attempt{'s' if attempts != 1 else ''}.")
            print(f"  {rating(attempts, max_attempts)}")
            return True

        # Hints
        diff = abs(guess - secret)
        if diff <= (high - low) * 0.05:
            proximity = "  🔥 Very close!"
        elif diff <= (high - low) * 0.15:
            proximity = "  🌡  Getting warmer…"
        else:
            proximity = "  🧊 Way off."

        direction = "↑  Too low — guess higher." if guess < secret else "↓  Too high — guess lower."
        print(f"  ✗ {direction}")
        print(proximity)

    print(f"\n  ✗ Out of attempts! The number was {secret}.")
    return False


def main():
    print("=" * 42)
    print("        Number Guessing Game")
    print("=" * 42)

    wins = losses = 0

    while True:
        won = play_round()
        if won:
            wins += 1
        else:
            losses += 1

        print(f"\n  Score — Wins: {wins}  |  Losses: {losses}")
        again = input("\n  Play again? (y / n): ").strip().lower()
        if again != "y":
            break

    print(f"\n  Final score — Wins: {wins}  |  Losses: {losses}")
    print("  Thanks for playing!\n")


if __name__ == "__main__":
    main()