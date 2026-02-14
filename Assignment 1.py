from __future__ import annotations
from typing import Dict, List, Tuple

def trib_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 1
    return trib_recursive(n - 1) + trib_recursive(n - 2) + trib_recursive(n - 3)

def trib_iterative(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 1
    a, b, c = 0, 0, 1
    for _ in range(3, n + 1):
        a, b, c = b, c, a + b + c
    return c

CORRECTNESS_CASES: Dict[int, int] = {
    0: 0,
    1: 0,
    2: 1,
    3: 1,
    4: 2,
    5: 4,
    8: 24,
    12: 274,
    16: 3136,
    20: 35890,
    25: 755476,
    30: 15902591,
}

def write_correctness_report(path: str = "correctnessReport") -> None:
    lines = []
    for n in sorted(CORRECTNESS_CASES):
        expected = CORRECTNESS_CASES[n]

        r_val = trib_recursive(n)
        i_val = trib_iterative(n)

        lines.append(f"trib({n}) = {expected} -function  {r_val}  match {r_val == expected}")
        lines.append(f"trib({n}) = {expected} -function  {i_val}  match {i_val == expected}")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def compute_range_values(start_n: int, end_n: int) -> List[int]:
    return [trib_iterative(n) for n in range(start_n, end_n + 1)]

def annotate_increasing(values: List[int]) -> List[str]:
    out: List[str] = []
    prev = None
    for v in values:
        if prev is not None and v <= prev:
            out.append(f"{v} NOT_INCREASING")
        else:
            out.append(f"{v}")
        prev = v
    return out

def write_increasing_files() -> None:
    specs: List[Tuple[int, int, str]] = [
        (31, 41, "int31Check"),
        (93, 103, "int63Check"),
        (450, 460, "intMemCheck"),
    ]
    for start_n, end_n, filename in specs:
        vals = compute_range_values(start_n, end_n)
        lines = annotate_increasing(vals)
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

def main() -> None:
    write_correctness_report("correctnessReport")
    write_increasing_files()
    print("Created: correctnessReport, int31Check, int63Check, intMemCheck")

if __name__ == "__main__":
    main()

