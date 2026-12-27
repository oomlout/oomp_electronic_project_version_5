<!-- oomp:reference:start -->
# Adafruit TPS65131 Split Power Supply

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7a02a77497c5506cb42c00c33e983556eb97be92950127b93f74437ffbabe215`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_split_rail_adafruit` · partial · machine · 85 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check L1 and L2 YSMC0420V-4R7M against the NR401 land pattern before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tps65131_split_power_supply_pcb_adafruit_tps65131_split_power_supply_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+12V` | supply | 7 | B2, B4, B7, B1 | 17.07 |
| `-12V` | supply | 7 | B3, B7, B5, B1 | 30.31 |
| `BSW` | switch_node | 2 | B2, B1 | 8.06 |
| `ENABLE` | control | 4 | B7, B8, B1 | 22.98 |
| `FBN` | feedback | 4 | B5, B1 | 10.88 |
| `FBP` | feedback | 4 | B4, B1 | 6.03 |
| `GND` | return | 21 | B2, B1, B6, B3, B7, B4 | 8.93 |
| `VDD` | supply | 7 | B1, B7, B2, B8, B6 | 13.18 |
| `VIN` | supply | 3 | B6, B1 | 3.43 |
| `VREF` | reference_or_sense | 3 | B1, B5 | 4.09 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
