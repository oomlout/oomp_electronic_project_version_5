<!-- oomp:reference:start -->
# Boost

[Definition](../../config/part_details/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_boost_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_boost_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `84fdb66961af2d0926c110d8f0e8bcfcff14d7099647c519718b1843e8486318`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_boost_sparkfun` · partial · machine · 39 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_boost_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN` | control | 3 | B4, B8, B1 | 13.26 |
| `GND` | return | 10 | B1, B6, B5, B2, B3 | 0.00 |
| `Net-(L1-2)` | switch_node | 2 | B1 | 6.07 |
| `Net-(U$3-FB)` | feedback | 4 | B2, B1 | 6.55 |
| `VBATT` | supply | 5 | B1, B7, B8 | 25.07 |
| `VCC` | supply | 7 | B1, B3, B5, B2 | 13.68 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
