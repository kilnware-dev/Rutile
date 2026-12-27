# Headless software backend (reference graphics subset)

The shared backend implements the actual required Rutile core ABI. It owns
RGBA8_UNORM single-mip 2D textures, color views, framebuffers, host vertex
buffers, linked shader programs, recorded clear/draw commands and synchronous
graphics queues/timepoints. Clear and draw modify the attachment only on
submission; readback copies actual packed texels from the requested valid
range. Resource dependencies and recorded references prevent destruction
or mutation while still retained.

The reference draw path uses one vertex input binding with matched scalar
or float-vector attributes, one unclipped solid triangle at a time, clip w=1,
one Position-derived float3 fragment varying, no uniforms, no depth/blend,
no culling, and full viewport/scissor (up to the private rasterizer's 8192
extent bound). The immutable linked RTSL artifact supplies the actual vertex
and fragment instructions. Unsupported operations and signatures report an
error, not silent success; this is not a general graphics pipeline yet.
Headless initialization accepts no optional features; swapchain and GLFW
symbols are absent. Calls use an exclusive caller, like the core loader.

Build `rt_software`, `test_software_clear`, `test_software_loader`,
`test_software_rasterizer`, `test_software_triangle` and
`test_software_draw`. The loader fixture checks actual core library
loading, clear/readback and absent swapchain on targets with native library
loader support. The direct exported-ABI fixtures exercise native
clear/readback, ownership, timeline, linked shader execution and directional
pixels without a GPU or a window.

Generate the unchanged neutral triangle shader's actual linked artifact:

```sh
rtslc examples/01-triangle/shader.rtsl -o examples/01-triangle/shader.rtslp
```

From a shell with byte-preserving redirection, run the direct ABI triangle
fixture and optionally request its ASCII PPM output:

```sh
test_software_draw < examples/01-triangle/shader.rtslp
test_software_draw ppm < examples/01-triangle/shader.rtslp > triangle.ppm
test_software_triangle ppm < examples/01-triangle/shader.rtslp > reference.ppm
```

The backend and private reference images should agree for this exact triangle.
They are CPU reference output, not proof of Vulkan presentation.
