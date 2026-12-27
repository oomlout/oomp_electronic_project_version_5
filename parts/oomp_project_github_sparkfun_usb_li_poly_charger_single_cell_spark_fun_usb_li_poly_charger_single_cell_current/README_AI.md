<!-- oomp:reference:start -->
# Spark Fun USB Li Poly Charger Single Cell

[Definition](../../config/part_details/oomp_project_github_sparkfun_usb_li_poly_charger_single_cell_spark_fun_usb_li_poly_charger_single_cell_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_usb_li_poly_charger_single_cell_spark_fun_usb_li_poly_charger_single_cell_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6837574c4b5a605df8ac72bc60446e7416ac75b2e23166e376ef852d458bc3fa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_sparkfun` · proposed · machine · 47 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_usb_li_poly_charger_single_cell_spark_fun_usb_li_poly_charger_single_cell_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 13 | B1, B9, B5, B6, B7, B8, B3, B10 | 3.97 |
| `Net-(D1-PadA)` | supply | 2 | B2, B10 | 5.02 |
| `Net-(J2-+)` | supply | 6 | B1, B5, B6, B7, B8 | 36.23 |
| `Net-(U1-STAT)` | control | 2 | B4, B1 | 9.20 |
| `Net-(U1-VIN)` | supply | 6 | B1, B2, B4 | 31.96 |
| `PROG` | control | 3 | B3, B1 | 24.37 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
