# Spinning cube

This ports the original rotating, six-colored cube with first-person camera
controls and per-face lighting. Position, RGB color, and normal are packed as
three vec3 attributes (36-byte stride). The vertex shader multiplies the position
by the per-frame 64-byte column-major scene matrix; lighting is evaluated in the
fragment shader. Each face has a constant normal, so interpolation does not
change it. A D32 depth attachment ensures hidden faces are discarded. The
projection uses Vulkan's 0..1 clip-depth convention.

Build the current linked shader artifact with the current RTSL compiler:

```sh
rtslc examples/02-spinning-cube/cube.rtsl -o examples/02-spinning-cube/cube.rtslp
```

With a compatible GLFW library installed (see the [GLFW instructions](../../extensions/glfw/README.md)),
build `rt_vulkan`, `rutile_ext_swapchain`, `rutile_ext_glfw` and
`02_spinning_cube` with Crucible, then launch from the Rutile project root.
Mouse look, WASD movement, space and left control match the original example.
The shader artifact's path can optionally be passed as a positional argument.
For a bounded run pass `--frames N`; this disables interactive camera updates,
uses deterministic 60 Hz rotation steps, and exits only after N frames have
actually been presented (unless a rendering error occurs).

The independent `test_cube_math` target tests vertex geometry, winding, camera
movement, projection and matrix layout without needing a GPU or a window.
