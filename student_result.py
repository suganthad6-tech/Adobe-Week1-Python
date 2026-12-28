n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)

total = sum(marks)
average = total / n

print("\n----- STUDENT RESULT -----")
print("Total Marks:", total)
print("Average:", average)

if any(mark < 35 for mark in marks):
    print("Result: FAIL")
elif average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: D")