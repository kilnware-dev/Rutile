# Presentation extension

Headless core loading requires no swapchain or window-system symbols. To present,
include and import `rutile_ext_swapchain`, enable `RT_FEATURE_PRESENTATION` at
`rt::Init`, then call `rt::rtLoad_EXT_SWAPCHAIN()`. All five native swapchain
procedures are resolved transactionally before any becomes callable. A missing
procedure or failed cleanup registration returns false, leaving every slot null.

For GLFW, additionally import `rutile_ext_glfw` and call
`rt::rtLoad_EXT_GLFW()` after the swapchain extension. The GLFW load fails if
swapchain is not loaded. Destroy presentation objects before unloading, unload
GLFW first, then call `rt::rtUnload_EXT_SWAPCHAIN()`. It returns false while
GLFW is loaded, otherwise clears all swapchain slots and returns true; repeating
unload is harmless. `rt::Unload()` also clears loaded extension slots in reverse
registration order before unloading the backend.

The loader test uses three deliberately minimal ABI fixtures: a complete headless
core, an incomplete swapchain extension, and a complete presentation extension.
Build these three shared targets and `test_extension_loading`, then run the test.
They do not require a GPU or a window.
