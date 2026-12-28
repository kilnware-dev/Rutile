"""Validate private Vulkan lowering of neutral linked shader artifacts."""
from pathlib import Path
import subprocess
import sys
import tempfile

compiler, transpiler, validator = [Path(arg).resolve() for arg in sys.argv[1:]]
fixtures = Path(__file__).parent / "fixtures"
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    linked = work / "linked.rtslp"
    vertex, fragment = work / "vertex.spv", work / "fragment.spv"
    for fixture in ("cube.rtsl", "selection.rtsl"):
        subprocess.run([compiler, fixtures / fixture, "-o", linked], check=True)
        subprocess.run([transpiler, linked, vertex, fragment], check=True)
        for stage in (vertex, fragment):
            subprocess.run([validator, "--target-env", "vulkan1.0", stage], check=True)
    # The canonical verifier accepts branch targets within a function. The
    # Vulkan subset rejects a backward branch until structured loops exist.
    original = linked.read_text().splitlines()
    rows = original.copy()
    for i, row in enumerate(rows):
        fields = row.split()
        if fields[:1] == ["inst"] and fields[2] == "24":
            fields[5] = fields[1]
            rows[i] = " ".join(fields)
            break
    else:
        raise AssertionError("selection fixture has no conditional branch")
    linked.write_text("\n".join(rows) + "\n")
    result = subprocess.run([transpiler, linked, vertex, fragment])
    assert result.returncode == 3, result
    # A branch-local arithmetic result cannot be reused after the merge.
    rows = original.copy()
    arm_value = next(row.split()[1] for row in rows
                     if row.startswith("inst ") and row.split()[2:4] == ["15", "4"])
    for i in range(len(rows) - 1, -1, -1):
        fields = rows[i].split()
        if fields[:1] == ["inst"] and fields[2] == "15":
            fields[5] = arm_value
            rows[i] = " ".join(fields)
            break
    linked.write_text("\n".join(rows) + "\n")
    result = subprocess.run([transpiler, linked, vertex, fragment])
    assert result.returncode == 3, result
    # Two programs in one linked artifact select independent stage pairs.
    selection = (fixtures / "selection.rtsl").read_text()
    first = selection.index("#[stage")
    multi = work / "multi.rtsl"
    multi.write_text(selection[:first] + selection[first:].replace("fn main", "fn terrain") +
                     selection[first:].replace("fn main", "fn water"))
    subprocess.run([compiler, multi, "-o", linked], check=True)
    for name in ("terrain", "water"):
        subprocess.run([transpiler, linked, vertex, fragment, name], check=True)
        for stage in (vertex, fragment):
            subprocess.run([validator, "--target-env", "vulkan1.0", stage], check=True)
    assert subprocess.run([transpiler, linked, vertex, fragment, "missing"]).returncode == 3
    # Old voxel math: the integral mask decoding is equivalent on the
    # original mesh, without introducing floating remainder semantics.
    for mask in range(16):
        for bit in (1, 2, 4, 8):
            reduced = mask
            for high in (8, 4, 2):
                if bit < high and reduced >= high:
                    reduced -= high
            assert (reduced >= bit) == bool(mask & bit)
    subprocess.run([compiler, fixtures / "voxel_operations.rtsl", "-o", linked], check=True)
    for name in ("terrain", "water"):
        subprocess.run([transpiler, linked, vertex, fragment, name], check=True)
        for stage in (vertex, fragment):
            subprocess.run([validator, "--target-env", "vulkan1.0", stage], check=True)
print("PASS matrix uniforms, cube lighting and nested selections; invalid flow rejected")
