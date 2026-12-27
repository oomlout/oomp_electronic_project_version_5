<!-- oomp:reference:start -->
# REV10a

[Definition](../../config/part_details/oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `468b22398253083c00acd322aae056c7951cbb94c2fbb7bc9a79a5d4851c17c6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_bus_analyzer_dangerousprototypes` · partial · machine · 842 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J301](oomp_normalized/presentation/functional_blocks.html#B137) | Bus interface | BPIO0 to BPIO7 share J302. Check U301 to U308 direction, PULLUP_EN and VREF_VOUT before connecting. |
| [J201](oomp_normalized/presentation/functional_blocks.html#B138) | SWD debug | SWCLK and SWDIO reach U103 with ground. This socket omits target power. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED719](oomp_normalized/presentation/functional_blocks.html#B2) → [LED707](oomp_normalized/presentation/functional_blocks.html#B2) → [LED713](oomp_normalized/presentation/functional_blocks.html#B2) → [LED715](oomp_normalized/presentation/functional_blocks.html#B2) → [LED716](oomp_normalized/presentation/functional_blocks.html#B2) → [LED717](oomp_normalized/presentation/functional_blocks.html#B2) → [LED718](oomp_normalized/presentation/functional_blocks.html#B2) → [LED714](oomp_normalized/presentation/functional_blocks.html#B2) → [LED712](oomp_normalized/presentation/functional_blocks.html#B2) → [LED710](oomp_normalized/presentation/functional_blocks.html#B2) → [LED708](oomp_normalized/presentation/functional_blocks.html#B2) → [LED706](oomp_normalized/presentation/functional_blocks.html#B2) → [LED702](oomp_normalized/presentation/functional_blocks.html#B2) → [LED701](oomp_normalized/presentation/functional_blocks.html#B2) → [LED704](oomp_normalized/presentation/functional_blocks.html#B2) → [LED703](oomp_normalized/presentation/functional_blocks.html#B2) → [LED705](oomp_normalized/presentation/functional_blocks.html#B2) → [LED720](oomp_normalized/presentation/functional_blocks.html#B2)

Input side · R502.2 (1K, other side U503.13)

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
