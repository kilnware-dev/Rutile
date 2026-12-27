# Headless software backend (clear/readback milestone)

The shared backend implements the actual required Rutile core ABI. It owns
RGBA8_UNORM single-mip 2D textures, color views, framebuffers, recorded color
clear commands and synchronous graphics queues/timepoints. A clear does not
modify the attachment until submission. Readback copies packed texels from
the requested valid range. Framebuffer/view/texture dependencies and recorded
references prevent destruction while still retained.

Headless init accepts no optional features; swapchain and GLFW symbols are
absent. Operations not implemented in this milestone report
`feature_not_supported` instead of silently succeeding. Shader/program,
vertex buffer and draw support are not yet implemented. Calls use an exclusive
caller, like the existing core loader.

Build `rt_software`, `test_software_clear` and `test_software_loader`.
The direct ABI fixture tests recorded execution, readback bytes, partial
ranges, timeline, invalid handles and ownership errors without any GPU or
window. The loader fixture checks the actual shared library through the
public core API and verifies that the optional swapchain extension cannot
be loaded. It requires a working native library loader for the target.
