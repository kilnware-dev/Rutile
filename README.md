# Rutile

Rutile is an explicitly loaded graphics API written in [Cinnabar](https://github.com/kilnware-dev/Cinnabar). It defines a common interface for graphics operations, while individual backends implement those operations. Applications explicitly select and load their rendering backend.

## Features

- Explicit control over buffers, textures, samplers, framebuffers, and graphics programs.
- Command buffers, queues, and synchronization.
- Explicitly selected and loaded rendering backends.
- Windowing and swapchain support through separate extensions.
- Native integration with [RTSL](https://github.com/kilnware-dev/RTSL), including shader-generated CBI interfaces for vertex layouts.

## Backends

| Backend | Status |
| --- | --- |
| Vulkan | In active development, with GPU rendering and presentation support. |
| Software | CPU reference renderer, useful for testing and validation. |
| OpenGL | Placeholder for a future implementation. |

## Building Rutile

Rutile is built using [Crucible](https://github.com/kilnware-dev/Crucible).

The current project configuration expects the Rutile and RTSL repositories to be next to one another, with shared compiled libraries in a sibling `libs/` directory:

```text
Projects/
  Rutile/
  RTSL/
  libs/
```

You will need the matching Cinnabar standard library, the RTSL compiler (`rtslc`), and GLFW for the windowed examples. The Windows configuration expects `glfw3.lib` in the shared library directory. The Vulkan backend also requires a working Vulkan loader and driver.

Make sure Crucible and rtslc are available on your PATH, then run `crucible` from the Rutile repository root.

Build the Vulkan backend and the triangle example in the workspace terminal:

```text
build rt_vulkan
build 01_triangle
run 01_triangle
```

RTSL shader interfaces are generated during compilation. The shader declarations and the Cinnabar code use the same interface rather than maintaining duplicate vertex layouts.

## Using Rutile in another Cinnabar project

Build the `rutile` target and the backend you intend to use. Add the directory containing the resulting Rutile CBI and static library to your project's `library-paths`, alongside the matching standard-library artifacts. Make the backend shared library available to the application at runtime.

Import the API in your source:

```cinnabar
include <rutile>;
import <rutile>;
```

The application explicitly loads the desired backend using `rt::LoadDevelopment`, then calls `rt::Init` with its required features. After rendering, destroy the resources, call `rt::Exit`, and unload the backend with `rt::Unload`.

The [triangle example](examples/01-triangle) demonstrates a complete windowed application, including loading presentation extensions and creating resources.

### Using Rutile from C

The backend entry points expose a C ABI, so Rutile is not restricted to Cinnabar applications. A C application can use the API by implementing a compatible loading harness, declaring the required ABI types and function signatures, and resolving the backend's exported functions. A ready-made C binding is not currently provided.

## Examples

- `01_triangle`: a simple rendered triangle.
- `02_spinning_cube`: a rotating 3D cube.
- `08_voxel_renderer`: voxel rendering.

## Testing

The debug profile includes native tests. Run them using Crucible's `test` command:

```text
test rutile
test rt_software
test rt_vulkan
test 01_triangle
test 02_spinning_cube
```

Use `check <target>` for source validation without running tests. The `release-tests` profile runs tests with optimization enabled. Software and headless rendering checks validate shader execution and rendered output independently of window presentation.

## Development status

Rutile is under active development. The backend architecture, resource management, and shader integration are evolving alongside Cinnabar, Crucible, and RTSL.
