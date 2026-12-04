# Day 17 - Program 1
# Checks if a number is prime

def is_prime(number):

    # edge case - 0, 1 and negatives are not prime
    if number < 2:
        return False

    # try dividing by every number from 2 up to number-1
    for i in range(2, number):
        if number % i == 0:
            return False

    return True


print(f"7  -> {is_prime(7)}")
print(f"10 -> {is_prime(10)}")

# edge case - numbers below 2
print(f"1  -> {is_prime(1)}")
print(f"0  -> {is_prime(0)}")

# edge case - negative numbers
print(f"-5 -> {is_prime(-5)}")
