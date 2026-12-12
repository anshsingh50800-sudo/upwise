from datetime import date

class Student:
    def __init__(self, name, born):
        self.name, self.born = name, born

    @classmethod
    def from_csv(cls, line):         # alternative constructor
        name, year = line.split(",")
        return cls(name.strip(), int(year))

    @staticmethod
    def is_valid_year(year):         # utility, no self/cls
        return 1900 < year <= date.today().year

    def age_in(self, year):          # normal instance method
        return year - self.born

s = Student.from_csv("Meera, 2004")
print(s.name, s.age_in(2026), Student.is_valid_year(1850))
