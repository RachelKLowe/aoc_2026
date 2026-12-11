import day1

def test_sample_data_part_1():
    data = open("src/day1/sample_data").readlines()
    data = [int(x.strip()) for x in data]  # Convert strings to integers
    assert day1.solve(data, sort_direction="Part 1") == 186276

def test_sample_data_part_2():
    data = open("src/day1/sample_data").readlines()
    data = [int(x.strip()) for x in data]  # Convert strings to integers
    assert day1.solve(data, sort_direction="Part 2") == 193050