# Rutile checks

The production shared libraries and existing examples contain ordinary
`#["test"] fn() -> void ! rutile_check::test_failure` tests. The debug profile includes them by default;
release excludes them, and `release-tests` opts in at O2. Tests never change the
normal executable entry point. Run these commands in the Crucible shell from
the project root with the current `rtslc` configured. Both the backend checks
and actual examples import their shader sources through the native interface
generator. No shader artifact preparation or runtime shader sidecar is required.

```text
build rt_vulkan
build rt_software
build test_incomplete_backend
build test_headless_backend
build test_partial_swapchain_backend
build test_presentation_backend
build 01_triangle
build 02_spinning_cube
build 03_plasma_lab
build 08_voxel_renderer
run --tests rt_vulkan
run --tests rt_software
run --tests 01_triangle
run --tests 02_spinning_cube
run --tests 03_plasma_lab
run --tests 08_voxel_renderer
```

The four fixture shared libraries deliberately expose different incomplete or
optional ABI symbol sets to verify dynamic library loading. They are separate
native artifacts, not standalone test executables. The shared backend test
runner is transient. The software cube frame checks live in the existing
`02_spinning_cube` target and are run with its normal embedded test runner.
Run backend and example checks under debug or release-tests, not release.

Native Vulkan tests include mock lifecycle/transfer/loader coverage and actual
headless pixel checks in the examples. Software checks exercise the actual
generated and linked shader bytes, with retained reference images in `.build`. After the embedded Vulkan
checks, independently validate the emitted stage binaries:

```sh
python tests/vulkan_transpiler/check.py validate path/to/spirv-val
```

The embedded tests also exercise malformed branch and merge-value rejection
and unknown entry selection. The tests mutate the typed selection IR in memory to produce the two
negative control-flow inputs. The external validator reads actual native-emitted
SPIR-V outputs, not a copied fixture.
