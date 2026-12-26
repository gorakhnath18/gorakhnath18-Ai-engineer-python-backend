# Subject-wise marks calculator

subjects = ["Maths", "Science", "English", "History", "Computer"]
marks = []

for subject in subjects:
    mark = int(input(f"Enter marks for {subject}: "))
    marks.append(mark)

total_marks = sum(marks)
percentage = total_marks / len(subjects)

print("\nSubject-wise marks")
for subject, mark in zip(subjects, marks):
    status = "Pass" if mark >= 40 else "Fail"
    print(f"{subject}: {mark} - {status}")

print(f"\nTotal: {total_marks}/{len(subjects) * 100}")
print(f"Percentage: {percentage:.2f}%")

if all(mark >= 40 for mark in marks):
    print("Overall Result: PASS")
else:
    print("Overall Result: FAIL")
