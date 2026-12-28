# Windows generated cube verification

The Windows x64 native-host debug validation of Rutile commit
`33a9cca06f4bccdc380121822fe1a4180651c26a` (tree
`029bf20f2ce83dc120a9fd98cc1f96191bf54deb`) passed on 2026-12-28.

Toolchain:

- Crucible bootstrap at `02f05f6ba0b34f92301b39ac721bb638078f4e01`, edition 12-2026,
  CBI-7; installed executable SHA-256
  `65d84823221fae6dba5e5755481839f66072beb04fa8553e570250fdcf286a18`.
- Standard library sources at `5bb2b39ac420d1433f510164e9bdcda59da7af58`;
  clib and Windows providers from the installed 02f05f6 toolchain.
- RTSL producer and IR sources at `28008714afa1b0f1cc3809d58fe4eb5ec6eb4be6`;
  native rtslc.exe SHA-256
  `42a9dc7f4f6d6a73f6fa02085b145a4476aaa9bb28f39e0543f38f6870f1b0ad`.
- Microsoft Visual Studio 2022 Community MSVC 14.44.35207 Hostx64/x64
  cl.exe, valid Microsoft signature; SHA-256
  `e87e78b3ef6580b75aebda843f8a22e874612d9f766344046551399f898eb226`.

The isolated validation manifest kept the original host, debug profile,
providers, and the exact `rt_software` and `test_software_cube_draw` target
definitions. Other targets were omitted from this disposable manifest, whose
only external-tool mappings pinned the two verified absolute executable
paths. No tracked build source was changed. The actual RTSL sidecar preparation
script ran before the shared tests.

The native shared library built successfully; `run --tests rt_software`
reported all eight tests passed and returned process exit code 0:

- check_software_clear
- check_software_cube_vertex
- check_software_draw
- check_software_interpreter
- check_software_rasterizer
- check_software_triangle
- check_software_fragment_position_rejection
- check_voxel_shader

The actual software draw and independent reference PPMs each contained 196751
bytes and had identical SHA-256:
`d9a8066b61812cb91ef8724ffa70bdd560d4ec2e7dd17b766aec2ed7d9bc70ad`.

In a separate private Crucible shell, checking the dedicated cube executable
without external frontend authorization failed with CAT1007 on its actual
cube.rtsl. A single authorized `trust frontends` command then announced the
pinned .c Microsoft compiler and .rtsl RTSL producer **for this session**.
The actual generator/native C payload was compiled (the compiler reported
`crucible-foreign-78edc5.c`), the executable built successfully, and
`run --tests test_software_cube_draw` printed
`PASS check_software_cube_draw` with process exit code 0. No manual shader
embedding, CBI substitution, or vertex layout redeclaration was used.
The fresh cube PPM contained 196751 bytes; SHA-256:
`bb242c3af6fe0103fd9b31fcf6cb9af95d8bac2aa9debe3427a9f113a5555b7e`.
The original cube pixel, depth, clipping, and ownership checks ran unchanged.

The owned shell exited successfully; temporary validation state and
session-local trust did not change the live projects or global configuration.
This is a native-host debug/headless verification, not a release-tests (O2),
GUI/presentation, or cross-target validation. The software renderer remains
the existing reference interpreter.
