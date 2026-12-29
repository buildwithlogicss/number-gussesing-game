import random
import string

def number_guessing_game():
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 100)
    attempts = 0
    max_score = 100

    print("I have picked a number between 1 and 100. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            
            if guess < 1 or guess > 100:
                print("Please stay within 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                score = max(10, max_score - (attempts - 1) * 10)
                print(f"\nCorrect! You guessed {secret_number} in {attempts} attempts.")
                print(f"Final Score: {score}/100")
                break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def word_counter():
    print("\n--- File-Based Word Counter ---")
    filename = input("Enter the text file name (e.g., sample.txt): ")

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read().lower()

        translator = str.maketrans('', '', string.punctuation)
        words = text.translate(translator).split()

        if not words:
            print(f"\nThe file '{filename}' is empty (0 words found).")
            return

        word_counts = {}
        for word in words:
            word_counts[word] = word_counts.get(word, 0) + 1

        sorted_words = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)

        print(f"\nTotal words: {len(words)}")
        print("Top 5 most frequent words:")
        for word, count in sorted_words[:5]:
            print(f"- {word}: {count}")

    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Keep it in the same folder as this script.")

def main():
    while True:
        print("\n=== PROJECT 02 MENU ===")
        print("1. Play Number Guessing Game")
        print("2. Run Word Counter")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            number_guessing_game()
        elif choice == '2':
            word_counter()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")

if __name__ == "__main__":
    main()