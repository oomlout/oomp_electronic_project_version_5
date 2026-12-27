<!-- oomp:reference:start -->
# Adafruit LC709203 F Li Poly Li Ion Fuel Gauge and Battery Monitor

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cdf53ccf3fd681e1f5ae890e934823b35e245d82930b58ecf8f8a62d58207d0e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_fuel_gauge_adafruit` · proposed · machine · 48 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 9 | B8, B3, B5, B4, B6, B7 | 5.68 |
| `THERM` | control | 3 | B3, B2 | 6.81 |
| `VBAT` | supply | 4 | B8, B5, B6, B7 | 18.22 |
| `VCC` | supply | 7 | B3, B4, B1 | 50.33 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
