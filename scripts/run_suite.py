import sys


def run_all(namespace):
    failures = 0
    for name, func in sorted(namespace.items()):
        if name.startswith("test_") and callable(func):
            try:
                func()
                print(f"PASS {name}")
            except AssertionError as error:
                failures += 1
                print(f"FAIL {name}: {error}")
    if failures:
        print(f"{failures} test(s) failed", file=sys.stderr)
        sys.exit(1)
    print("all tests passed")
