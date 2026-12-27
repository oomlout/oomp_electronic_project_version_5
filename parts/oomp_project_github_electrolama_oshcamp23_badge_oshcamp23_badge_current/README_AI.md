<!-- oomp:reference:start -->
# OSHCamp 2023 Badge

[Definition](../../config/part_details/oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b27797e96f91e3c1678357181db1596f463e0bc89ae0673e36d84e330654a15e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_badge_electrolama` · partial · machine · 240 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

missing pad C25.1 | split or absent net GND at C25.1 | missing pad C25.2 | split or absent net VCC at C25.2 | missing pad C26.1 | split or absent net GND at C26.1 | missing pad C26.2 | split or absent net VCC at C26.2 | missing pad C27.1 | split or absent net GND at C27.1 | missing pad C27.2 | split or absent net VCC at C27.2 | missing pad C28.1 | split or absent net GND at C28.1 | missing pad C28.2 | split or absent net VCC at C28.2 | missing pad C29.1 | split or absent net GND at C29.1 | missing pad C29.2 | split or absent net VCC at C29.2 | missing pad C32.1 | split or absent net GND at C32.1 | missing pad C32.2 | split or absent net VCC at C32.2 | missing pad C33.2 | split or absent net GND at C33.2 | missing pad C33.1 | split or absent net VCC at C33.1 | missing pad C34.2 | split or absent net GND at C34.2 | missing pad C34.1 | split or absent net VCC at C34.1 | terminal difference GND [('C10', '2'), ('C12', '1'), ('C13', '1'), ('C14', '1'), ('C15', '1'), ('C16', '1'), ('C17', '1'), ('C18', '2'), ('C25', '1'), ('C26', '1'), ('C27', '1'), ('C28', '1'), ('C29', '1'), ('C32', '1'), ('C33', '2'), ('C34', '2')] | terminal difference VCC [('C10', '1'), ('C12', '2'), ('C13', '2'), ('C14', '2'), ('C15', '2'), ('C16', '2'), ('C17', '2'), ('C18', '1'), ('C25', '2'), ('C26', '2'), ('C27', '2'), ('C28', '2'), ('C29', '2'), ('C32', '2'), ('C33', '1'), ('C34', '1')] | PCB electrical contacts without schematic membership | Unproven parallel capacitor references and alternative ESP sites. Confirm schematic to PCB association and population.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B31) | Serial boot | PC_RX and PC_TX join AUTORST_BOOT and AUTORST_EN. Check the selected processor and VCC. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B40)

Input side · IC3.24, MOD1.IO5, SW1.P$1, SW1.P$2

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
