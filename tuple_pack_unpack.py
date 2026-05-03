# Tuple Packing and Unpacking - Student Data


name = input("Enter student name: ")
age = int(input("Enter student age: "))
marks = float(input("Enter student marks: "))


student = (name, age, marks)

print("\nPacked Tuple:", student)


s_name, s_age, s_marks = student

print("\nUnpacked Data:")
print("Name:", s_name)
print("Age:", s_age)
print("Marks:", s_marks)