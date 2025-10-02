# Create a student class takes name and marks of 3 subjects as argument in constructor
class Student :
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total_marks(self):
        sum = 0
        for mark in self.marks:
            sum += mark
        return sum

    def average_marks(self):
        return self.total_marks() / 3

    def grade(self):
        avg = self.average_marks()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'
# create an instance of Student class
student1 = Student("Alice", [85, 90, 78])
print(f"Student Name: {student1.name}")
print(f"Total Marks: {student1.total_marks()}")
print(f"Average Marks: {student1.average_marks()}")
print(f"Grade: {student1.grade()}")