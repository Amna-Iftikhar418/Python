class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Amna", 20)
print(s1.name, s1.age)



class Student:
    school = "ABC"

    @classmethod
    def change_school(cls, name):
        cls.school = name


if __name__ == "__main__":
    s1 = Student()
    s2 = Student()

    print("Before change:")
    print(s1.school)
    print(s2.school)

    Student.change_school("XYZ")

    print("\nAfter change:")
    print(s1.school)
    print(s2.school)


class Programmer():
    company="Microsoft"

    def __init__(self,name,salary,postalcode):
        self.name=name
        self.salary=salary
        self.postalcode=postalcode
        print("Hello i am a constructor")

if __name__=="__main__":
    p1=Programmer("anaya","45000","54000")
    p2=Programmer("hina","57676","540000")
    print(f"Company name: {p1.company}")
    print(f"{p1.name.capitalize()},{p1.salary},{p1.postalcode}")


    
    class Calculator():
        def __init__(self,n):
            self.n=n

        def square(self):
            print(f"The square is {self.n*self.n}")
        
        def sum(self):
            print(f"The sum is {self.n+self.n}")

        def squareroot(self):
            print(f"The square root is {self.n**1/2}")
        
        def division(self):
            print(f"The division is {self.n/self.n}")

if __name__=="__main__":
    c1=Calculator(4)
    c1.square()
    c1.sum()
    c1.squareroot()
    c1.division()


class Value:
    a=6

v1=Value()
print(v1.a)
v1.a=11
print(v1.a)
print(Value.a)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_string(cls, data):
        name, marks = data.split("-")
        return cls(name, int(marks))


if __name__ == "__main__":
    s1 = Student.from_string("Amna-95")
    print(s1.name)
    print(s1.marks)


class Student:
    school = "ABC School"  # class variable

    def __init__(self, name):
        Name=self.name=name
        print(f"{Name}")

s=Student("Amna")
print(s.school)