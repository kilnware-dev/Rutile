# Spinning cube

This ports the original rotating, six-colored cube with first-person camera
controls and per-face lighting. Position, RGB color, and normal are packed as
three vec3 attributes (36-byte stride). The vertex shader multiplies the position
by the per-frame 64-byte column-major scene matrix; lighting is evaluated in the
fragment shader. Each face has a constant normal, so interpolation does not
change it. A D32 depth attachment ensures hidden faces are discarded. The
projection uses Vulkan's 0..1 clip-depth convention.

The source is included and imported directly as a generated native interface.
Ensure the current `rtslc` producer and `cl` are on PATH (or set their executable
paths in the manifest), then authorize the configured build tools with
`trust frontends` in the Crucible project shell. The build embeds the neutral
linked RTSL bytes in the executable and the Vulkan backend lowers them internally.
No runtime shader artifact, file path argument or SPIR-V sidecar is required.

With a compatible GLFW library installed (see the [GLFW instructions](../../extensions/glfw/README.md)),
build `rt_vulkan`, `rutile_ext_swapchain`, `rutile_ext_glfw` and
`02_spinning_cube` with Crucible, then launch from the Rutile project root.
Mouse look, WASD movement, space and left control match the original example.
For a bounded run pass `--frames N`; this disables interactive camera updates,
uses deterministic 60 Hz rotation steps, and exits only after N frames have
actually been presented (unless a rendering error occurs).

The embedded `cube_math` check tests vertex geometry, winding, camera
movement, projection and matrix layout without needing a GPU or a window.

With the debug profile, build the existing example target and use `run --tests 02_spinning_cube` in the Crucible shell to run its embedded CPU check without launching the example.

The embedded `cube_pixels` check uses the same immutable linked bytes as the example
and uses the real headless Vulkan backend, with no GLFW window. Run the existing
example in test mode from the project root after building `rt_vulkan`. The verified scene capture is retained as `.build/cube_pixels.ppm`.
