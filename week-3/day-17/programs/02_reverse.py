# Day 17 - Program 2
# Reverses a list without using reverse()

def reverse_list(items):
    new_list = []

    # put each item at the front of the new list
    for item in items:
        new_list = [item] + new_list

    return new_list


print(reverse_list([1, 2, 3]))

# edge case - empty list
print(reverse_list([]))

# edge case - only one item
print(reverse_list([5]))
