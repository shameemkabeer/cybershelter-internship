# Day 17 - Program 4
# Rewrites the prime finder using a list comprehension

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True


# the old way - using a for loop
def find_primes_loop(numbers):
    primes = []
    for n in numbers:
        if is_prime(n):
            primes.append(n)
    return primes


# the new way - the same thing as a list comprehension
def find_primes_comp(numbers):
    return [n for n in numbers if is_prime(n)]


# both lines should print the same thing
print(find_primes_loop([1, 2, 3, 4, 5, 6, 7]))
print(find_primes_comp([1, 2, 3, 4, 5, 6, 7]))

# edge case - empty list
print(find_primes_comp([]))

# edge case - no primes in the list
print(find_primes_comp([4, 6, 8]))
