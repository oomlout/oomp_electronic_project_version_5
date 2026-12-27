<!-- oomp:reference:start -->
# MCP73871 Solar Charger v4

[Definition](../../config/part_details/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `53d5e4b8c75f065b76bc11023fa4fe006db9f8809a470c9c7a0be94af90d6c44`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_adafruit` · proposed · machine · 84 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `BATT` | supply | 6 | B9, B1, B10 | 37.02 |
| `GND` | return | 18 | B9, B1, B14, B11, B12, B10, B15, B2, B8, B7, B3 | 28.29 |
| `Net-(CN1-GND)` | return | 6 | B14, B16 | 13.98 |
| `Net-(CN4-PadVBUS)` | supply | 2 | B16, B17 | 2.98 |
| `Net-(IC1-/PG)` | control | 2 | B1, B4 | 21.56 |
| `Net-(IC1-STAT1/LBO)` | control | 3 | B5, B1, B13 | 16.81 |
| `Net-(IC1-STAT2)` | control | 3 | B6, B1, B13 | 29.22 |
| `Net-(IC1-THERM)` | control | 2 | B1, B3 | 8.96 |
| `VCC` | control, supply | 16 | B1, B18, B11, B13, B17, B2, B5, B6, B4 | 91.11 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
