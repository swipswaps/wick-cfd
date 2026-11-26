#!/usr/bin/env python3
"""Copy and run an installed official OpenFOAM wall-boiling tutorial."""
from pathlib import Path
import os
import shutil
import subprocess
import datetime
import json
import time

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / ".build-evidence"
EVIDENCE.mkdir(parents=True, exist_ok=True)
CASE_DEST = ROOT / "openfoam" / "benchmark_wallBoiling1D_2phase"
STAMP = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
REPORT = EVIDENCE / ("openfoam-benchmark-" + STAMP + ".json")
LOGDIR = EVIDENCE / ("openfoam-" + STAMP)
LOGDIR.mkdir(parents=True, exist_ok=True)

def locate_tutorial():
    roots = []
    for key in ("FOAM_TUTORIALS",):
        value = os.environ.get(key)
        if value:
            roots.append(Path(value))
    project = os.environ.get("WM_PROJECT_DIR")
    if project:
        roots.extend([
            Path(project) / "tutorials",
            Path(project) / "tutorials" / "multiphase",
        ])
    seen = set()
    for root in roots:
        try:
            root = root.resolve()
            if root in seen or not root.is_dir():
                continue
            seen.add(root)
            direct = root / "multiphase" / "reactingTwoPhaseEulerFoam" / "laminar" / "wallBoiling1D_2phase"
            if direct.is_dir():
                return direct
            for candidate in root.rglob("wallBoiling1D_2phase"):
                if candidate.is_dir() and (candidate / "system").is_dir():
                    return candidate
        except (OSError, RuntimeError):
            continue
    return None

def command(args, cwd, timeout):
    start = time.monotonic()
    try:
        proc = subprocess.Popen(
            args, cwd=str(cwd), stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, errors="replace"
        )
        try:
            output, _ = proc.communicate(timeout=timeout)
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            proc.terminate()
            try:
                output, _ = proc.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                output = "Process did not stop after terminate request."
            rc = 124
    except Exception as exc:
        output, rc = repr(exc), 127
    elapsed = time.monotonic() - start
    log = LOGDIR / ("log-" + args[0] + ".txt")
    log.write_text(output, encoding="utf-8")
    print("\n$ " + " ".join(args))
    print(output)
    print("return_code=%s duration_s=%.3f log=%s" % (rc, elapsed, log))
    return {"command": args, "return_code": rc, "duration_s": elapsed, "log": str(log)}

report = {
    "created_utc": STAMP,
    "classification": "component_benchmark_only_not_full_system_CFD",
    "case_path": str(CASE_DEST),
    "commands": [],
}
tutorial = locate_tutorial()
if tutorial is None:
    report["status"] = "not_run_openfoam_tutorial_not_found"
    report["diagnostic"] = {
        "WM_PROJECT_DIR": os.environ.get("WM_PROJECT_DIR"),
        "FOAM_TUTORIALS": os.environ.get("FOAM_TUTORIALS"),
        "reactingTwoPhaseEulerFoam": shutil.which("reactingTwoPhaseEulerFoam"),
        "blockMesh": shutil.which("blockMesh"),
        "checkMesh": shutil.which("checkMesh"),
    }
    print("OpenFOAM wallBoiling1D_2phase tutorial not found in sourced environment.")
    print("Source the OpenFOAM release environment and rerun this script.")
else:
    report["tutorial_source"] = str(tutorial)
    report["openfoam_version"] = os.environ.get("WM_PROJECT_VERSION")
    required = ["blockMesh", "checkMesh", "reactingTwoPhaseEulerFoam"]
    missing = [name for name in required if shutil.which(name) is None]
    if missing:
        report["status"] = "not_run_missing_commands"
        report["missing_commands"] = missing
    elif CASE_DEST.exists():
        report["status"] = "not_run_destination_already_exists_preserved"
        print("Existing benchmark directory preserved:", CASE_DEST)
    else:
        CASE_DEST.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(tutorial, CASE_DEST)
        provenance = CASE_DEST / "UPSTREAM_PROVENANCE.txt"
        provenance.write_text(
            "Copied from installed OpenFOAM tutorial:\n" + str(tutorial) +
            "\nOpenFOAM version: " + str(os.environ.get("WM_PROJECT_VERSION")) +
            "\nThis is an upstream component benchmark, not the full wick thermosiphon.\n",
            encoding="utf-8"
        )
        block = command(["blockMesh"], CASE_DEST, 300)
        report["commands"].append(block)
        if block["return_code"] == 0:
            mesh = command(["checkMesh"], CASE_DEST, 300)
            report["commands"].append(mesh)
            mesh_ok = "Mesh OK." in Path(mesh["log"]).read_text(encoding="utf-8", errors="replace")
            report["mesh_ok_marker"] = mesh_ok
            if mesh["return_code"] == 0 and mesh_ok:
                solver = command(["reactingTwoPhaseEulerFoam"], CASE_DEST, 1800)
                report["commands"].append(solver)
                solver_text = Path(solver["log"]).read_text(encoding="utf-8", errors="replace")
                end_marker = "\nEnd" in solver_text or solver_text.rstrip().endswith("End")
                report["solver_end_marker"] = end_marker
                if solver["return_code"] == 0 and end_marker:
                    report["status"] = "completed_convergence_not_established"
                else:
                    report["status"] = "solver_failed_or_end_marker_missing"
            else:
                report["status"] = "mesh_check_failed"
        else:
            report["status"] = "blockMesh_failed"

REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print("\nOpenFOAM report:", REPORT)
print("Status:", report["status"])
