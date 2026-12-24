import ast
import subprocess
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


def _has_execution(body_nodes):
    stack = list(body_nodes)
    while stack:
        node = stack.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            continue
        if isinstance(node, (ast.Call, ast.For, ast.AsyncFor)):
            return True
        stack.extend(ast.iter_child_nodes(node))
    return False


def _has_main_block(path):
    import ast
    import pathlib

    tree = ast.parse(pathlib.Path(path).read_text())
    for node in tree.body:
        if not (
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Compare)
            and isinstance(node.test.left, ast.Name)
            and node.test.left.id == "__name__"
        ):
            continue
        right = node.test.comparators[0] if node.test.comparators else None
        if not (isinstance(right, ast.Constant) and right.value == "__main__"):
            continue
        return _has_execution(node.body)
    return False


def run_files():
    import pathlib

    files = sorted(pathlib.Path("scripts").glob("test_*.py"))
    if not files:
        print("no test files found", file=sys.stderr)
        sys.exit(1)
    failed = 0
    for path in files:
        if not _has_main_block(path):
            print(f"FAIL {path}: no __main__ block; cannot run its tests", file=sys.stderr)
            failed += 1
            continue
        result = subprocess.run(
            ["python3", str(path)],
            capture_output=True,
            text=True,
        )
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        if result.returncode != 0:
            failed += 1
    if failed:
        print(f"{failed} test file(s) failed", file=sys.stderr)
        sys.exit(1)
    print(f"all {len(files)} test files passed")


if __name__ == "__main__":
    run_files()
