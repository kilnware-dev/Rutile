# Plasma Lab (port in progress)

The original demo generates an animated 480x270 RGBA8 image on the CPU, uploads it
to a texture each frame, and draws a fullscreen textured quad. The mouse adds
energy near the cursor; holding the left button increases that energy. The
ported formula and palette are in `pixels.cb`, with independent pixel assertions
in `plasma_pixels`.

The application uses a host-memory vertex buffer, RGBA8_UNORM texture, color
view, linear clamp sampler, explicit transfer and fragment-read barriers, and
the linked shader's actual sampled resource location. It is not a compute
shader example.

**Shader/resource design pending.** Current RTSL lacks the sampled image type and
sample intrinsic from the old demo. `plasma.rtsl.proposed` records the candidate
source (combined sampled image/sampler, `uniform texture_2d<f32> plasma`,
`sample(plasma, vertex.uv)`) for review, not a supported language contract.
The canonical linked IR and Vulkan sampled descriptor/upload support must be
implemented and verified before this target can render. Do not substitute CPU
or fragment procedural output for texture sampling. Once the source is approved
as `plasma.rtsl`, generate its artifact using the current compiler:

```sh
rtslc examples/03-plasma-lab/plasma.rtsl -o examples/03-plasma-lab/plasma.rtslp
```

With a compatible GLFW library installed, build the Vulkan backend and extension
libraries, then `03_plasma_lab`. The app takes an optional linked artifact path.
Launch from the project root and use `--frames N` for a bounded run with a
fixed mouse center and deterministic animation at 60 Hz. Such a run requires
N actually presented frames to succeed.

With the debug profile, build the existing example target and use `run --tests 03_plasma_lab` in the Crucible shell to run its embedded CPU check without launching the example.
