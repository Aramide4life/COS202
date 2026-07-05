
print("      UNIVERSITY CGPA CALCULATOR")

num_courses = int(input("Enter Number of Courses: "))

total_units = 0
total_grade_points = 0

for i in range(1, num_courses + 1):
    print(f"\nCourse {i}")

    unit = int(input("Course Unit: "))
    grade = input("Grade (A-F): ").upper()

    if grade == "A":
        point = 5
    elif grade == "B":
        point = 4
    elif grade == "C":
        point = 3
    elif grade == "D":
        point = 2
    elif grade == "E":
        point = 1
    elif grade == "F":
        point = 0
    else:
        print("Invalid Grade! Grade set to F.")
        point = 0

    total_units += unit
    total_grade_points += point * unit

if total_units == 0:
    print("Cannot calculate CGPA.")
else:
    cgpa = total_grade_points / total_units

    
    print("STUDENT RESULT")
    
    
    print("Total Course Units:", total_units)
    print("Total Grade Points:", total_grade_points)
    print("CGPA: {:.2f}".format(cgpa))

    if cgpa >= 4.50:
        classification = "First Class"
    elif cgpa >= 3.50:
        classification = "Second Class Upper"
    elif cgpa >= 2.40:
        classification = "Second Class Lower"
    elif cgpa >= 1.50:
        classification = "Third Class"
    elif cgpa >= 1.00:
        classification = "Pass"
    else:
        classification = "Fail"

    print("Class of Degree:", classification)
