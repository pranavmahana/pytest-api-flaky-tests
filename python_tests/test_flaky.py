import pytest
from flaky import find_flaky


@pytest.mark.parametrize("results, expected", [
    ([], []),
    ([("login", "pass"), ("login", "fail")], ["login"]),
    ([("login", "fail"), ("login", "fail")], []),
    ([("a", "pass"), ("b", "fail"), ("a", "skip")], []),
])
def test_find_flaky(results, expected):
    assert find_flaky(results) == expected
