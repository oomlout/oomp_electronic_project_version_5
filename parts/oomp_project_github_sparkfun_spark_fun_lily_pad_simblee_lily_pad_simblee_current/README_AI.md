<!-- oomp:reference:start -->
# Lily Pad Simblee

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f7fabb6b899e85762a3bce40515f916913a901df2ca8fa6dea6598e690616329`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_simblee_sparkfun` · proposed · machine · 107 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 6 | B14, B3, B4, B5, B10 | 38.97 |
| `5V` | supply | 7 | B1, B7, B2, B13, B11, B3 | 36.05 |
| `GND` | return | 21 | B14, B3, B1, B6, B12, B13, B9, B11, B4, B5, B10 | 41.06 |
| `ISO_PAD` | return | 3 | B10 | 3.52 |
| `Net-(U1-EN)` | control | 2 | B11, B3 | 27.16 |
| `PROG` | control | 2 | B9, B1 | 2.55 |
| `STAT` | control | 2 | B2, B1 | 5.81 |
| `V_BATT` | supply | 4 | B1, B7, B12 | 20.42 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
