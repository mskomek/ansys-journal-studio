# System Coupling continuation audit

**PARTIAL**. Luna reviewed W12-C04 `096c928` and W12-C05 `f759c35`.
The 25.2 examples support input-file participant creation, an interface using
participant variables, two-sided data transfers and a bare solve call.
These are documented subsets, with unknown full signatures and defaults.
The interface and transfer forms require existing Python variables.

OpenCode Go listed and ran `opencode-go/hy4-flash`. The first probe could
not fetch the developer portal. The second produced 6 completed fetches,
8 fetch errors and 18 searches. Its event log SHA-256 is
`a9b27568fbc79f3af03efd73d14a2184f8e47abc4608770b05517fa77968601a`.
Search snippets were treated as candidates. Luna opened the versioned
Ansys Help participant, interface, interactive-solve and Forte example pages.
The old developer.ansys.com command-reference URL redirected to
developer.synopsys.com home during verification. The 25.1 command pages
were inspected only as historical corroboration. The 25.2 interface guide
uses different argument names from the Forte example. Only the latter form
is rendered here. Full API inventory and conflicting forms remain open.

Source response SHA-256 values

- Participant guide `1035cd53141aba73cdcf6070c96c48bf021bd235f75b24c82743a7ea26a2bc77`
- Interface guide `6ad0011f717cd1909f7149fc3bbaf94448d01a75b785597ddd86c6b510fbe502`
- Interactive solve `7ddda845ab61230192f7eeb2d26361e64e23f939b7577936a197f553555d18ac`
- Forte example `32dae315875c00dc1d30ce41192a2ec60452207374585625927186dcd499b583`

280 Windows tests passed at C05. The log SHA-256 is
`d35c254c0385ca61c8cd1fa1912d85c28473d60ab2252f98ef4534d3ef84dc13`.
Ruff and diff checks passed. Runtime verification and source rights remain
unverified. No real System Coupling session was run.
