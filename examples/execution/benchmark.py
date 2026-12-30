"""Local execution bug demonstrations and a single-function repair benchmark."""

import argparse
import inspect
import json
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

import broken
import repaired
from checks import TASKS


def encode(value):
    # Distinguish integers from booleans and ignore dictionary insertion order.
    return json.dumps(value, sort_keys=True, allow_nan=False)


def demo():
    for name, task in TASKS.items():
        args, expected = task.vectors[0]
        before = getattr(broken, name)(*args)
        after = getattr(repaired, name)(*args)
        if encode(before) == encode(expected) or encode(after) != encode(expected):
            raise RuntimeError(f"Invalid demonstration for {name}")
        print(f"{name} — {task.title}")
        print(f"  inputs   {encode(args)}")
        print(f"  broken   {encode(before)}")
        print(f"  expected {encode(expected)}")
        print(f"  repaired {encode(after)}")


def pack(name, folder):
    task = TASKS[name]
    args, expected = task.vectors[0]
    folder.mkdir()
    (folder / "candidate.py").write_text(
        inspect.getsource(getattr(broken, name)), encoding="utf-8"
    )
    (folder / "README.md").write_text(
        f"# {task.title}\n\n"
        "Repair the function in `candidate.py` without changing its signature.\n"
        "Use only the Python standard library. Return the specified value without\n"
        "printing, reading files, using the network or changing the arguments.\n"
        "Use integers for quantities and amounts. Assume valid inputs.\n\n"
        + textwrap.fill(task.contract.strip(), 78)
        + "\n\nRun `python3 sample.py` for the visible example. "
        "The evaluator also checks unseen inputs.\n",
        encoding="utf-8",
    )
    (folder / "sample.py").write_text(
        f"from candidate import {name}\n\n"
        f"actual = {name}(*{args!r})\n"
        f"expected = {expected!r}\n"
        "if actual != expected:\n"
        '    raise SystemExit(f"Expected {expected!r}, received {actual!r}")\n'
        'print("Sample passed")\n',
        encoding="utf-8",
    )


# No expected values are passed to the child. This process boundary is not a sandbox.
RUNNER = """
import json, runpy, sys
name, args = json.load(sys.stdin)
before = json.dumps(args)
fn = runpy.run_path("candidate.py")[name]
answer = fn(*args)
if json.dumps(args) != before:
    raise ValueError("input mutated")
print(json.dumps(answer, allow_nan=False))
"""


def grade(name, candidate):
    task = TASKS[name]
    source = candidate.read_bytes()
    results = []
    for i, (args, expected) in enumerate(task.vectors):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "candidate.py").write_bytes(source)
            try:
                run = subprocess.run(
                    [sys.executable, "-I", "-B", "-c", RUNNER],
                    cwd=tmp,
                    check=False,
                    input=encode([name, args]),
                    text=True,
                    capture_output=True,
                    timeout=3,
                )
                if run.returncode:
                    status = "execution error"
                elif encode(json.loads(run.stdout)) == encode(expected):
                    status = "pass"
                else:
                    status = "wrong result"
            except subprocess.TimeoutExpired:
                status = "timeout"
            except (ValueError, RecursionError):
                status = "invalid output"
        results.append(status)
        print("sample" if i == 0 else f"held-out {i}", status)
    print(f"{name}: {results.count('pass')}/{len(results)} passed")
    return all(status == "pass" for status in results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("demo", help="show each failure and repair")
    for action, label in [("pack", "new_directory"), ("grade", "candidate_file")]:
        command = commands.add_parser(action)
        command.add_argument("name", choices=TASKS)
        command.add_argument("path", type=Path, metavar=label)
    args = parser.parse_args()
    if args.action == "demo":
        demo()
    elif args.action == "pack":
        if args.path.exists():
            parser.error(
                "Choose a new directory. Existing files will not be overwritten."
            )
        pack(args.name, args.path)
    else:
        if not args.path.is_file():
            parser.error("Expected a Python file.")
        return 0 if grade(args.name, args.path) else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
