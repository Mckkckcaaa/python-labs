import json
import math
import subprocess
import sys
from pathlib import Path


def main():
    directory = Path(__file__).resolve().parent
    samples = json.loads((directory / "results/cases.json").read_text())
    results = {}
    failures = 0
    for script, cases in samples.items():
        results[script] = []
        for case in cases:
            command = [sys.executable, str(directory / script)]
            if case.get("call") in ("calculate", "operations"):
                function = case["call"]
                module = Path(script).stem
                command = [
                    sys.executable, "-c",
                    f"from {module} import {function} as calculate; "
                    "x, y = calculate(*(set(input()) for _ in range(4))); "
                    "print(f'X: {sorted(x)}'); print(f'Y: {sorted(y)}')",
                ]
            process = subprocess.run(
                command,
                input="\n".join(case["input"]) + "\n",
                capture_output=True,
                text=True,
                timeout=15,
                cwd=directory,
            )
            expected, code = case["output"], case.get("code", 0)
            actual = (process.stdout if code == 0 else process.stderr).removesuffix("\n")
            if "tolerance" in case:
                first_line = actual.split("\n", 1)[0]
                try:
                    value = float(first_line.split()[-1])
                    equal = math.isclose(value, expected, rel_tol=0, abs_tol=case["tolerance"])
                except (ValueError, IndexError):
                    equal = False
            else:
                equal = actual == expected
            passed = equal and process.returncode == code
            if code == 0 and process.stderr:
                passed = False
            failures += not passed
            results[script].append({
                **case, "actual": actual, "returncode": process.returncode, "passed": passed,
            })
            print(f"{'OK' if passed else 'FAIL':4} {script:27} {case['label']}")
    (directory / "results/checks.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n"
    )
    count = sum(map(len, results.values()))
    print(f"Проверок: {count}. Успешно: {count - failures}. Ошибок: {failures}.")
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
