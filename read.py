Name = ("Ali","sara","usman")
marks = (85,62,35)

def get_grade(marks):
    if marks >= 85:
        return "A"
    elif marks >= 62:
        return "B"
    elif marks >= 35:
        return "C"
    else:
        return "F"


for i in range(len(Name)):
    grade = get_grade(marks[i])
    print(f"{Name[i]} has scored {marks[i]} marks and received grade {grade}.")   