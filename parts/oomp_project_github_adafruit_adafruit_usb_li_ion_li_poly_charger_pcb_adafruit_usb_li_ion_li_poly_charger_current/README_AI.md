<!-- oomp:reference:start -->
# Adafruit USB Li Ion Li Poly Charger

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4f770f5a35ac698c28a2eaa397b94509caf25f2b8c09b2dd01a59c89db2b5169`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_adafruit` · proposed · machine · 51 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 8 | B1, B13, B10, B4, B5, B3 | 65.54 |
| `BATT` | supply | 7 | B1, B7, B12, B9, B8 | 49.12 |
| `GND` | return | 12 | B1, B13, B7, B12, B10, B9, B8, B6, B2 | 20.61 |
| `Net-(U1-PG)` | control | 2 | B3, B1 | 34.42 |
| `Net-(U1-PROG)` | control | 2 | B6, B1 | 28.21 |
| `Net-(U1-STAT1)` | control | 3 | B11, B4, B1 | 55.75 |
| `Net-(U1-STAT2)` | control | 3 | B11, B5, B1 | 30.20 |
| `Net-(U1-THERM)` | control | 2 | B2, B1 | 20.32 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
