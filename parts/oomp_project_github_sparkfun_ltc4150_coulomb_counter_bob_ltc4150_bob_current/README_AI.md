<!-- oomp:reference:start -->
# LTC4150 BOB

[Definition](../../config/part_details/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `87fd947fb116d17623f316017ecc171f52953c3f023b8b3e10f04ee9c137c07b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_coulomb_counter_sparkfun` · proposed · machine · 50 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B5, B6, B8, B7, B2, B3 | 5.78 |
| `IN` | feedback | 5 | B5, B6, B1 | 14.32 |
| `Net-(U1-~{SHDN})` | control | 4 | B3, B1 | 15.09 |
| `OUT` | feedback, supply | 6 | B1, B8 | 21.87 |
| `VIO` | supply | 4 | B7, B4, B3 | 45.87 |
| `~{SHDN}` | control | 4 | B7, B3 | 17.06 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
