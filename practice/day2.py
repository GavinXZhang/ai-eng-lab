from dataclasses import dataclass


@dataclass
class EvalCase:
    query: str
    expected: str
    passed: bool = False


f = EvalCase("Test", "Love")
g = EvalCase("List", "Num", True)
h = EvalCase("Test", "Love")

print(f == h)


def saves_cases(cases: list[EvalCase]) -> None:
    with open("cases.txt", "w") as f:
        for case in cases:
            f.write(case.query + "\n")


d = saves_cases([f, g])
print(open("cases.txt").read())
print(d)


def make_case(query: str, expected: str = ""):
    if not query:
        raise ValueError()
    return EvalCase(query, expected)
