name = input("Enter student name: ")

mark1 = float(input("Enter subject 1 marks: "))
mark2 = float(input("Enter subject 2 marks: "))
mark3 = float(input("Enter subject 3 marks: "))
mark4 = float(input("Enter subject 4 marks: "))
mark5 = float(input("Enter subject 5 marks: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5

print("\nStudent Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")
