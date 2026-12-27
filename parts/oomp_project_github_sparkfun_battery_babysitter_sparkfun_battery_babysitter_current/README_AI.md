<!-- oomp:reference:start -->
# sparkfun battery babysitter

[Definition](../../config/part_details/oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8e544dd3ca6ba648f2239a12b0830180374622f69f22e08b49ece8de5112c18e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_gauge_sparkfun` · proposed · machine · 133 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `1.8V` | supply | 3 | B2, B17 | 20.18 |
| `BATTERY_IN` | supply | 6 | B2, B21, B15 | 18.51 |
| `EN1` | control | 3 | B4, B1 | 7.43 |
| `EN2` | control | 3 | B4, B1 | 8.74 |
| `GND` | return | 36 | B1, B2, B26, B19, B24, B20, B21, B15, B25, B22, B23, B12, B6, B7, B8, B9, B14, B5, B4, B11 | 10.78 |
| `ILIM` | control | 3 | B9, B1 | 21.44 |
| `ISET` | control | 3 | B8, B1 | 22.14 |
| `V_BATT` | supply | 6 | B1, B2, B5 | 20.13 |
| `V_PU` | supply | 4 | B12, B3, B13 | 14.63 |
| `V_USB` | supply | 6 | B1, B26, B19, B24, B20 | 27.03 |
| `~{CE}` | control | 3 | B18, B14, B1 | 24.87 |
| `~{CHG}` | control | 2 | B10, B1 | 22.39 |
| `~{PGOOD}` | control | 2 | B11, B1 | 13.76 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
