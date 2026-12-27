<!-- oomp:reference:start -->
# Adafruit MAX17048 STEMMA

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_max17048_pcb_adafruit_max17048_stemma_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_max17048_pcb_adafruit_max17048_stemma_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `dd37e221fe148cf0dc38494b9012386d471fa79aa1f4a0a434efa70e630d4996`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_fuel_gauge_adafruit` · partial · machine · 58 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify the MAX17048 device mapping. X3 SDA and SCL labels oppose the connector functions in both original files.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max17048_pcb_adafruit_max17048_stemma_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 17 | B9, B10, B2, B8, B5, B3, B6, B7, B4 | 5.68 |
| `VBAT` | supply | 6 | B9, B8, B11, B6, B7, B4 | 24.01 |
| `VCC` | supply | 9 | B10, B2, B3, B1, B11 | 56.63 |
| `VDD` | supply | 2 | B11, B4 | 4.48 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
