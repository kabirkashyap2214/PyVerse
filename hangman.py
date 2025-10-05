import random
import os
import sys

# Ensure UTF-8 output on some Windows terminals
if sys.platform.startswith("win"):
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleCP(65001)
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    except Exception:
        pass

WORDS = [
    "python", "hangman", "emoji", "developer", "keyboard", "function",
    "variable", "notebook", "computer", "internet", "algorithm", "package"
]

# Hangman "drawing" stages using emoji pieces (from full health -> dead)
HANGMAN_STAGES = [
    "🙂  Headless? No, full health!",
    "🙂  Head\n",
    "🙂  Head\n🦴  Neck\n",
    "🙂  Head\n🦴  Neck\n🦴  Torso\n",
    "🙂  Head\n🦴  Neck\n🦴  Torso\n🦴  Left arm\n",
    "🙂  Head\n🦴  Neck\n🦴  Torso\n🦴  Left arm\n🦴  Right arm\n",
    "☠️  Head\n🦴  Neck\n🦴  Torso\n🦴  Left arm\n🦴  Right arm\n🦴  Left leg\n🦴  Right leg\n"
]

MAX_LIVES = len(HANGMAN_STAGES) - 1  # final index is "dead"

HEART = "💚"  # life symbol
BROKEN_HEART = "💔"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def choose_word():
    return random.choice(WORDS).lower()

def display_state(word, guessed, lives):
    # masked word
    masked = " ".join([c if c in guessed else "•" for c in word])
    # lives display
    hearts = HEART * (lives) + BROKEN_HEART * (MAX_LIVES - lives)
    stage_index = MAX_LIVES - lives
    stage = HANGMAN_STAGES[stage_index]
    print(f"\nLives: {hearts}  ({lives}/{MAX_LIVES})")
    print(stage)
    print("\nWord: " + masked)
    print("Guessed: " + (", ".join(sorted(guessed)) if guessed else "(none)"))
    print()

def get_input(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return ""

def play_round():
    word = choose_word()
    guessed = set()
    correct = set()
    lives = MAX_LIVES

    # Pre-fill correct with non-alpha (if any)
    for ch in word:
        if not ch.isalpha():
            correct.add(ch)

    while True:
        clear()
        display_state(word, guessed.union(correct), lives)

        # Win check
        if all(ch in guessed.union(correct) for ch in word):
            print("🎉 You won! The word was:", word)
            break

        # Lose check
        if lives <= 0:
            print(f"😵 You lost. The word was: {word}")
            break

        choice = get_input("Guess a letter or the whole word (or type 'quit'): ").lower()
        if not choice:
            continue
        if choice == "quit":
            print("Bye! 👋")
            break

        # Whole-word guess
        if len(choice) > 1:
            if choice == word:
                print("🎯 Exact match — you win!")
                guessed.update(set(word))
                continue
            else:
                lives -= 1
                print(f"❌ Wrong word guess. Lives -1.")
                get_input("Press Enter to continue...")
                continue

        # Single-letter guess checks
        letter = choice[0]
        if not letter.isalpha():
            print("Please enter a letter (a-z).")
            get_input("Press Enter to continue...")
            continue

        if letter in guessed or letter in correct:
            print("You already guessed that letter.")
            get_input("Press Enter to continue...")
            continue

        # Record guess
        if letter in word:
            guessed.add(letter)
            print(f"✅ Good! '{letter}' is in the word.")
            get_input("Press Enter to continue...")
        else:
            lives -= 1
            guessed.add(letter)  # keep track of wrong guesses too
            print(f"❌ Nope. '{letter}' is not in the word. Lives -1.")
            get_input("Press Enter to continue...")

def main():
    clear()
    print("🎮 Welcome to Emoji Hangman!")
    print("Guess letters or try the whole word. Type 'quit' to exit.")
    print(f"You have {MAX_LIVES} lives. Good luck!\n")

    while True:
        play_round()
        again = get_input("\nPlay again? (y/n): ").lower()
        if again.startswith("y"):
            continue
        else:
            print("Thanks for playing — see you! ✨")
            break

if __name__ == "__main__":
    main()
