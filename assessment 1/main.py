import csv

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
     result = min(result, options["cap"])
    return result


class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )

with open("employees.csv","r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)


for emp in employees:
    emp["salary"] = int(emp["salary"])


above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)

salaries = list(map(
    lambda emp: emp["salary"] * 1.10,
    employees
))

print("10% Raise:", salaries)




chennai_employees = list(filter(
    lambda emp: emp["city"] == "Chennai",
    employees
))

chennai_names = [
    emp["name"] for emp in chennai_employees
]

print("Chennai:", chennai_names)




print("Bonus:", bonus(10000, 0.1, 500, cap=1200))




emp1 = Employee("Arun", 30000)
print(emp1.get_details())
print("Annual Salary:", emp1.annual_salary())

manager1 = Manager("Mahesh", 80000, 5)
print(manager1.get_details())




try:
    emp2 = Employee("Test", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


test_salaries = [30000, 0, 45000, 90000, 60000]

for salary in test_salaries:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Processing salary:", salary)
