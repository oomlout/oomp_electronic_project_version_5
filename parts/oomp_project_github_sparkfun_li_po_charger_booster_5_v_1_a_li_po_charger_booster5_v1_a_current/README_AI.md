<!-- oomp:reference:start -->
# Li Po Charger Booster5 V1 A

[Definition](../../config/part_details/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `544df9173d970ad311a900aa760d29607229b8400dcb4492942cdb57658b6aba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_boost_sparkfun` · proposed · machine · 82 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5VIN` | supply | 5 | B1, B15, B12, B4 | 11.38 |
| `EN` | control | 3 | B10, B16, B2 | 16.28 |
| `GND` | return | 19 | B2, B1, B5, B15, B12, B13, B9, B11, B3, B8, B6, B7 | 3.78 |
| `Net-(L1-2)` | switch_node | 2 | B2 | 3.79 |
| `Net-(TP1-1)` | control | 3 | B4, B18, B1 | 13.46 |
| `Net-(U1-PROG)` | control | 2 | B7, B1 | 3.57 |
| `Net-(U2-FB)` | feedback | 3 | B3, B2 | 4.54 |
| `VBATT` | supply | 9 | B2, B1, B14, B16, B17 | 46.73 |
| `VCC` | supply | 8 | B2, B5, B6, B11, B3 | 19.12 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
