def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

numbers = []

print("Enter numbers one by one. Type 'q' to quit.")

while True:
    user_input = input("Enter a number: ")

    if user_input.lower() == 'q':
        break

    if user_input.replace('.', '', 1).isdigit():
        numbers.append(float(user_input))
    else:
        print("Invalid input. Please enter a number.")

if numbers:
    average = calculate_average(numbers)
    print(f"Average of the numbers: {average}")
else:
    print("No numbers were entered.")
