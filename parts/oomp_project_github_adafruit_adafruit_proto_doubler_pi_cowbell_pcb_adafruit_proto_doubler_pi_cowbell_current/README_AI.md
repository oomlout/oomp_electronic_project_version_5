<!-- oomp:reference:start -->
# Adafruit Proto Doubler Pi Cowbell

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8c47d3eb091576435c5d2f8e576f7c1bfc6d73dc50cc4f9559b667643e3bbc34`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_picowbell_adafruit` · partial · machine · 445 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 11 | B12, B13, B11, B10, B8 | 62.23 |
| `GND` | return | 95 | B1, B14, B12, B13, B11, B5, B9, B10, B7, B8, B4, B2, B3, B16, B6 | 374.02 |
| `Net-(U1-PROG)` | control | 3 | B2, B1 | 2.64 |
| `Net-(U1-STAT)` | control | 3 | B4, B1 | 2.38 |
| `Net-(U1-VBAT)` | supply | 2 | B15, B1 | 2.84 |
| `VBAT` | supply | 4 | B14, B3, B15, B6 | 11.34 |
| `VBUS` | supply | 14 | B1, B12, B13, B10, B4, B3 | 65.15 |
| `VREF` | reference_or_sense | 10 | B12, B13, B10, B8 | 40.24 |
| `VSYS` | supply | 11 | B12, B13, B10, B8, B3 | 49.14 |
| `~{EN}` | control | 11 | B12, B13, B5, B10, B8 | 87.34 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
