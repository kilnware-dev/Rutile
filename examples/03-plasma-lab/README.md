# Plasma Lab

The original demo generates an animated 480×270 RGBA8 image on the CPU and samples it through a fullscreen textured quad. The CPU producer remains available as the static `plasma_lab` target; `check plasma_lab` runs its color, alpha, mouse and animation checks.

Presentation is dormant. `plasma.rtsl.proposed` records the intended `texture_2d<f32>` sampled resource and `sample(plasma, vertex.uv)` operation. Both RTSL resource semantics and native sampled descriptor/transfer support must be implemented and verified before enabling the preserved host renderer in `render.cb`. The shader will be linked through the ordinary RTSL interface generator, not a prebuilt sidecar.
