from operator import attrgetter

class Student : 
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age 
        self.grade = grade 
    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age}, grade={self.grade!r})"


students = [
    Student('jane', 22, 'A'),
    Student('dave', 32, 'B'),
    Student('sally', 17, 'B'),
]

result = sorted(students, key=attrgetter('age'))
print(result)