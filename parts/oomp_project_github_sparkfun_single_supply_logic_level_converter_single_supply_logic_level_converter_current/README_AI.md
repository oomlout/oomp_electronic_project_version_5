<!-- oomp:reference:start -->
# Single Supply Logic Level Converter

[Definition](../../config/part_details/oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3d501e80965e1e19e907b24be9392791e24899325aeaafd709049103f46d6bca`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_level_translation_sparkfun` · proposed · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5V` | control, supply | 8 | B13, B1, B5, B2, B11, B3 | 38.14 |
| `FB` | feedback | 3 | B2, B1 | 5.89 |
| `GND` | return | 24 | B12, B13, B1, B3, B4, B6, B7, B5, B10, B2, B11 | 11.76 |
| `Net-(U2-VAUX)` | supply | 2 | B1 | 1.97 |
| `VCCA` | supply | 9 | B12, B3, B5, B4, B11 | 60.45 |
| `VIN` | control, supply | 7 | B1, B10 | 22.68 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
