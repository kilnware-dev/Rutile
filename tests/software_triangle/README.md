# Private triangle reference

From the Rutile project root, generate the linked artifact with the current RTSL compiler:

```
rtslc examples/01-triangle/shader.rtsl -o examples/01-triangle/shader.rtslp
rtslc tests/software_triangle/position_read.rtsl -o position-read.rtslp
```

Build `tests/software_triangle/main.cb` as a private Cinnabar executable with the root source path (and usual `std` and `clib` contracts). For example, with a manifest target named `test_software_triangle`, build that target in Crucible and run its executable directly:

```
test_software_triangle < examples/01-triangle/shader.rtslp
test_software_triangle ppm < examples/01-triangle/shader.rtslp > triangle.ppm
test_software_triangle reject-position < position-read.rtslp
```

Use a shell with byte-preserving stdin/stdout redirection. All three invocations should exit successfully. They exercise the real linked vertex and fragment instructions and use the existing private rasterizer to interpolate the vertex colors. The second writes an ASCII PPM reference; it does not exercise Vulkan, presentation, or color-space conversion. The last ensures Position access fails instead of assigning speculative fragment Position semantics to this bounded reference path. This path handles clipped triangles with w=1, no uniforms, one smooth float3 varying (or the existing float4 case), and a float4 fragment result.
