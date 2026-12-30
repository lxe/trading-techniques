"""Check both the execution invariants and the agent-facing repair workflow."""

import inspect
import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

import benchmark
import broken
import repaired
from checks import TASKS


class ExecutionTests(unittest.TestCase):
    def test_examples_and_repairs(self):
        self.assertEqual(len(TASKS), 15)
        for name, task in TASKS.items():
            with self.subTest(case=name):
                original, fixed = getattr(broken, name), getattr(repaired, name)
                self.assertEqual(inspect.signature(original), inspect.signature(fixed))
                self.assertGreaterEqual(len(task.vectors), 4)
                failures = []
                for i, (args, expected) in enumerate(task.vectors):
                    inputs = deepcopy(args)
                    actual = benchmark.encode(fixed(*inputs))
                    self.assertEqual(inputs, args)
                    self.assertEqual(actual, benchmark.encode(expected), f"case {i}")
                    if benchmark.encode(original(*deepcopy(args))) != actual:
                        failures.append(i)
                self.assertIn(0, failures)
                self.assertGreater(
                    len(failures), 1, "Held-out suite must detect the original bug"
                )

    def test_every_package_fails_before_repair_and_passes_after(self):
        with TemporaryDirectory() as tmp:
            for name in TASKS:
                with self.subTest(case=name):
                    root = Path(tmp) / name
                    benchmark.pack(name, root)
                    self.assertEqual(
                        {p.name for p in root.iterdir()},
                        {"README.md", "candidate.py", "sample.py"},
                    )
                    with self.assertRaises(FileExistsError):
                        benchmark.pack(name, root)
                    for module, expected in [(broken, 1), (repaired, 0)]:
                        if module is repaired:
                            (root / "candidate.py").write_text(
                                inspect.getsource(getattr(module, name)),
                                encoding="utf-8",
                            )
                        run = subprocess.run(
                            [sys.executable, "-B", "sample.py"],
                            cwd=root,
                            check=False,
                            capture_output=True,
                            text=True,
                            timeout=3,
                        )
                        self.assertEqual(run.returncode, expected, run.stderr)
                        if expected:
                            self.assertIn("Expected ", run.stderr)

    def test_grader_rejects_shortcuts_and_accepts_a_repair(self):
        with TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            path = Path(tmp) / "candidate.py"
            name = "invisible_exit"
            for code in [
                inspect.getsource(broken.invisible_exit),
                "def invisible_exit(*args): return [100, 0, 0, 0, 0]",
                "def invisible_exit(*args): return [0] * len(args[1])",
                "raise RuntimeError()",
            ]:
                path.write_text(code)
                self.assertFalse(benchmark.grade(name, path))
            path.write_text(inspect.getsource(repaired.invisible_exit))
            self.assertTrue(benchmark.grade(name, path))

    def test_gross_bound_against_fill_subsets(self):
        from itertools import product

        for held in range(-4, 5):
            orders = [3, -4, -6, 1]
            worst = max(
                abs(held + sum(subset)) for subset in product(*[(0, q) for q in orders])
            )
            self.assertEqual(repaired.gross_bound([[held, 2, orders]]), [2 * worst])


if __name__ == "__main__":
    unittest.main()
