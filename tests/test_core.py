from observability_py_platform.core import health_check


def test_health_check():
    assert health_check()["status"] == "ok"
