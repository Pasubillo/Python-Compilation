from dataclasses import dataclass

@dataclass
class Student:
    name: str
    grade: float

    def display(self) -> None:
        print(f"{self.name} | Grade: {self.grade:.1f}")

def main():
    student = Student("Jordan", 92.5)
    student.display()

if __name__ == "__main__":
    main()
