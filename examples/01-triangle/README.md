# Colored triangle

Run build and launch commands from the Rutile project root. Install a target-compatible
GLFW library and configure its native artifact as described in
[the GLFW extension instructions](../../extensions/glfw/README.md).

The source is included and imported directly as a generated native interface.
Ensure the current `rtslc` producer and `cl` are on PATH (or set their executable
paths in the manifest), then authorize the configured build tools with
`trust frontends` in the Crucible project shell. The build embeds the neutral
linked RTSL bytes in the executable and the Vulkan backend lowers them internally.
No runtime shader artifact, file path argument or SPIR-V sidecar is required.
The example uses entry name `main`.

Then, in Crucible's project shell, build the Vulkan backend and the example
(including the GLFW library and extension dependencies):

```text
build glfw3
build rt_vulkan
build rutile_ext_swapchain
build rutile_ext_glfw
build 01_triangle
run 01_triangle
```

The vertex binding contains two `vec3` values: position at byte offset 0
and color at byte offset 12, for a 24-byte stride. The shader returns a
Position-derived varying with RGB color and the fragment stage produces
RGBA with alpha 1. No uniform buffer is required.

The example requires the Vulkan backend's linked RTSL artifact, graphics
pipeline and draw-command support; the example alone does not provide
that backend implementation.

The embedded `triangle_pixels` check uses the same immutable linked bytes as the example
and uses the real headless Vulkan backend, with no GLFW window. Run the existing
example in test mode from the project root after building `rt_vulkan`. The check verifies triangle coverage and directional colors.
