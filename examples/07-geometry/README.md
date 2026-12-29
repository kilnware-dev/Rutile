# Geometry

Dormant until the RTSL geometry-stage contract is implemented. The original host supplies three vertices; the geometry stage emits a shifted shadow triangle, ends its strip, then emits the original triangle.

`geometry.rtsl.proposed` preserves the intended `triangle<Vertex>` input, `triangle_strip<Vertex, 8>` output, `emit` and `end` operations. The primitive types, implicit return initialization/completion and native geometry topology/stage capability require an approved definition and implementation. The host renderer remains in `main.cb`; no executable target or external shader artifact is published until the real shader can be linked.
