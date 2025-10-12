#1 Perfect Number Sum in a Range
def num_perfect(p):
    if p < 2:  # 2 is the smallest perfect number
        return False

    divisors = [1]  # 1 is a divisor of all numbers
    for d in range(2, int(p ** 0.5) + 1):  # check divisors from 2 to √p
        if p % d == 0:  # check if p is divisible by d
            divisors.append(d)
            if d != p // d:  # avoid repeating the square root
                divisors.append(p // d)
    return sum(divisors) == p  # check if divisors sum up to the number


def perfect_num_sum_input():
    start_input = int(input("Enter your starting number for your range: "))
    end_input = int(input("Enter your ending number for your range: "))

    try:
        start = (start_input)
        end = (end_input)

        # Check if the range is valid: the start should not be greater than the end
        if start > end:
            print("The start of the range cannot be greater than the end.")
            return

        total_sum = sum(a for a in range(start, end + 1) if num_perfect(a))
        print(f"The sum of perfect numbers in the range {start} to {end} is: {total_sum}")

    except ValueError:
        print("Invalid input. Please enter whole numbers.") # for positive integers only.


# 2. Weight Unit Converter
def weight_converter(value, direction):
    if direction == 'K':
        return value * 2.205
    elif direction == 'P':
        return value / 2.205
    else:
        return None


def weight_converter_menu():
    print("Welcome to the Weight Converter!")
    while True:
        try:
            value = float(input("Enter the weight value you want to convert: "))
            direction = input("Type 'K' to convert Kilograms to Pounds or 'P' for Pounds to Kilograms: ").strip().upper()
            result = weight_converter(value, direction)

            if result is not None:
                if direction == 'K':
                    print(f"{value} kilograms is equal to {result} pounds.")
                elif direction == 'P':
                    print(f"{value} pounds is equal to {result} kilograms.")
            else:
                print("Invalid input! Please type 'K' or 'P'.")

        except ValueError:
            print("Please enter a valid number.")

        again = input("Would you like to make another conversion? (y/n): ").strip().lower()
        if again != 'y':
            break


# 3. Vowel Counter
def vowel_counter(text):
    vowels = ['a','e','i','o','u','A','E','I','O','U']
    return sum(1 for char in text if char in vowels)


def vowel_counter_menu():
    while True:
        text = input("Enter a text string: ")
        result = vowel_counter(text)
        print(f"There are {result} vowels in the given text string.")

        again = input("Would you like to enter another text? (y/n): ").strip().lower()
        if again != 'y':
            break


# 4. Average and Range 
def get_numbers():
    n = int(input("How many numbers do you want to enter? "))
    numbers = []
    for i in range(n):
        num = float(input(f"Enter number {i + 1}: "))
        numbers.append(num)
    return numbers


def average_and_range(numbers):
    avg = sum(numbers) / len(numbers)
    rng = max(numbers) - min(numbers)
    return avg, rng


def average_and_range_menu():
    print("Welcome to the Average & Range Calculator!")
    while True:
        numbers = get_numbers()
        avg, rng = average_and_range(numbers)
        print(f"Average: {avg}")
        print(f"Range: {rng}")

        again = input("Would you like to enter another set of numbers? (y/n): ").strip().lower()
        if again != 'y':
            break


# 5. String Reverser 
def string_reverser(text):
    reversed_str = text[::-1]
    word_count = len(text.split())
    return reversed_str, word_count


def string_reverser_menu():
    while True:
        text = input("Enter a text string: ")
        rev, count = string_reverser(text)
        print(f"Reversed string: {rev}")
        print(f"Word count: {count}")

        again = input("Would you like to enter another text? (y/n): ").strip().lower()
        if again != 'y':
            break

# 6.Specific Word Counter from File 
import urllib.request

def specific_word_counter(source):
    """Count specific words ('is', 'are', 'has', 'have') in a text file or from a URL."""
    target_words = ["is", "are", "has", "have"]
    word_count = {w: 0 for w in target_words}

    try:
        # Check if the source is a URL (starts with http or https)
        if source.startswith("http://") or source.startswith("https://"):
            with urllib.request.urlopen(source) as response:
                for line in response:
                    words = line.decode("utf-8").strip().lower().split()
                    for w in target_words:
                        word_count[w] += words.count(w)
        else:
            # Local file reading
            with open(source, "r", encoding="utf-8") as file:
                for line in file:
                    words = line.strip().lower().split()
                    for w in target_words:
                        word_count[w] += words.count(w)
    except FileNotFoundError:
        return None
    except urllib.error.URLError:
        return "url_error"
    return word_count


def specific_word_counter_menu():
    #Main command-line program.
    print("Specific Word Counter (File or URL)")
    while True:
        str= input("Enter a filename or a URL: ").strip()
        result = specific_word_counter(str)

        if result is None:
            print(" File not found. Please try again.")
        elif result == "url_error":
            print(" Invalid URL or network issue. Please check your link.")
        else:
            print("Word counts in the source:")
            for word, count in result.items():
                print(f"  {word}: {count}")

        again = input("Would you like to check another source? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you for using the Specific Word Counter!")
            break
        specific_word_counter()


#  Main Menu 
def main():
    while True:
        print(".... MENU .....")
        print("1 Perfect Number Checker in a Range")
        print("2. Weight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter")
        print("0. Exit")

        choice = input("Enter your choice (1-6): ").strip()
        if choice == '1':
            perfect_num_sum_input()
        elif choice == '2':
            weight_converter_menu()
        elif choice == '3':
            vowel_counter_menu()
        elif choice == '4':
            average_and_range_menu()
        elif choice == '5':
            string_reverser_menu()
        elif choice == '6':
            specific_word_counter_menu()
        elif choice == '0':
            print("Exiting the program. ")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# ===== Command-Line Execution =====
if __name__ == "__main__":
    main()