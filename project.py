# Simple Number Analyzer Program
# This program asks the user for a number and analyzes it.

def analyze_number(n):
    if n > 0:
        return "Your number is positive."
    elif n < 0:
        return "Your number is negative."
    else:
        return "Your number is zero."

print("Welcome to the Number Analyzer!")
user_input = float(input("Enter any number: "))
result = analyze_number(user_input)
print(result)
