#!/usr/bin/env python3
import importlib.util
import sys
import tempfile
from pathlib import Path


def _load_runner():
    spec = importlib.util.spec_from_file_location("run_suite", "scripts/run_suite.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _has_main_block(code):
    runner = _load_runner()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test_fixture.py"
        path.write_text(code)
        return runner._has_main_block(path)


def test_valid_guard_and_call_accepted():
    assert _has_main_block(
        "def test_x():\n    assert True\nif __name__ == \"__main__\":\n    test_x()\n"
    )


def test_valid_guard_with_loop_accepted():
    assert _has_main_block(
        "def test_x():\n    assert True\n"
        "if __name__ == \"__main__\":\n    for t in [test_x]:\n        t()\n"
    )


def test_pass_only_guard_rejected():
    assert not _has_main_block(
        "def test_x():\n    assert True\nif __name__ == \"__main__\":\n    pass\n"
    )


def test_non_main_guard_rejected():
    assert not _has_main_block(
        "def test_x():\n    assert True\nif __name__ == \"not_main\":\n    test_x()\n"
    )


def test_nested_function_bypass_rejected():
    assert not _has_main_block(
        "def test_fail():\n    assert False\n"
        'if __name__ == "__main__":\n    def helper():\n        test_fail()\n    pass\n'
    )


def test_class_method_bypass_rejected():
    assert not _has_main_block(
        "def test_fail():\n    assert False\n"
        'if __name__ == "__main__":\n    class C:\n        def m(self):\n            test_fail()\n    pass\n'
    )


def test_no_guard_rejected():
    assert not _has_main_block("def test_x():\n    assert True\n")


def main():
    tests = [
        test_valid_guard_and_call_accepted,
        test_valid_guard_with_loop_accepted,
        test_pass_only_guard_rejected,
        test_non_main_guard_rejected,
        test_nested_function_bypass_rejected,
        test_class_method_bypass_rejected,
        test_no_guard_rejected,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} tests passed")
    return 0 if passed == len(tests) else 1


if __name__ == "__main__":
    sys.exit(main())

