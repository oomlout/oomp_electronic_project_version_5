<!-- oomp:reference:start -->
# Benchtop Power Supply

[Definition](../../config/part_details/oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e8c42d964dfd3a8aa191d8af1e1d6a5ea8023842082cf61c57d9a8a990f1bdd9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_distribution_atx_sparkfun` · proposed · machine · 47 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `-12V` | supply | 2 | B4, B10 | 21.96 |
| `-12V_P` | supply | 2 | B4 | 7.71 |
| `12V` | supply | 3 | B3, B10 | 95.09 |
| `12V_P` | supply | 2 | B3 | 7.71 |
| `3.3V` | supply | 5 | B2, B10 | 75.99 |
| `3.3V_P` | supply | 2 | B2 | 13.65 |
| `5V` | supply | 7 | B1, B10, B5 | 71.73 |
| `5V_P` | supply | 2 | B1 | 18.82 |
| `GND` | return | 14 | B10, B5, B6, B7, B8, B9, B11 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
