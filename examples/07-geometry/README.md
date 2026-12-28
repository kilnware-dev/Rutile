# Geometry example (port in progress)

The original 960x540 sample supplies only three vertices, each containing a
vec2 position and vec4 RGBA color (24-byte stride). Its geometry stage emits a
dark drop-shadow triangle offset by (+0.11, -0.12), ends that strip, then emits
the original red/cyan/yellow triangle. The fragment stage outputs the varying
color. The host does **not** pre-expand six vertices or fake the shadow.

The program binds the same three vertices, linked shader entry `main`, and
graphics queue through the actual Rutile API, with swapchain and GLFW as
explicit extensions. It clears to (0.03, 0.04, 0.08, 1), draws three vertices,
submits and presents. Pass `--frames N` to require N actually presented frames.

**Shader/stage design pending.** `geometry.rtsl.proposed` records the intended
source migration, not an accepted compiler fixture. The geometry primitive
input, strip output type, initialization of the implicit return value, the
completion rule after the final strip and the native pipeline topology/stage
capability need a decision and verified implementation. The confirmed
language direction is that `emit x` uses ordinary `operator<-` on the implicit
return value, and `end` is a typed constant selecting an overload. No special
emit IR operation or unapproved stage semantics are assumed here.

Once the shader is approved as `geometry.rtsl` and the real stage lowering is
implemented, generate the linked artifact with the current compiler:

```sh
rtslc examples/07-geometry/geometry.rtsl -o examples/07-geometry/geometry.rtslp
```

With a compatible GLFW library installed, build the Vulkan backend and the
Rutile extension libraries, then `07_geometry`. From the project root launch
the executable; optionally supply a linked artifact path and `--frames N`.
This sample is not a geometry support test until the linked artifact and
native pipeline actually execute its geometry stage.
