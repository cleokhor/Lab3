import Lab2.bmi as bmi

def test_bmi_under_weight():
    # BMI < 18.5
    result = bmi.calculate_bmi(1.7, 45)
    assert (result == -1)

def test_bmi_normal_weight():
    # 18.5 ≤ BMI ≤ 25.0
    result = bmi.calculate_bmi(1.7, 65)
    assert (result == 0)

def test_bmi_over_weight():
    # BMI > 25.0
    result = bmi.calculate_bmi(1.7, 90)
    assert (result == 1)