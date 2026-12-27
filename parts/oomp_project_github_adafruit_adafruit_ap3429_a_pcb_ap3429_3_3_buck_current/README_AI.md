<!-- oomp:reference:start -->
# AP3429 3.3 Buck

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ap3429_a_pcb_ap3429_3_3_buck_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ap3429_a_pcb_ap3429_3_3_buck_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `840dc3e0969f8114516f607052866234831a2393bb0ece43c4872f35baed3bdd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_adafruit` · partial · machine · 23 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ap3429_a_pcb_ap3429_3_3_buck_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 5 | B1, B3, B2 | 17.15 |
| `EN` | control | 3 | B1, B3, B4 | 10.75 |
| `FB` | feedback | 3 | B1, B2 | 3.28 |
| `GND` | return | 6 | B1, B3, B2 | 9.18 |
| `Net-(IC1-SW)` | switch_node | 2 | B1 | 2.20 |
| `VIN` | supply | 4 | B1, B3, B4 | 5.37 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
