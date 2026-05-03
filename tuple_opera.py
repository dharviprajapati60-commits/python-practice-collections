numbers=input("Enter numbers sepereted by space=")
num_tuple=tuple(map(int,numbers.split()))

print("Tuple:",num_tuple)
print("Maximum value:",max(num_tuple))
print("Minimum value:",min(num_tuple))
print("Length:",len(num_tuple))