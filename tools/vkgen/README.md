# Vulkan registry bindings (experimental)

Run `python tools/vkgen/generate.py /path/to/vk.xml` using Python 3.10+.
The checked-in output is generated from Vulkan 1.4.372. Target ABI: 64-bit
Linux and Windows. `vulkan.cb` registers and re-exports `core.cb`.
Platform files are opt-in. Include and import the desired file explicitly.

Foreign names retain the vk prefix because Crucible derives the external symbol
from the unqualified function name. `extern "system"` selects the system ABI
(Vulkan's calling convention on the intended 64-bit targets). No dynamic
function variables are generated. Extension entry points not exported by the
loader must be obtained using the typed PFN aliases and proc-address functions.

This is NOT a complete or compiler-validated Vulkan binding. See coverage.txt
for unsupported declarations and their dependent declarations. Untagged unions,
C bitfields, external platform/StdVideo headers and some base types are not
translated. Platform files may be incomplete or empty. Registry constants are
recorded in registry-values.tsv; general constants and macro helpers are not
all exposed as Cinnabar declarations. Nested pointer qualifiers, enum values,
aggregate layout, forward declarations, identifier collisions and calling ABI
require compilation and comparison with Vulkan-Headers before use. The
backend entry point is intentionally unchanged. error.cb is a proposed union
result adapter and is not yet registered with the backend.
