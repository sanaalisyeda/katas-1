def check_students(students, cohort):
    if students[0]["cohort"] == cohort:
        return True
    else:
        return False








def test_return_true_if_student_in_cohort():
    assert check_students([{"name": "Ben", "cohort": "October"}], "October") == True
def test_return_false_if_student_not_in_cohort():
    assert check_students([{"name": "Ben", "cohort": "October"}], "July") == False