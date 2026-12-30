# Rutile checks

The production shared libraries and existing examples contain ordinary
`#["test"] fn() ! assert_failure` tests using `include <test>` and
`import <test>`. The debug profile includes them
by default; release excludes them, and `release-tests` opts in at O2. Tests never
change the normal executable entry point. Run these commands in the Crucible
shell from the project root with the current `rtslc` configured:

```text
test rutile
test rutile_ext_swapchain
test rutile_ext_glfw
test rutile_ext_desktop
test rt_vulkan
test rt_software
test 01_triangle
test 02_spinning_cube
test plasma_lab
test 08_voxel_renderer
```

`check <target>` only validates source. `test <target>` builds the selected
target when needed and runs its native tests; no per-test executable is
created.

Example integration harnesses load and initialize their backend once, run
serial leaves against a const `this` reference, and unload during teardown.
Each leaf owns its drawing resources; the nested Vulkan sampler harness takes a
const reference to its enclosing triangle harness.

Shared test source lives with the code it exercises: `src/checks`,
`backends/rt-*/checks`, and `examples/shared/checks`. The active backend and
example checks import their real shader sources through the native interface
generator. No shader artifact preparation or runtime shader sidecar is required.

Native Vulkan checks include mock lifecycle/transfer/loader coverage and actual
headless pixel checks in the examples. Software checks exercise the actual
linked shader bytes, with reference images in `.build`. After the embedded
Vulkan checks, independently validate the emitted stage binaries:

```sh
python backends/rt-vulkan/checks/validate_spirv.py validate path/to/spirv-val
```

The embedded tests also exercise malformed branch and merge-value rejection
and unknown entry selection. The tests mutate the typed selection IR in memory
to produce the negative control-flow inputs. The external validator reads actual
native-emitted SPIR-V outputs, not a copied fixture.
