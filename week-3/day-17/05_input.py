# Day 17 - Program 5
# Takes a number from the user and doubles it
# Uses try/except to handle bad input

try:
    text = input("Enter a number: ")

    # int() will fail if the text is not a number
    number = int(text)

    print(number * 2)

# edge case - the user typed something that is not a number
except ValueError:
    print("That was not a number")

# this runs whether it worked or not
finally:
    print("Done")
