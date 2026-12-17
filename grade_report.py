def grade_report(score):
    if score >= 90:
        return "A"
    elif score >=80 and score <= 89:
        return "B"
    elif score >= 70 and score <= 79:
        return "C"
    elif score >= 60 and score <= 69:
            return "D"
    elif score < 60:
            return "F"
    
    













def test_returns_A_if_score_is_more_than_90():
    assert grade_report(91) == "A"
def test_returns_A_if_score_is_equal_to_90():
    assert grade_report(90) == "A"
def test_returns_B_if_score_more_than_80():
    assert grade_report(82) == "B"
def test_returns_B_if_score_is_equal_to_80():
    assert grade_report(80) == "B"
def test_returns_B_if_score_is_less_than_89():
    assert grade_report(88) == "B"
def test_returns_C_if_score_is_more_than_70():
    assert grade_report(71) == "C"
def test_returns_C_if_score_is_equal_to_70():
    assert grade_report(70) == "C"
def test_returns_C_if_score_is_less_than_79():
    assert grade_report(77) == "C"
def test_returns_D_if_score_is_less_than_69():
    assert grade_report(68) == "D"
def test_returns_D_if_score_is_more_than_60():
    assert grade_report(61) == "D"
def test_returns_D_if_score_is_equal_to_60():
    assert grade_report(60) == "D"
def test_returns_F_if_score_is_less_than_60():
    assert grade_report(55) == "F"



