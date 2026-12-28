# Headless software backend (reference graphics subset)

The shared backend implements the actual required Rutile core ABI. It owns
RGBA8_UNORM and D32_SFLOAT single-mip 2D textures, views, color/depth
framebuffers, host vertex buffers, linked shader programs, recorded
clear/draw commands and synchronous graphics queues/timepoints. Clear and
draw modify attachments only on submission. Readback copies actual packed
texels from the requested valid range. Dependencies and recorded references
prevent resource destruction or mutation while still retained.

The reference draw path uses one vertex input binding with matched scalar
or float-vector attributes, solid triangle lists, one optional vertex mat4
uniform copied into each recorded draw, bounded smooth float varyings, and
optional D32_SFLOAT depth with LESS testing and writes. Projection and
interpolation use homogeneous coordinates and reciprocal-w weights; crossing
the clip volume is explicitly unsupported, not silently discarded or
partially rendered. The full draw stages its pixels before committing, so
a failed vertex or fragment leaves that draw uncommitted. There is no
general clipping, fragment Position access, other depth formats, blending,
culling, other uniform types or viewport/scissor subrectangles. The full
viewport is bounded to the private rasterizer's 8192 extent limit.

Unsupported operations and shader signatures report an error rather than
silent success. Headless initialization accepts no optional features;
swapchain and GLFW symbols are absent. Calls use an exclusive caller,
like the core loader.

Build `rt_software` with the debug profile, prepare the actual linked shader
fixtures as described in `tests/README.md`, then issue `run --tests rt_software`
in the Crucible shell. The compiler launches its transient test runner against
this same production shared library. Build and issue
`run --tests test_software_cube_draw` for the separate executable cube check.
It compiles the same backend sources and uses the actual generated cube shader
interface; generated interface linkage currently requires a native-host
executable and authorized external generator. Both test targets include their
checks under debug and release-tests, not release.
The direct exported-ABI checks exercise native clear/readback, ownership,
timeline, linked shader execution, perspective interpolation and actual depth
and directional cube pixels without a GPU or a window. The independent public
loader check lives in the existing `01_triangle` target.

The embedded checks retain `.build/software_draw.ppm`,
`.build/software_reference.ppm` and `.build/software_cube_draw.ppm`.
The triangle backend and private reference images agree exactly. The cube
fixture checks the original mesh/camera at time zero and 0.6 seconds,
independent interior color/depth samples, copied uniforms, depth attachment
retention and rejection without a partially committed draw. These are CPU
reference outputs, not proof of Vulkan presentation or full software support.
