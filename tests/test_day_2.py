import pytest

import day2

@pytest.mark.parametrize(
    "program, expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_sample_data_part_1(program, expected):
    assert day2.solve(program) == expected

@pytest.mark.parametrize(
    "program, expected",
    [
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
    ]
)
def test_reorder(program, expected):
    assert day2.reorder(program) == expected