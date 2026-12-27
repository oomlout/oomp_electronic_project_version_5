<!-- oomp:reference:start -->
# Li Power Boost Converter

[Definition](../../config/part_details/oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2d541e19e512aaf49aeffa36913a2a2b164899d9a6bc4411183d6bced89baf41`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_boost_sparkfun` · proposed · machine · 44 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 2 | B2 | 7.94 |
| `5V` | supply | 2 | B2 | 2.19 |
| `FB` | feedback | 3 | B2, B1 | 4.53 |
| `GND` | return | 15 | B1, B6, B4, B5, B3, B2 | 9.27 |
| `Net-(U1-VAUX)` | supply | 2 | B1 | 4.69 |
| `VCC` | supply | 5 | B1, B6, B2 | 15.13 |
| `VIN` | control, supply | 9 | B1, B3, B4, B5 | 40.34 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
