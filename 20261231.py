def sumbit_assignment(on_time, late_min, has_comment, penalty):
    score = 100

    # 1. 지각 감점
    if not on_time:
        if late_min <= 10:
            score = score - 10
        elif late_min <= 60:
            score = score - 20
        else:
            score = score - 30

    # 2. 주석이 없으면 감점
    if not has_comment:
        score = score - 10

    # 3. 추가 감점 (최대 10점)
    if penalty > 10:
        penalty = 10
    score = score - penalty

    # 4. 점수를 등급으로 변환
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


print(sumbit_assignment(True, 0, True, 8))        # 92점 → A
print(sumbit_assignment(False, 5, True, 5))       # 85점 → B
print(sumbit_assignment(False, 30, True, 5))      # 75점 → C
print(sumbit_assignment(False, 30, False, 5))     # 65점 → D
print(sumbit_assignment(False, 90, False, 10))    # 50점 → F
