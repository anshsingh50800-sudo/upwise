import json
from dataclasses import dataclass, asdict
from pathlib import Path

@dataclass
class Student:
    roll: int
    name: str
    course: str
    marks: float

class StudentStore:
    """Students in a dict, mirrored to a JSON file."""
    def __init__(self, path="students.json"):
        self.path = Path(path)
        self.students: dict[int, Student] = {}
        if self.path.exists():
            for row in json.loads(self.path.read_text()):
                self.students[row["roll"]] = Student(**row)

    def save(self):
        rows = [asdict(s) for s in self.students.values()]
        self.path.write_text(json.dumps(rows, indent=2))

    def add(self, s: Student):
        if s.roll in self.students:
            raise ValueError(f"roll {s.roll} exists")
        if not 0 <= s.marks <= 100:
            raise ValueError("marks must be 0-100")
        self.students[s.roll] = s
        self.save()

    def edit(self, roll: int, **changes):
        student = self.students[roll]   # KeyError if absent
        for field, value in changes.items():
            setattr(student, field, value)
        self.save()

    def delete(self, roll: int):
        del self.students[roll]             # KeyError if missing
        self.save()

    def search(self, text: str) -> list[Student]:
        t = text.lower()
        return [s for s in self.students.values()
                if t in f"{s.name} {s.course}".lower()]
