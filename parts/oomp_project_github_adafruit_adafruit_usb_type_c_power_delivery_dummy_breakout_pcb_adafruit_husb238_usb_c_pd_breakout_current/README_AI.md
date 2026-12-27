<!-- oomp:reference:start -->
# Adafruit HUSB238 USB C PD Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a8dd78e5b4d4d073b758f45b8f1836803dc222198c2863067090018d7b5a5da8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_usb_pd_adafruit` · proposed · machine · 74 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 16 | B4, B10, B11, B12, B7, B1, B2, B9, B5, B8 | 5.91 |
| `Net-(X3-ISET)` | control | 3 | B2, B5 | 4.71 |
| `Net-(X3-VIN)` | supply | 3 | B4, B5 | 4.02 |
| `Net-(X3-VSET)` | control | 6 | B1, B5 | 29.53 |
| `VBUS` | supply | 7 | B3, B4, B9 | 29.44 |
| `VOUT` | supply | 6 | B10, B11, B12, B6, B3, B8 | 15.20 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
