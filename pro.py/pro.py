# Student Grade Calculator

def calculate_grade(marks):
    average = sum(marks) / len(marks)

    if average >= 90:
        return average, "A+"
    elif average >= 75:
        return average, "A"
    elif average >= 60:
        return average, "B"
    elif average >= 40:
        return average, "C"
    else:
        return average, "Fail"


subject_marks = []

print("===== Student Grade Calculator =====")

for subject in range(1, 6):
    mark = float(input(f"Enter marks for Subject {subject}: "))
    subject_marks.append(mark)

average, grade = calculate_grade(subject_marks)

print("\n===== Result =====")
print(f"Marks Entered : {subject_marks}")
print(f"Average Marks : {average:.2f}")
print(f"Final Grade   : {grade}")