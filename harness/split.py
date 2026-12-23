#!/usr/bin/env python3
"""Split cases.json into a runner copy and a rubric copy.

The runner must not see the assertions. An agent that can read `expect` writes to the test
instead of editing the text, and the run is worthless. Keeping both copies in one directory
does not achieve the separation either: agents list the directory and find the sibling file.

Writes:
  runner-cases/<id>.json   id, mode, task, setting, input, supporting   (no `expect` or `tags`)
  rubric/<id>.json         the whole case, including `expect`

Point the runner at runner-cases/ and never at rubric/.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases.json")
RUNNER_DIR = os.path.join(HERE, "runner-cases")
RUBRIC_DIR = os.path.join(HERE, "rubric")

RUNNER_KEYS = ("id", "mode", "task", "setting", "input", "supporting")


def main():
    if not os.path.exists(CASES):
        sys.exit("cases.json not found beside this script")

    with open(CASES) as fh:
        cases = json.load(fh)

    os.makedirs(RUNNER_DIR, exist_ok=True)
    os.makedirs(RUBRIC_DIR, exist_ok=True)

    seen = set()
    for case in cases:
        cid = case["id"]
        if cid in seen:
            sys.exit("duplicate case id: %s" % cid)
        seen.add(cid)

        runner = {k: case[k] for k in RUNNER_KEYS if k in case}
        if "expect" in runner:
            sys.exit("bug: expect leaked into the runner copy for %s" % cid)

        with open(os.path.join(RUNNER_DIR, cid + ".json"), "w") as fh:
            json.dump(runner, fh, indent=2)
        with open(os.path.join(RUBRIC_DIR, cid + ".json"), "w") as fh:
            json.dump(case, fh, indent=2)

    # Verify the separation actually held, rather than trusting the loop above.
    leaked = []
    for name in sorted(os.listdir(RUNNER_DIR)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(RUNNER_DIR, name)) as fh:
            if "expect" in json.load(fh):
                leaked.append(name)
    if leaked:
        sys.exit("expect field present in runner files: %s" % ", ".join(leaked))

    assertions = sum(len(c.get("expect") or []) for c in cases)
    print("%d cases -> runner-cases/ and rubric/" % len(cases))
    print("%d assertions in the rubric, 0 in the runner copies" % assertions)
    print("point the runner at runner-cases/ only")


if __name__ == "__main__":
    main()
