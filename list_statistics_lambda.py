# List Statistics using Lambda


numbers = list(map(int, input("Enter numbers separated by space: ").split()))


find_sum = lambda lst: sum(lst)
find_max = lambda lst: max(lst)
find_min = lambda lst: min(lst)


print("Sum:", find_sum(numbers))
print("Maximum:", find_max(numbers))
print("Minimum:", find_min(numbers))