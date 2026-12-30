# Historical native Windows typed-check migration gate

This record documents an older compiler and test API. Use the current
[check instructions](README.md) for running tests today.

The migration in `d8cb1c4050b4e7c0abe8e3396c843988d4ae98bf` changes all 39 attributed
bool wrappers to explicit `void ! rutile_check::test_failure`. Reversing the
signature/status-call transformation on their 30 source files reproduces the
old source byte-for-byte; every exercise, expected status, cleanup, and assertion
is preserved. The shared helper prints the same actual assertion code and then
raises its typed actual/expected payload rather than returning a bool.

The native candidate was Crucible `41cecc804ccadfe3caefed8e8ac916980ba8bd3c`,
Windows x64 PE SHA-256
`1fdd6aa956edeeeeb2b4f7e1decbce68729b38769c67f9fa08968c9d5b04aa57`, with its
matching source providers. The native RTSL producer used to prepare sidecars had
SHA-256 `42a9dc7f4f6d6a73f6fa02085b145a4476aaa9bb28f39e0543f38f6870f1b0ad`
(the previously verified RTSL `28008714` build).

An isolated clean Windows checkout ran the repository's original sidecar
preparation script and a disposable manifest preserving the `rt_software`
shared target and debug profile. No foreign or generated-interface frontend was
configured or trusted. The direct interactive command `check rt_software` ran
without a prior build, reported `Build succeeded`, and actually executed:

- PASS check_software_clear
- PASS check_software_cube_vertex
- PASS check_software_draw
- PASS check_software_interpreter
- PASS check_software_rasterizer
- PASS check_software_triangle
- PASS check_software_fragment_position_rejection
- PASS check_voxel_shader

The test process exited with code 0 and Crucible reported `Check passed`.
Both freshly produced `software_draw.ppm` and `software_reference.ppm` were
196751 bytes; their identical SHA-256 was
`d9a8066b61812cb91ef8724ffa70bdd560d4ec2e7dd17b766aec2ed7d9bc70ad`, matching
the earlier native Windows software reference.

A separate untracked shared test used the unchanged migrated helper directly:

```cinnabar
#["test"]
fn check_mismatch_probe() -> void ! rutile_check::test_failure {
    rutile_check::status(-7, 0);
}
```

The direct `check check_failure_probe` printed the original diagnostic and `-7`,
then `FAIL check_mismatch_probe: raised rutile_check::test_failure` plus the test
declaration location, `Process exited with code 1`, and `Check failed`. The
owned shell exited normally. This is a genuine typed failure, not a bool return
or a compiler failure.

No ordinary source was altered during native validation. The remaining 31
attributed checks across `rt_vulkan`, generated cube, and examples were not run
in this gate; it did not authorize frontend trust, hardware/GPU/GUI tests,
release-tests, or an upgrade of any installed executable.
