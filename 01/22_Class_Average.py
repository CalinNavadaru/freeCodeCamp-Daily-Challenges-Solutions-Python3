from collections import OrderedDict

SCORE_LETTER_GRADE = OrderedDict({
    "A+": (97, 101),
    "A": (93, 97),
    "A-": (90, 93),
    "B+": (87, 90),
    "B": (83, 87),
    "B-": (80, 83),
    "C+": (77, 80),
    "C": (73, 77),
    "C-": (70, 73),
    "D+": (67, 70),
    "D": (63, 67),
    "D-": (60, 63),
    "F": (0, 60),
})


def get_letter_grade(grade: float) -> str:
    for letter, scores in SCORE_LETTER_GRADE.items():
        if scores[0] <= grade < scores[1]:
            return letter
    return ""


def get_average_grade(scores: list[int]) -> str:
    avg = sum(scores) / len(scores)
    return get_letter_grade(avg)
