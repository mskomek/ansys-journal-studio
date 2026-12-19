# Command research review

Generate a public packet using `scripts/plan_command_research.py` and the
packet IDs in `reports/command-builder/W06/research-packet-index.json`.
Use `--packet <id> --out <scratch-file>` to select a packet. The packet
contains command IDs, paths and scope only.

Build the research-only prompt from that packet.

```powershell
python scripts/research_prompt.py --packet <packet-file> --out <prompt-file>
```

Use the prompt only with the locally verified OpenCode HY4 Flash model and
the read-only web research permissions described in the execution protocol.

Research responses use an object with `packet_id` and `records`. Each
record follows the fields in
`docs/waves/command-builder/templates/research_record.example.json`.
Use the packet's exact scope and release identifier. An unknown mode stays
unknown until independently reviewed.

Run the structural check locally.

```powershell
python scripts/research_candidates.py --packet <packet-file> --response <response-file> --out <review-file>
```

Exit 0 means `REVIEW_REQUIRED`. Exit 1 means the response is incomplete
or has structural findings. Source claims remain unverified in either case.
Accessible source entries need HTTPS URLs, titles, matching release IDs,
locators, access dates and field paths. A complete signature requires
field-level claims for the command path, kind, prompt sequence, parameter
types and literal defaults.

Luna must open each primary source, check its scope and field claims, record
conflicts and licensing limitations, and test the resulting registry record
against the v2 schema and renderer. The structural checker performs no
network requests and never modifies the production registry.
