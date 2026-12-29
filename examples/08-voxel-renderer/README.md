# Voxel renderer

The original deterministic terrain and water generator is ported in
`terrain.cb` and `world.cb`. The embedded `voxel_world` check verifies
terrain/water mesh lengths, vertex ABI and byte digests against the old
generator (302,928 terrain and 9,270 water vertices). It also verifies that the
terrain's color, normal and integral 0..15 edge/corner masks are face-constant.

The host owns vertex and transform buffers, terrain and water programs,
swapchain, command buffer and a depth texture/view. It preserves the original
two draws, depth attachment, water animation and alpha blending, along with
mouse look, WASD, Q/E vertical movement, shift acceleration and Escape.
The shared example camera uses column-major matrices and Vulkan's 0..1 depth.

`voxel.rtsl` contains both named vertex/fragment pairs, `terrain` and
`water`, with the same `mvp` matrix uniform and the original lighting,
AO/UV interpolation, edge/corner shading and water alpha. The bit-mask
test uses ordinary arithmetic and branches on the mesh's integral f32
masks, not floating remainder. Its half-step bias protects the discrete
thresholds from tiny interpolation rounding. Equal per-face field values
preserve the old flat intent for this specific mesh; this is not general
flat/smooth qualifier support.

The source is included and imported directly as a generated native interface.
Ensure the current `rtslc` is on PATH, or configure its executable path in the
manifest's `.rtsl` interface generator. Crucible invokes RTSLC during the build;
RTSLC emits a native object containing the neutral IR directly, without a C
frontend. The Vulkan backend lowers the embedded bytes internally.
No runtime `.rtslp` artifact, file path argument or SPIR-V sidecar is required.

All four emitted SPIR-V stage modules validate with the Vulkan 1.0 validator.
The separate `check_voxel_shader` in `rt_software` executes helper and fragment
functions to check mask/bit combinations, terrain edge/corner shading and
water color/alpha. This shared-backend check still reads a private generated
`.rtslp` fixture because generated interfaces currently require an executable
target. Prepare fixtures as described in [the check instructions](../../tests/README.md)
only when running `run --tests rt_software`. The voxel example and its own
embedded checks do not need that fixture.

Build `08_voxel_renderer` and its actual Vulkan and GLFW extension dependencies.
Launch from the project root. Pass `--frames N` for deterministic, bounded animation requiring N
presented frames to succeed. The CPU mesh and shader fixtures do not require
a window or GPU. Native presentation and multi-draw depth/blend behavior
require the corresponding backend integration and are not demonstrated by
the shader checks alone.

With the debug profile, build the existing example target and use `run --tests 08_voxel_renderer` in the Crucible shell to run its embedded CPU check without launching the example.

The embedded `voxel_pixels` check uses the same immutable linked bytes as the example
and uses the real headless Vulkan backend, with no GLFW window. Run the existing
example in test mode from the project root after building `rt_vulkan`. The verified scene capture is retained as `.build/voxel_pixels.ppm`.
