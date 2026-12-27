<!-- oomp:reference:start -->
# Spark Fun RFM22 SHield

[Definition](../../config/part_details/oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ae297a48d125999b4672b5c76e03865810e9cbc38e6d7b802dddd5c732779936`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_shield_spi_sparkfun` · proposed · machine · 93 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino radio interface | 3V-MISO, 5V-MOSI and 5V-SCK serve the radio alongside ARST, VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Antenna feed | ANT reaches U2 directly. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Control contacts | 5V-NSEL reaches a selectable radio branch. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Control contacts | SDN reaches a selectable radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B14) | Control contacts | 3V-GPIO2 reaches a selectable radio branch. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Control contacts | 3V-NIRQ reaches a selectable radio branch. |
<!-- catalogue-blocks:end -->
