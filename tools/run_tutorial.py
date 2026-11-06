"""Execute one official tutorial under the Jittor runtime and record evidence.

The tutorial runs on the measured device: the runtime publishes that device as
the default, the script executes its documented module-level code, and the
evidence records the device allocation the run actually made. A tutorial that
never touches the accelerator is rejected rather than counted as supported.
"""
import argparse
import contextlib
import hashlib
import io
import json
import os
import runpy
import sys
import tempfile
from pathlib import Path

from upstream_inventory import ROOT, SNAPSHOT, check
from runtime_context import runtime, torch_device

RESULTS = ROOT / "support/results.json"
SCOPE = ROOT / "support/scope.json"


def outside_output(path):
    path = Path(path).expanduser().resolve()
    if ROOT == path or ROOT in path.parents:
        raise ValueError("write raw evidence outside the checkout")
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def tutorial_row(scope, script):
    wanted = "official:examples:" + script
    for row in scope["upstream_features"]:
        if row["id"] == wanted:
            return row
    raise ValueError("Unknown official tutorial: " + script)


def record_success(record):
    results = json.loads(RESULTS.read_text())
    run_id = "tutorial:" + record["script"] + ":" + record["device"]
    results.setdefault("runtime_runs", {})[run_id] = record
    RESULTS.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
    scope = json.loads(SCOPE.read_text())
    row = tutorial_row(scope, record["script"])
    row.setdefault("runtime_evidence", {})[record["device"]] = run_id
    row["backends"][record["device"]] = "supported"
    row.pop("limitations", None)
    SCOPE.write_text(json.dumps(scope, indent=2, ensure_ascii=False) + "\n")
    return run_id


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--script", required=True, help="official tutorial path under tutorials/")
    parser.add_argument("--device", choices=("cpu", "cuda", "ascend"), default="cpu")
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="scratch directory outside the checkout")
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()

    script = args.script
    lock = check()
    if script not in lock["files_sha256"] or not script.startswith("tutorials/"):
        raise ValueError("Only official tutorial sources are accepted: " + script)
    source = SNAPSHOT / script
    out = outside_output(args.evidence)
    work = Path(tempfile.mkdtemp(prefix="tutorial-", dir=args.output_dir))
    record = dict(kind="tutorial", script=script,
                  script_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  upstream_commit=lock["commit"], device=args.device)
    code = 1
    identity = {}
    try:
        with runtime("jittor", args.device, "tensordict", lock["version"]) as (torch, jt, live):
            identity = live
            record.update(identity)
            torch.set_default_device(torch_device(args.device))
            before = int(jt.core.device_memory_allocated_total(0))
            captured = io.StringIO()
            previous = sys.argv
            sys.argv = [str(source)]
            try:
                with contextlib.chdir(source.parent), contextlib.redirect_stdout(captured):
                    runpy.run_path(str(source), run_name="__main__")
            finally:
                sys.argv = previous
            jt.sync_all()
            after = int(jt.core.device_memory_allocated_total(0))
            record["device_bytes_before"] = before
            record["device_bytes_after"] = after
            record["device_allocation_bytes"] = after - before
            if after <= before:
                raise RuntimeError("tutorial allocated no device memory")
            record["stdout"] = captured.getvalue()
        code = 0
    except Exception as error:
        record["error"] = type(error).__name__ + ": " + str(error)
    finally:
        record.update(identity)
        record["exit_code"] = code
        with out.open("x") as handle:
            json.dump(record, handle, indent=2)
            handle.write("\n")
    if code != 0:
        print("FAILED: " + record.get("error", ""))
        return code
    if args.record:
        print("Recorded " + record_success(record))
    else:
        print("Passed " + script + " (" + args.device + ")")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
