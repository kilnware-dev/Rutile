"""Prepare real shader artifacts and validate embedded Vulkan check output."""
from pathlib import Path
import subprocess
import sys
import shutil

root = Path(__file__).resolve().parents[2]
fixtures = Path(__file__).parent / "fixtures"
work = root / ".build" / "test-fixtures"


def prepare(compiler):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    for directory, name in (("01-triangle", "shader"), ("02-spinning-cube", "cube"),
                            ("08-voxel-renderer", "voxel")):
        source = root / "examples" / directory / (name + ".rtsl")
        subprocess.run([compiler, source, "-o", source.with_suffix(".rtslp")], check=True)
    position = root / "tests/software_triangle/position_read.rtsl"
    subprocess.run([compiler, position, "-o", position.with_suffix(".rtslp")], check=True)
    for name in ("cube", "selection", "voxel_operations"):
        subprocess.run([compiler, fixtures / (name + ".rtsl"), "-o", work / (name + ".rtslp")], check=True)
    original = (work / "selection.rtslp").read_text().splitlines()
    rows = original.copy()
    for i, row in enumerate(rows):
        fields = row.split()
        if fields[:1] == ["inst"] and fields[2] == "24":
            fields[5] = fields[1]
            rows[i] = " ".join(fields)
            break
    else:
        raise AssertionError("selection fixture has no conditional branch")
    (work / "backward.rtslp").write_text("\n".join(rows) + "\n")
    rows = original.copy()
    arm_value = next(row.split()[1] for row in rows if row.startswith("inst ") and row.split()[2:4] == ["15", "4"])
    for i in range(len(rows) - 1, -1, -1):
        fields = rows[i].split()
        if fields[:1] == ["inst"] and fields[2] == "15":
            fields[5] = arm_value
            rows[i] = " ".join(fields)
            break
    (work / "merge_value.rtslp").write_text("\n".join(rows) + "\n")
    selection = (fixtures / "selection.rtsl").read_text()
    first = selection.index("#[stage")
    multi = work / "multi.rtsl"
    multi.write_text(selection[:first] + selection[first:].replace("fn main", "fn terrain") +
                     selection[first:].replace("fn main", "fn water"))
    subprocess.run([compiler, multi, "-o", work / "multi.rtslp"], check=True)
    for mask in range(16):
        for bit in (1, 2, 4, 8):
            reduced = mask
            for high in (8, 4, 2):
                if bit < high and reduced >= high:
                    reduced -= high
            assert (reduced >= bit) == bool(mask & bit)


def validate(validator):
    for name in ("cube", "selection", "multi_terrain", "multi_water", "voxel_terrain", "voxel_water"):
        for stage in ("vert", "frag"):
            subprocess.run([validator, "--target-env", "vulkan1.0", work / f"{name}.{stage}.spv"], check=True)
    print("PASS independently validated embedded Vulkan test outputs")


if __name__ == "__main__":
    action, executable = sys.argv[1:]
    if action == "prepare":
        prepare(Path(executable).resolve())
    elif action == "validate":
        validate(Path(executable).resolve())
    else:
        raise SystemExit("Use prepare <rtslc> or validate <spirv-val>.")
