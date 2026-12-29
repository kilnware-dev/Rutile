"""Independently validate SPIR-V emitted by the embedded Vulkan checks."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[3]
work = root / ".build"


def validate(validator):
    for mask in range(16):
        for bit in (1, 2, 4, 8):
            reduced = mask
            for high in (8, 4, 2):
                if bit < high and reduced >= high:
                    reduced -= high
            assert (reduced >= bit) == bool(mask & bit)
    for name in ("cube", "selection", "multi_terrain", "multi_water", "voxel_terrain", "voxel_water"):
        for stage in ("vert", "frag"):
            subprocess.run([validator, "--target-env", "vulkan1.0", work / f"vulkan-check-{name}.{stage}.spv"], check=True)
    print("PASS independently validated embedded Vulkan test outputs")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "validate":
        raise SystemExit("Use validate <spirv-val> after running the Vulkan checks; no shader preparation is required.")
    validate(Path(sys.argv[2]).resolve())
