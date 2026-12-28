# Colored triangle

Run build and launch commands from the Rutile project root. Install a target-compatible
GLFW library and configure its native artifact as described in
[the GLFW extension instructions](../../extensions/glfw/README.md).

First build the linked vertex/fragment artifact from the RTSL source using the
current RTSL compiler:

```sh
rtslc examples/01-triangle/shader.rtsl -o examples/01-triangle/shader.rtslp
```

The `.rtslp` path is an example convention. Its content is the one linked
`RTSL-IR 2` artifact containing both shader stages; do not pass two separate
SPIR-V binaries to this example. The example uses entry name `main`.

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

The program loads `examples/01-triangle/shader.rtslp` by default, relative to
the current working directory. When launching the executable directly, an
optional single argument overrides the artifact path.

The vertex binding contains two `vec3` values: position at byte offset 0
and color at byte offset 12, for a 24-byte stride. The shader returns a
Position-derived varying with RGB color and the fragment stage produces
RGBA with alpha 1. No uniform buffer is required.

The example requires the Vulkan backend's linked RTSL artifact, graphics
pipeline and draw-command support; the example alone does not provide
that backend implementation.

The embedded `triangle_pixels` check loads the actual linked `shader.rtslp` artifact from this example
and uses the real headless Vulkan backend, with no GLFW window. Run the existing
example in test mode from the project root after generating the shader artifact
and building `rt_vulkan`. The check verifies triangle coverage and directional colors.
