class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        
        
class Employee(Person):
    def __init__(self, name, age, gender, job, salary):
        self.job = job
        self.salary = salary
        
        Person.__init__(self, name, age, gender)
        

a = Employee("Keit", 21, "Male", "Delivery guy", 1500)
print("Name:", a.name,"Age:", a.age, "Gender:", a.gender, "Occupation:", a.job, "Total Salary:", a.salary)
