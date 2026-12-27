<!-- oomp:reference:start -->
# MM Qwiic Carrier Double

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e05d17149118b0c0f6bc0b8d9067fcc4dac790295bb864f6423a9afa26e00579`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 175 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 8 | B6, B14, B15, B7, B17 | 82.84 |
| `GND` | return | 35 | B4, B1, B5, B7, B12, B16, B6, B11, B13, B14, B15, B8, B9, B10, B19, B18 | 6.40 |
| `N$2` | control | 2 | B8, B1 | 2.41 |
| `N$8` | control | 2 | B2, B1 | 1.69 |
| `VIN` | supply | 9 | B3, B4, B15, B5 | 29.29 |
| `VREG_EN` | control | 4 | B5, B4 | 8.49 |
| `V_BATT` | supply | 5 | B1, B3, B11, B13 | 21.66 |
| `V_USB` | supply | 6 | B1, B2, B3, B16 | 39.92 |
| `V_USB_2` | supply | 3 | B3 | 8.01 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
