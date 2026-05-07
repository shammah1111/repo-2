def main():
    print("Welcome to a simple Python program!")
    name = input("What is your name? ")
    age = input("How old are you? ")

    try:
        age_num = int(age)
        print(f"Hello, {name}! You are {age_num} years old.")
        print(f"In 5 years, you will be {age_num + 5} years old.")
    except ValueError:
        print("Please enter a valid number for your age.")


if __name__ == "__main__":
    main()
