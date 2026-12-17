import json
import subprocess
import sys
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def observe(command, case):
    inputs = {key: case[key] for key in ("state", "requests")}
    result = subprocess.run(command, input=json.dumps(inputs), text=True,
                            capture_output=True, check=True, timeout=15)
    value = json.loads(result.stdout)
    if not isinstance(value, dict) or set(value) != {"stock", "accepted"}:
        raise ValueError("Invalid adapter output")
    return value


def same(left, right):
    return json.dumps(left, sort_keys=True) == json.dumps(right, sort_keys=True)


def run(settings):
    if set(settings) != {"version", "contract", "original", "candidate", "replay", "merge", "cutoverChecks"} or settings["version"] != 1:
        raise ValueError("Unsupported settings")
    replay = settings["replay"]
    if set(replay) != {"mode", "input"} or replay["mode"] not in {"off", "recorded"}:
        raise ValueError("This offline example supports off and recorded replay only")
    if (replay["mode"] == "off") != (replay["input"] is None):
        raise ValueError("Invalid replay input")
    if settings["merge"] not in {"manual", "when-ready"}:
        raise ValueError("Unknown merge policy")
    cases = read(settings["contract"])
    known = {case["id"] for case in cases}
    if not cases or len(known) != len(cases):
        raise ValueError("Expected nonempty contract with unique IDs")
    failures = 0
    for case in cases:
        if not same(observe(settings["original"], case), case["checks"]):
            raise ValueError("Original failed " + case["id"])
        passed = same(observe(settings["candidate"], case), case["checks"])
        print(case["id"], "PASS" if passed else "FAIL")
        failures += not passed
    if replay["mode"] == "recorded":
        for case in read(replay["input"]):
            expected = observe(settings["original"], case)
            if not same(expected, observe(settings["candidate"], case)):
                failures += 1
                if case["id"] not in known:
                    print("Add to contract:", json.dumps(dict(case, checks=expected)))
    else:
        print("Replay off: untested")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(run(read(sys.argv[1] if len(sys.argv) > 1 else "config.json")))
