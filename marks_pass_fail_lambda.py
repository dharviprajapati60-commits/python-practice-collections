# Marks Analyzer using Lambda (Pass/Fail Count)


marks = list(map(float, input("Enter marks (space-separated): ").split()))

pass_mark = 40


count_pass = lambda m: len(list(filter(lambda x: x >= pass_mark, m)))
count_fail = lambda m: len(list(filter(lambda x: x < pass_mark, m)))


print("\n--- Result Analysis ---")
print("Marks:", marks)
print("Number of Pass Students:", count_pass(marks))
print("Number of Fail Students:", count_fail(marks))