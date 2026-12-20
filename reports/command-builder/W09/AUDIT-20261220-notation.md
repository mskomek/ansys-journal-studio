# MAPDL syntax notation inventory

**PARTIAL**. W09-C22 `2664ca8` opens each page linked by the 25.2
command dictionary. The live index contains the same 1,370 unique labels
as the pinned dictionary. Its response SHA-256 is
`3c3adff4b4dad85a921e17bcf2c3507bff5d5546ec1ff63b94d6cf92ce67f3b4`.
Each page response is hashed in `notation.json`. The response bytes can
vary with site instrumentation.

The parser extracted 1,346 syntax lines containing 5,702 field entries,
including unused placeholders. Another 122 parsed lines have no fields.
Twenty-four lines have unsupported notation and remain unparsed.
The 1,320 non-complete records with parsed syntax expose read-only field
names in the browser. Their command kind and rendering permissions remain
unchanged. The five legacy-only paths remain outside the dictionary scope.

The 26 previously complete MAPDL signatures matched the parsed syntax
field order. This comparison does not validate defaults, conditional
semantics, aliases or runtime behavior. No defaults were inferred by the
inventory parser. Source rights remain unverified.

OpenCode Go HY4 Flash research log SHA-256
`aff258ba4b818531a9fdf51f42d734e8f170a06c0aff2c25b64d527ed26424cb`.
The full 290-test Windows suite, Ruff and diff checks passed. Log SHA-256
`1d8f96412cce00b4950d1ef4a492e4b965a71187270aac83fd14cdbe51d2b8ee`.
