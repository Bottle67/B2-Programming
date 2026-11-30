"""
Filename: Factorial Calculator.py
Author: <Trejo Young, Brian>
Created: <11/30/2026>
Instructor: Burgess
"""


def n_fibonacci():
    # Write your code here
    x = 0
    y = 1
    n = int(input("Input a non-negative whole number "))

    for _ in range(n):
        print(x)
        x, y = y, x+y




# You should not need to change any code below this point
def main():
    print("This program displays the standard Fibonacci sequence that is n elements long.")
    running = "y"
    while running == "y":
        n_fibonacci()
        running = input("Print another sequence? (y/N)\n").lower()
    print("Thank you for using this standard Fibonacci sequence printer!")


if __name__ == "__main__":
    main()