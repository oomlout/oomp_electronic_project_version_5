<!-- oomp:reference:start -->
# Electric Imp imp002 Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_electric_imp_imp002_breakout_electric_imp_imp002_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_electric_imp_imp002_breakout_electric_imp_imp002_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ad2fb737ff8eba27297e237713f69408041b60390080b2ebd8faec0d6885be5f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_electric_imp_sparkfun` · proposed · machine · 120 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_electric_imp_imp002_breakout_electric_imp_imp002_breakout_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | reference_or_sense, supply | 14 | B1, B16, B14, B17, B15, B3, B12, B6, B7 | 98.81 |
| `GND` | feedback, return | 35 | B1, B16, B14, B17, B15, B6, B12, B10, B8, B11, B2, B4, B5, B7, B13 | 0.00 |
| `Net-(L1-1)` | switch_node | 2 | B1 | 2.86 |
| `Net-(Q1-G)` | supply | 4 | B2, B13 | 25.69 |
| `VBAT` | supply | 3 | B8, B11, B2 | 11.52 |
| `VDDA` | supply | 5 | B6, B12, B7 | 54.91 |
| `VIN` | control, supply | 7 | B1, B2, B10, B5 | 38.68 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
