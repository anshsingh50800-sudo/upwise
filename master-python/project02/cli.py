from store import Student, StudentStore

def main():
    store = StudentStore()
    menu = "a/e/s/d/l/q > "   # add/edit/.../quit
    while (cmd := input(menu).strip().lower()) != "q":
        try:
            if cmd == "a":
                row = input("  roll,name,course,marks: ")
                roll, name, course, marks = row.split(",")
                store.add(Student(int(roll), name.title(),
                                  course, float(marks)))
            elif cmd == "e":
                r, mk = input("  roll,marks: ").split(",")
                store.edit(int(r), marks=float(mk))
            elif cmd == "s":
                for s in store.search(input("  find: ")):
                    print("  ", s)
            elif cmd == "d":
                store.delete(int(input("  roll: ")))
            elif cmd == "l":
                for s in sorted(store.students.values(),
                                key=lambda s: -s.marks):
                    print("  ", s.roll, s.name, s.marks)
        except ValueError as e:
            print("  ✗ invalid:", e)
        except KeyError:
            print("  ✗ no such roll number")

if __name__ == "__main__":
    main()
