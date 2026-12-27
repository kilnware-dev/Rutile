# GLFW native library

The project declares the GLFW interface target in `cinnabar.yaml` using the
Windows link library in `../libs/glfw3.lib`. The library is installed separately;
the interface is generated from `extensions/glfw/binding.cb`.

If your GLFW binary is stored elsewhere, set the target's `native-library`
path to the actual link library. For a DLL build, use its import library and
also set `runtime-library` to the corresponding DLL. Relative paths are
resolved from the manifest directory. The binary must match the target ABI
and architecture.

Build `glfw3`, then `rutile_ext_glfw` and `01_triangle`. Crucible tracks the
native link (and optional runtime) artifact through the library interface.
