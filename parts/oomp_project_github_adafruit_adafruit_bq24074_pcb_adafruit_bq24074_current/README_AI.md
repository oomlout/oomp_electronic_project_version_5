<!-- oomp:reference:start -->
# Adafruit BQ24074

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `27b2b266c575f9af74ae990b92318e075eaff2b5a7797b435dad2b6f42e2ead5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_adafruit` · proposed · machine · 110 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN1` | control | 2 | B5, B1 | 4.77 |
| `EN2` | control | 2 | B5, B1 | 5.14 |
| `GND` | return | 31 | B13, B1, B14, B16, B8, B9, B10, B11, B12, B4, B5, B19, B3, B20, B18 | 11.81 |
| `ILIM` | control | 2 | B8, B1 | 2.79 |
| `ISET` | control | 5 | B16, B3, B1 | 16.84 |
| `THERM` | control | 3 | B16, B4, B1 | 20.86 |
| `VBUS` | supply | 7 | B1, B2, B16, B15 | 34.96 |
| `VLIPO` | supply | 6 | B13, B1, B16 | 14.02 |
| `VUSB` | supply | 3 | B2, B20 | 11.61 |
| `~{CE}` | control | 3 | B16, B12, B1 | 18.23 |
| `~{CHG}` | control | 3 | B16, B7, B1 | 22.33 |
| `~{PGOOD}` | control | 3 | B16, B6, B1 | 21.22 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
