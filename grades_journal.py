# Class grades journal 
# Enter grades from 1 to 5,enter 0 to finish 
def show_statistics(grades):
    print(grades)
    print("Number of grades:",len(grades))
    print("Highest grade:",max(grades))
    print("Lowest grade:",min(grades))
    print("Average of grades is:",round(sum(grades)/len(grades),2))
    print("The number of 5: ",grades.count(5))
    print("The number of 2: ",grades.count(2))
a=int(input("Enter a grade: "))
grades=[]
while a!=0:
    if a<1 or a>5:
        print("Wrong grade")
    else:
        grades.append(a)
    a=int(input("Enter a grade: "))
if len(grades)==0:
    print("No grades")
else:
    show_statistics(grades)
