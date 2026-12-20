# CFD-Post continuation audit

**PARTIAL**. Luna reviewed the diff through `b1bf00abb614ee8065dab94ba8f4669fb4c74db7`.
The 25.2 hardcopy and chart reference pages establish the positional forms.
The serializer restricts accepted names and rejects control characters and
unsupported quoting. The browser displays documented preconditions as warnings.

The import, export, calculate and delete pages establish action names and some
fields. Requiredness, defaults and complete prompt behavior were not established.
These rows remain partial and rendering is rejected. Export and calculate rely
on singleton objects. No CCL settings were inferred from GUI labels.

265 Windows tests passed, including partial-render rejection and browser search.
Log SHA-256 `87f3ff6e8baaff26c82010cebd6ce559b7fd8d0337747bcfeb64aeeab69d88be`.
Ruff and `git diff --check` passed. ANSYS runtime tests remain NOT_RUN.
