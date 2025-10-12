# 1 Perfect Number Sum Calculator
def perfect_number_sum():
    while True:#Using while loop to let the user repeat the action or quit 
        try:#Using try/except to handle non-integer or empty input values.

            start = int(input("Enter 1st number: "))
            end = int(input("Enter 2nd number: "))
        except ValueError:# This handles errors when the user types text or leaves the input blank instead of entering integers.
            print("Invalid input, no empty space or string, please enter integers only.")
            continue

        def sum_is_perfect(n):
            if n < 2:  
                return False
            divisors_total = sum([i for i in range(1, n) if n % i == 0])#  used n % i ==0 to check if i is a divisor of n
            return divisors_total == n

        total = sum([n for n in range(start, end + 1) if sum_is_perfect(n)]) # Loop through every number in the range; if sum_is_perfect returns True, include that number in the sum
        print(f"Sum of all perfect numbers between {start} and {end}: {total}")

        again = input("Do you want to continue? (yes/no): ")
        if again == "yes":
           continue # allow the user to start over 
        elif again == "no":
          print("Thanks!")
          break
        else:
          print("Invalid input, Quitting the program .")
          break

# 2 Weight Converter
def weight_converter():
    while True: # Runs a loop that continues to prompt for conversions until the user quits
        try:     # Opens an error-checking block to handle non-numeric input like words or blanks.
            weight = float(input("Enter the weight to convert: "))
        except ValueError:    # If the input is not a valid number it catches the error and prompts the user again
            print("Invalid input! Please enter a numerical value.")
            continue  # Go back to start if invalid input
        
        choice = input("Convert to (P) pounds or (K) kilograms? : ").strip().upper() # we use strip() to remove any spaces and upper() to convert the input to uppercase reason being the program to accept both lowercase and uppercase inputs

        # Kilograms → Pounds
        if choice == "P":
            converted = round(weight * 2.20462, 2) # round() makes answer to 2 decimal places
            print(f"{weight} kilograms = {converted} pounds")

        # Pounds → Kilograms
        elif choice == "K":
            converted = round(weight / 2.20462, 2)
            print(f"{weight} pounds = {converted} kilograms")
        else:
            print("Invalid option! Enter 'P' for pounds or 'K' for kilograms.")

        # Ask if the user wants to continue or exit
        again = input("Do you want to continue? (yes/no): ").strip().lower()
        if again == "yes":
            continue  # repeat
        elif again == "no":
            print("Thanks!")
            break
        else:
            print("Invalid input, Quitting the program .")
            break

# 3 Vowel Counter
def vowel_counter():
    while True:
        text = input("Enter a word to count vowels: ").strip()

        if not text:  # checks if input is empty
            print("Input cannot be empty")
            continue

        vowels = "aeiouAEIOU"
        count = sum(1 for char in text if char in vowels)

        print(f"Total vowels in the given text: {count}")

        again = input("Do you want to continue? (yes/no): ").strip().lower()
        if again == "yes":
            continue
        elif again == "no":
            print("Thanks!")
            break
        else:
            print("Invalid input, Quitting the program .")
            break

# 4 Average and Range Finder
def average_and_range_finder():
    while True:
        try:
            num = int(input("How many numbers do you want to enter? : "))
            if num <= 0: 
                print("Please enter a positive number.")
                continue # it will make the program to restart if the input is invalid
        except ValueError:
            print("Invalid input! Please enter a positive number.")
            continue

        numbers = []  # empty list to store the inputs

        for i in range(num): #loop to get the numbers from the user
            try:
                value = float(input(f"Enter number {i + 1}: ")) #this code will ask the user to write the input one by one
                numbers.append(value) #add each number to the list
            except ValueError:
                print("Invalid number! Please enter a numerical value.")
                break  

        if len(numbers) != num: #this code checks if the number of valid inputs matches the expected count if not it will restart the program
            continue

        avg = sum(numbers) / len(numbers) 
        rng = max(numbers) - min(numbers) 

        print(f"Average: {round(avg, 2)}, Range: {round(rng, 2)}") 
        again = input("Do you want to continue? (yes/no): ").strip().lower()
        if again == "yes":
            continue
        elif again == "no":
            print("thanks!")  
            break
        else:
            print("Invalid input, Quitting the program .")
            break

# 5 String Reverser with Word Count
def string_reverser():
    while True:
        text = input("Write a sentence to reverse: ").strip()

        if not text:
            print("Input is empty. Please try again.")
            continue

        reversed_text = text[::-1]  # Reverses the string by taking characters from the end to the start.
        words = text.split()  # splits the text into words and it will automatically ignores extra spaces
        word_count = len(words)  

        print(f"Reversed string: {reversed_text}")
        print(f"Word count: {word_count}")

        again = input("Do you want to continue? (yes/no): ").strip().lower()
        if again == "yes":
            continue
        elif again == "no":
            print("Thanks!")  
            break
        else:
            print("Invalid input , Quitting the program .")
            break

import urllib.request  #allows Python to fetch text content from a URL
# 5 Specific Word Counter
def specific_word_counter():
    specific_words = ["is", "are", "has", "have"] # List of specific words to count

    while True:
        source = input("Do you want to use a (F)ile or (U)RL? ").strip().upper() #strip() removes any spaces and upper() converts input to uppercase
        text = "" #initializes an empty string to store the text contentt

        if source == "F": #Handles the local file option
            file_path = input("Enter the path of the text file: ").strip()
            file_path = file_path.replace("\\", "/")  # fix Windows backslashes
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    text = file.read()
            except FileNotFoundError:
                print("File not found! Try again.")
                continue  
            except Exception as e:
                print(f"Error: {e}")
                continue

        elif source == "U": #this handles the url option
            url = input("Enter the URL of the webpage: ").strip()
            try:
                response = urllib.request.urlopen(url)
                text = response.read().decode("utf-8")
            except Exception as e:
                print(f"Failed to fetch URL: {e}")
                continue
        else:
            print("Invalid choice! Enter 'F' for file or 'U' for URL.")
            continue

        words_in_text = text.lower().split()
        counts = {word: words_in_text.count(word) for word in specific_words}

        print("Word counts for specific words:")
        for word, count in counts.items():
            print(f"{word}: {count}")

        again = input("Do you want to analyze another source? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thanks!")
            break

# 6 Main Menu
def main_menu():
    while True:
        print("\n--- Menu ---")
        print("1. Perfect Number Sum Calculator")
        print("2. Weight Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter")
        print("7. Quit")

        choice = input("Select a function (1-7): ").strip()
        if choice == "1":
            perfect_number_sum()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            vowel_counter()
        elif choice == "4":
            average_and_range_finder()
        elif choice == "5":
            string_reverser()
        elif choice == "6":
            specific_word_counter()
        elif choice == "7":
            print("Thanks! Quitting program.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")

# Run the program
main_menu()
