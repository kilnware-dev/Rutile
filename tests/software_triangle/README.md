# Private triangle reference

Run `run --tests rt_software` in the Crucible shell after building that shared
backend in the debug profile. Its shader fixtures are linked directly from
source during the build. The embedded checks execute the real linked
vertex and fragment instructions and use the private rasterizer to interpolate
vertex colors. `.build/software_reference.ppm` retains the ASCII PPM reference.
The fragment Position rejection check loads the actual linked `position_read`
fixture and verifies that Position access fails instead of assigning speculative
fragment Position semantics. These checks do not exercise Vulkan, presentation,
or color-space conversion.
