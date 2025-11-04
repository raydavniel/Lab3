import ET0735_Lab2.bmi as bmi


def test_bmi_normal_weight():
    test_height = 1.7
    test_weight = 60
    expected_result = 0

    result_normal = bmi.BMIcalculator(test_height, test_weight)

    assert result_normal == expected_result

def test_bmi_overweight():
    test_height = 1.7
    test_weight = 110
    expected_result = 1

    result_overweight = bmi.BMIcalculator(test_height, test_weight)

    assert result_overweight == expected_result
    
def test_bmi_underweight():
    test_height = 1.7
    test_weight = 30
    expected_result = -1

    result_underweight = bmi.BMIcalculator(test_height, test_weight)

    assert result_underweight == expected_result