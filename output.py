from baml_client.types import CriterionGrade, MatchVerdict

def grading(graded: list[CriterionGrade]) -> None:
    for grade in graded:
        if grade.verdict == MatchVerdict.MATCHED:
            print("Matched:", grade.explanation)

        elif grade.verdict == MatchVerdict.PARTIAL:
            print("Partially matched:", grade.explanation)

        elif grade.verdict == MatchVerdict.NO_EVIDENCE:
            print("No evidence:", grade.explanation)

        elif grade.verdict == MatchVerdict.EXPLICIT_CONFLICT:
            print("Conflict:", grade.explanation)

    matched = sum(grade.verdict == MatchVerdict.MATCHED for grade in graded)
    total = 0
    for verdict in MatchVerdict:
        count = sum(grade.verdict == verdict for grade in graded)
        print(f"{verdict.value}: {count}")
        total += count
    if total != 0:
        print(f"MATCHED/TOTAL: {matched}/{total}")
    else:
        print("Total was 0")
    

