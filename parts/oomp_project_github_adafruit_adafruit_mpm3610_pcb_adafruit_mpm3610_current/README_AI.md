<!-- oomp:reference:start -->
# Adafruit MPM3610

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9d388bee68e0694e3e28381ea0ad8c44fe969708a655fbf13101d85415c6dc69`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_adafruit` · proposed · machine · 30 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mpm3610_pcb_adafruit_mpm3610_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 6 | B1, B3, B2 | 10.29 |
| `EN` | control | 3 | B1, B3, B4 | 11.90 |
| `FB` | feedback | 3 | B1, B2 | 3.21 |
| `GND` | return | 8 | B1, B3, B2 | 1.59 |
| `SW` | switch_node | 3 | B1 | 0.00 |
| `VCC` | supply | 1 | B1 | 0.00 |
| `VIN` | supply | 4 | B1, B3, B4 | 10.67 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
