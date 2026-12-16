from dataclasses import dataclass


@dataclass(frozen=True)
class Person:
    name: str
    role: str
    group: str

    @property
    def initials(self) -> str:
        return "".join(part[0].upper() for part in self.name.split()[-2:])


ADVISOR = Person("Sharifullah Ahmed", "Advisor", "Advisory")
TEAM = (
    Person("Md.Nazmul Shakib", "Structural Engineer, Founder & CEO", "Management"),
    Person("Shariful Islam Badhon", "Managing Director", "Management"),
    Person("Nur Hossain Ridoy", "Structural Engineer", "Structural"),
    Person("Md. Shakib Hossen", "Structural Engineer", "Structural"),
    Person("Gazi Md. Safi Rayhan", "Mechanical Engineer", "MEP"),
    Person("Muzahidur Rashid", "Electrical Engineer", "MEP"),
    Person("Md Tofayel Ahmed", "Quality Control Expert", "Quality Control"),
    Person("Md Shahoriar kobir", "Quality Control Expert", "Quality Control"),
)