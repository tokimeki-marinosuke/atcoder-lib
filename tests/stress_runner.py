"""Compare a Python program's stdout with a reference on reproducible inputs."""

import random
import subprocess
import sys


def run_cases(program, reference, cases, *, seed, timeout):
    for number, data in enumerate(cases, 1):
        expected = str(reference(data))
        details = f"case {number}, seed={seed}, program={program}"
        report = f"{details}\n\nInput:\n{data.rstrip()}\n\nExpected:\n{expected}"
        try:
            result = subprocess.run(
                [sys.executable, str(program)],
                input=data,
                text=True,
                capture_output=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            partial = exc.stdout or b""
            raise AssertionError(
                f"[TLE] {report}\n\nActual (partial):\n"
                f"{partial.decode(errors='replace').rstrip()}\n"
                f"Timed out after {timeout:g}s"
            ) from None

        actual = result.stdout.rstrip()
        if result.returncode:
            raise AssertionError(
                f"[RE] {report}\n\nActual:\n{actual}\n"
                f"Exit code: {result.returncode}\n{result.stderr.rstrip()}"
            )
        if actual != expected.rstrip():
            raise AssertionError(f"[WA] {report}\n\nActual:\n{actual}")


def random_cases(generate, *, seed, count):
    rng = random.Random(seed)
    for _ in range(count):
        yield generate(rng)
