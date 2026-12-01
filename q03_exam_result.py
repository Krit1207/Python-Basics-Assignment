# Q3: Read subject marks and calculate the exam result.

subjects = ["Nepali", "English", "Maths", "Science", "Computer"]
total_points = 0.0
ng_count = 0

for subject in subjects:
    marks = int(input(f"{subject} marks: "))

    if marks >= 90:
        grade, grade_point = "A+", 4.0
    elif marks >= 80:
        grade, grade_point = "A", 3.6
    elif marks >= 70:
        grade, grade_point = "B+", 3.2
    elif marks >= 60:
        grade, grade_point = "B", 2.8
    elif marks >= 50:
        grade, grade_point = "C+", 2.4
    elif marks >= 40:
        grade, grade_point = "C", 2.0
    elif marks >= 35:
        grade, grade_point = "D", 1.6
    else:
        grade, grade_point = "NG", 0.0

    print(f"   {subject:<9} grade {grade:<2} point {grade_point:.1f}")
    total_points += grade_point

    if grade == "NG":
        ng_count += 1

    gpa = total_points / len(subjects)

    if ng_count > 0:
        subject_label = "subject" if ng_count == 1 else "subjects"
        print(f"Not Graded in {ng_count} {subject_label}.")
    else:
     if gpa >= 3.6:
        overall_grade = "A+"
     elif gpa >= 3.2:
        overall_grade = "A"
     elif gpa >= 2.8:
        overall_grade = "B+"
     elif gpa >= 2.4:
        overall_grade = "B"
     elif gpa >= 2.0:
        overall_grade = "C+"
     elif gpa >= 1.6:
        overall_grade = "C"
     else:
        overall_grade = "D"

     print(f"GPA: {gpa:.2f} Overall grade: {overall_grade}")