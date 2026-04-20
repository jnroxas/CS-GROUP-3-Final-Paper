from re import match
import sys


TotalScoreFA = 0
TotalMaxFA = 0
TotalMaxAA = 0
TotalScoreAA = 0
TotalScoreLT = 0
TotalMaxLT = 0
TotalMaxPE = 0
TotalScorePE = 0
student = input("Enter student name (Surname, First name M.I.): ")
print("""Subjects:
1. ADTech 2
2. Computer Science 2      
3. Earth Science 1
4. English 2
5. Filipino 2
6. Math 2
7. PE 2
8. Health 2
9. Music 2
10. Social Science 2
11. Math 3
12. Physics 1
13. Chemistry 1
14. Biology 1
      """)
number = int(input("Enter subject to grade: "))
while number < 1 or number > 14:
    print("Invalid subject number. Please enter a number between 1 and 14.")
    number = int(input("Enter subject to grade: "))
match number:
    case 1:
        print("Subject: ADTech 2")
    case 2:
        print("Subject: Computer Science 2")
    case 3:
        print("Subject: Earth Science 1")
    case 4:
        print("Subject: English 2")
    case 5:
        print("Subject: Filipino 2")
    case 6:
        print("Subject: Math 2")
    case 7:
        print("Subject: PE 2")
    case 8:
        print("Subject: Health 2")
    case 9:
        print("Subject: Music 2")
    case 10:
        print("Subject: Social Science 2")
    case 11:
        print("Subject: Math 3")
    case 12:
        print("Subject: Physics 1")
    case 13:
        print("Subject: Chemistry 1")
    case 14:
        print("Subject: Biology 1")

subjects = [
    "",  # index 0
    "ADTech 2",
    "Computer Science 2",
    "Earth Science 1",
    "English 2",
    "Filipino 2",
    "Math 2",
    "PE 2",
    "Health 2",
    "Music 2",
    "Social Science 2",
    "Math 3",
    "Physics 1",
    "Chemistry 1",
    "Biology 1"
]
subject_name = subjects[number]

numFA = int(input("""
Enter # of Formative Assessments:  """))
while numFA < 1 or numFA > 10:
    print("Invalid number of Formative Assessments. Please enter a number between 1 and 10.")
    numFA = int(input("Enter # of Formative Assessments:  "))

for i in range(numFA):
    faScore = int(input(f"Enter score for Formative Assessment {i+1}: "))
    faMax = int(input(f"Enter maximum score for Formative Assessment {i+1}: "))
    TotalScoreFA = TotalScoreFA + faScore
    TotalMaxFA = TotalMaxFA + faMax

numAA = int(input("""
Enter # of Alternative Assessments:  """))
while numAA < 1 or numAA > 10:
    print("Invalid number of Alternative Assessments. Please enter a number between 1 and 10.")
    numAA = int(input("Enter # of Alternative Assessments:  "))
for i in range(numAA):
    aaScore = int(input(f"Enter score for Alternative Assessment {i+1}: "))
    aaMax = int(input(f"Enter maximum score for Alternative Assessment {i+1}: "))
    TotalScoreAA = TotalScoreAA + aaScore
    TotalMaxAA = TotalMaxAA + aaMax

if number in [2,3,4,5,6,10,11,12,13,14]:
    numLT = int(input("""
Enter # of Long Tests:  """))
    while numLT < 1 or numLT > 10:
        print("Invalid number of Long Tests. Please enter a number between 1 and 10.")
        numLT = int(input("Enter # of Long Tests:  "))
    for i in range(numLT):
        ltScore = int(input(f"Enter score for Long Test {i+1}: "))
        ltMax = int(input(f"Enter maximum score for Long Test {i+1}: "))
        TotalScoreLT = TotalScoreLT + ltScore
        TotalMaxLT = TotalMaxLT + ltMax

    numPE = int(input("""
Enter # of Periodical Exams: """))
    while numPE < 1 or numPE > 10:
        print("Invalid number of Periodical Exams. Please enter a number between 1 and 10.")
        numPE = int(input("Enter # of Periodical Exams:  "))
    for i in range(numPE):
        peScore = int(input(f"Enter score for Periodical Exam {i+1}: "))
        peMax = int(input(f"Enter maximum score for Periodical Exam {i+1}: "))
        TotalScorePE = TotalScorePE + peScore
        TotalMaxPE = TotalMaxPE + peMax

if TotalMaxFA > 0:
    perFA = (TotalScoreFA / TotalMaxFA) * 100
    perFA = min(100, perFA)
else:
    perFA = 0

if TotalMaxAA > 0:
    perAA = (TotalScoreAA / TotalMaxAA) * 100
    perAA = min(100, perAA)
else:
    perAA = 0

if number in [2,3,4,5,6,10,11,12,13,14]:
    if TotalMaxLT > 0:
        perLT = (TotalScoreLT / TotalMaxLT) * 100
        perLT = min(100, perLT)
    else:
        perLT = 0
    if TotalMaxPE > 0:
        perPE = (TotalScorePE / TotalMaxPE) * 100
        perPE = min(100, perPE)
    else:
        perPE = 0
    wsFA = perFA * 0.3
    wsAA = perAA * 0.15
    wsLT = perLT * 0.3
    wsPE = perPE * 0.25
    initialGrade = wsFA + wsAA + wsLT + wsPE
elif number in [1,7,8,9]:
    wsFA = perFA * 0.3
    wsAA = perAA * 0.7
    wsLT = 0
    wsPE = 0
    initialGrade = wsFA + wsAA + wsLT + wsPE

if initialGrade >= 96 and initialGrade <= 100:
    pisayGrade = "1.00"
elif initialGrade >= 90:
    pisayGrade = "1.25"
elif initialGrade >= 84:
    pisayGrade = "1.50"
elif initialGrade >= 78:
    pisayGrade = "1.75"
elif initialGrade >= 72:
    pisayGrade = "2.00"
elif initialGrade >= 66:
    pisayGrade = "2.25"
elif initialGrade >= 60:
    pisayGrade = "2.50"
elif initialGrade >= 55:
    pisayGrade = "2.75"
elif initialGrade >= 50:
    pisayGrade = "3.00"
elif initialGrade >= 40:
    pisayGrade = "4.00"
elif initialGrade >= 0 and initialGrade < 40:
    pisayGrade = "5.00"
else:
    print("Invalid initial grade")
    sys.exit()


if number in [2,3,4,5,6,10,11,12,13,14]:
    print(f"""
=====GRADE OF {student} in {subject_name}=====
FAs percentage score: {perFA:.2f}%
AAs percentage score: {perAA:.2f}%
LTs percentage score: {perLT:.2f}%
PEs percentage score: {perPE:.2f}%
                  
Initial Grade: {initialGrade:.2f}
Pisay Grade: {pisayGrade}""")
elif number in [1,7,8,9]:
    print(f"""
=====GRADE OF {student} in {subject_name}=====
FAs percentage score: {perFA:.2f}%
AAs percentage score: {perAA:.2f}%
                  
Initial Grade: {initialGrade:.2f}
Pisay Grade: {pisayGrade}""")