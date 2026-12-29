# Rutile checks

The production shared libraries and existing examples contain ordinary
`#["test"] fn() -> void ! test_failure` tests. The debug profile includes them
by default; release excludes them, and `release-tests` opts in at O2. Tests never
change the normal executable entry point. Run these commands in the Crucible
shell from the project root with the current `rtslc` configured:

```text
check rutile
check rutile_ext_swapchain
check rt_vulkan
check rt_software
check 01_triangle
check 02_spinning_cube
check plasma_lab
check 08_voxel_renderer
```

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
