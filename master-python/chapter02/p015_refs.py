marks = [70, 85]
alias, copy = marks, marks.copy()
alias.append(90)
print(marks, copy, marks is alias)
