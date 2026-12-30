class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def check_result(self):
        if self.__marks>=40:
            return "Passed"
        else:
            return "Failed"

    def get_grades(self):
        if self.__marks>=90:
            return "A"
        elif 75<=self.__marks<=89:
            return "B"
        elif 40<=self.__marks<=74:
            return "C"
        else:
            return "F"


    def get_marks(self):
        return self.__marks

    def set_marks(self,new_marks):
        if new_marks<0 or new_marks>100:
            print("Invalid Marks")
        else:
            self.__marks=new_marks

s1=Student("Naitik",89)
s2=Student("Aditi",90)
s3=Student("Pooja",35)

print("Name",s1.name,"\nMarks:",s1.get_marks(),"\nResult:",s1.check_result(),"\nGrades:",s1.get_grades())
print("\nName",s2.name,"\nMarks:",s2.get_marks(),"\nResult:",s2.check_result(),"\nGrades:",s2.get_grades())
print("\nName",s3.name,"\nMarks:",s3.get_marks(),"\nResult:",s3.check_result(),"\nGrades:",s3.get_grades())
