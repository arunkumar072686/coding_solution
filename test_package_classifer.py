from package_classifer import package_sorter

def test_standard_package():
    assert package_sorter(50, 40, 30, 5) == "STANDARD"

def test_bulky_by_volume():
    assert package_sorter(200, 200, 200, 10) == "SPECIAL"

def test_bulky_by_dimension():
    assert package_sorter(150, 20, 20, 10) == "SPECIAL"

def test_heavy_package():
    assert package_sorter(30, 30, 30, 25) == "SPECIAL"

def test_rejected_heavy_and_bulky():
    assert package_sorter(200, 200, 200, 30) == "REJECTED"

def test_edge_cases():
    assert package_sorter(100, 100, 100, 19) == "SPECIAL"
    assert package_sorter(40, 40, 40, 20) == "SPECIAL"
    assert package_sorter(150, 40, 40, 21) == "REJECTED"