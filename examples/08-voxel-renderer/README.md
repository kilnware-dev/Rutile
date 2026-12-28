# Voxel renderer

The original deterministic terrain and water generator is ported in
`terrain.cb` and `world.cb`. The independent `test_voxel_world` fixture checks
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

Generate the real linked artifact with the current RTSL compiler:

```sh
rtslc examples/08-voxel-renderer/voxel.rtsl -o examples/08-voxel-renderer/voxel.rtslp
```

All four emitted SPIR-V stage modules validate with the Vulkan 1.0 validator.
The private `test_voxel_shader` executable consumes that actual artifact on
stdin and executes its helper and fragment functions to check all mask/bit
combinations (including small rounding perturbations), terrain edge/corner
shading and water color/alpha. Run it from a shell with byte-preserving
redirection:

```sh
test_voxel_shader < examples/08-voxel-renderer/voxel.rtslp
```

Build `08_voxel_renderer` and its actual Vulkan and GLFW extension dependencies.
Launch from the project root and optionally pass a different linked artifact
path. Pass `--frames N` for deterministic, bounded animation requiring N
presented frames to succeed. The CPU mesh and shader fixtures do not require
a window or GPU. Native presentation and multi-draw depth/blend behavior
require the corresponding backend integration and are not demonstrated by
the shader checks alone.
