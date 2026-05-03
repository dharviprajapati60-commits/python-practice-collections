numbers=input("Enter numbers sepereted by space=")
num_list=list(map(int,numbers.split()))
sorted_list=sorted(num_list,key=lambda x:x)
print("sorted list:",sorted_list)