<!-- oomp:reference:start -->
# Spark Fun Buck Boost

[Definition](../../config/part_details/oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `69bc4d292ed19c9847524b5fe253c27eef745d83359ffcf7c3e1dd195aac03db`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_boost_sparkfun` · proposed · machine · 66 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `FB` | feedback | 5 | B2, B1 | 17.67 |
| `GND` | control, feedback, return | 19 | B3, B1, B4, B5, B7, B6, B8, B2 | 3.63 |
| `Net-(U1-VAUX)` | supply | 2 | B1 | 4.72 |
| `PG` | control | 2 | B6, B1 | 27.97 |
| `VIN` | supply | 9 | B3, B6, B8, B1 | 26.47 |
| `VOUT` | supply | 9 | B4, B7, B6, B5, B2, B1 | 38.45 |
| `~{EN}` | control | 3 | B6, B1 | 24.61 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
