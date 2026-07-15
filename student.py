class Student():
      total_students=0
      def __init__(self,rollno,name,marks):
            self.rollno = rollno
            self.name = name
            self.marks = marks
            self.total_student+=1
      def display(self):
            print(f"Student: Rollno: {self.rollno}, Name: {self.name}, Marks: {self.marks}")
            print(f"Grade:{Student.calculate_grade(self.marks)}")

      @staticmethod
      def calculate_grade(marks):
        if 90 <= marks <= 100:
            print("A+")
        elif 80 <=marks <= 89:
            print("A")
        elif 70 <= marks <= 79:
            print("B")
        elif 60 <=marks <= 69:
            print("C")
        elif 40 <=marks <= 59:
            print("D")
        else:
            print("FAIL")

      @classmethod
      def get_total_student(cls):
        return cls.student