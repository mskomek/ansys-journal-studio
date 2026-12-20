# MAPDL mesh and load evidence

**PARTIAL**. W09-C20 `0bdc791` promotes MSHAPE using its two
documented fields and context-dependent omission behavior. No literal
default is inferred. ESIZE, LESIZE, BF and BFE retain partial signatures.
The verified defaults are LESIZE SPACE 1.0 and LAYER1/LAYER2 0.0,
BF MESHFLAG 0 and BFE STLOC 1. MESHFLAG has analysis restrictions.
OUTRES remains partial.

OpenCode Go `opencode-go/hy4-flash` completed six fetches and two searches.
Research log SHA-256
`0df332730c58e66fa051a90ab4ba7cf2e8e9ef82329249d340ba62e377686bbd`.
Luna opened the 25.2 command pages under
https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_cmd/

Response SHA-256 by page

- MSHAPE `2d74dfac426798716b07ac0b9c8a5eae3c70e9731ee76dd541763c041a6540a7`
- ESIZE `8046d275ddf78033d8d4345d22c513af40ac46f462189736a027d6f5f4a8e291`
- LESIZE `ed113947907525b1c3f3e91761115f6b3944c05db1da8d7e100ae9111b02aa5f`
- BF `813f2dad89785121341c86329a818602ed5d1b121bfa3ba32f2a440cf439fd57`
- BFE `dacd5e9a70b79fb50285bf1747f4f224584f9174b43640c9e76d4e12ea3fb71d`
- OUTRES `af0b737383215e14d17ccbfc65aaa27114ff6289c615bb0c8bd0943d717f44bd`

The first full test run failed because the catalog expectation still listed
the previous classifications. The expectation was updated to the reviewed
scope. The final 288 Windows tests, Ruff and diff checks passed.
Final log SHA-256 `731a49d5d92e04f610054dbbd042e603cbc3e0b6c1f95483d74732a5b66b3458`.
Runtime behavior and source rights remain unverified.
