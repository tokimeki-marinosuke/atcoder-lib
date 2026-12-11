"""Run ABC487 B candidates against exact rational arithmetic."""

import argparse
from fractions import Fraction
from itertools import chain, product
from pathlib import Path

from stress_runner import random_cases, run_cases

ROOT = Path(__file__).resolve().parents[1]
BOUNDARIES = [
    (10, 5, 1), (10, 10, 1), (10, 15, 2), (10, 19, 5),
    (10, 20, -1), (10, 21, -1), (15, 26, 3),
    (1, 1, 1), (1, 2, -1), (64, 100, 3), (50, 99, 7), (100, 100, 1),
]


def reference(data):
    first, target = map(int, data.split())
    total = Fraction(0)
    piece = Fraction(first)
    for count in range(1, 9):
        total += piece
        if total >= target:
            return count
        piece /= 2
    return -1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", nargs="?", type=Path,
                        default=ROOT / "solutions/abc487/b/main.py")
    parser.add_argument("--seed", type=int, default=487)
    parser.add_argument("--random", type=int, default=40, dest="random_count")
    parser.add_argument("--small", type=int, default=5,
                        help="exhaustively test 1 <= A, B <= N")
    parser.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()
    if not 0 <= args.small <= 100 or args.random_count < 0 or not args.timeout > 0:
        parser.error("require 0 <= --small <= 100, --random >= 0, and --timeout > 0")

    boundaries = (f"{a} {b}\n" for a, b, _ in BOUNDARIES)
    exhaustive = (f"{a} {b}\n" for a, b in product(range(1, args.small + 1), repeat=2))
    randomized = random_cases(
        lambda rng: f"{rng.randint(1, 100)} {rng.randint(1, 100)}\n",
        seed=args.seed,
        count=args.random_count,
    )
    try:
        run_cases(args.program, reference, chain(boundaries, exhaustive, randomized),
                  seed=args.seed, timeout=args.timeout)
    except AssertionError as exc:
        parser.exit(1, f"{exc}\n")
    total = len(BOUNDARIES) + args.small ** 2 + args.random_count
    print(f"[OK] {total} cases, seed={args.seed}")


if __name__ == "__main__":
    main()
