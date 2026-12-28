# Rutile checks

The production shared libraries, existing examples and the dedicated cube check contain ordinary
`#["test"] fn() -> void ! rutile_check::test_failure` tests. The debug profile includes them by default;
release excludes them, and `release-tests` opts in at O2. Tests never change the
normal executable entry point. Run these commands in the Crucible shell from
the project root after preparing the real shader artifacts used only by the
private shared-backend checks and external validator. The actual examples and
their public pixel checks embed their shader source through the configured
interface generator; they do not read these artifact files at runtime.

```sh
python tests/vulkan_transpiler/check.py prepare path/to/rtslc
```

```text
trust frontends
build rt_vulkan
build rt_software
build test_software_cube_draw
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
run --tests test_software_cube_draw
run --tests 01_triangle
run --tests 02_spinning_cube
run --tests 03_plasma_lab
run --tests 08_voxel_renderer
```

The four fixture shared libraries deliberately expose different incomplete or
optional ABI symbol sets to verify dynamic library loading. They are separate
native artifacts, not standalone test executables. The shared backend test
runner is transient. The dedicated cube check is an executable test target
because generated interface linkage currently requires a native-host executable.
It compiles the same software backend sources and generates the cube shader
interface; its inert application entry never invokes tests. Other software
backend checks remain in the shared library. Run the cube checks under debug
or release-tests using the test runner, not the normal application entry.

Native Vulkan tests include mock lifecycle/transfer/loader coverage and actual
headless pixel checks in the examples. Software checks exercise the actual
linked shader artifacts, with retained reference images in `.build`. Shader
fixtures are generated from source, never checked in. After the embedded Vulkan
checks, independently validate the emitted stage binaries:

```sh
python tests/vulkan_transpiler/check.py validate path/to/spirv-val
```

The embedded tests also exercise malformed branch and merge-value rejection
and unknown entry selection. The Python preparation step generates those
negative inputs and the neutral linked stage fixtures. The external validator
reads actual native-emitted SPIR-V, not a copied fixture.
