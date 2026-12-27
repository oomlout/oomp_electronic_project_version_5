<!-- oomp:reference:start -->
# Spark Fun Proto Shield Kit

[Definition](../../config/part_details/oomp_project_github_sparkfun_arduino_proto_shield_bare_pcb_spark_fun_proto_shield_kit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_arduino_proto_shield_bare_pcb_spark_fun_proto_shield_kit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d7aeaad6eb7b6d70320badae0b722ca6c558427d97f63b192555d619245862b8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_sparkfun` · proposed · machine · 273 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_proto_shield_bare_pcb_spark_fun_proto_shield_kit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B80) | Arduino prototype I/O | Digital and analog positions share the rows with SCL, SDA, RX, TX and reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B81) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [GND0](oomp_normalized/presentation/functional_blocks.html#B82) | Ground access | Shared contacts on GND. |
| [JP_2](oomp_normalized/presentation/functional_blocks.html#B83) | Control contacts | D2_NC reaches the R4 bias branch. |
| [JP_3](oomp_normalized/presentation/functional_blocks.html#B84) | LED contacts | The JP3 and JP4 nets reach L1 and L2. |
| [JP_4](oomp_normalized/presentation/functional_blocks.html#B85) | LED contacts | The JP3 and JP4 nets reach L1 and L2. |
| [UNK5V0](oomp_normalized/presentation/functional_blocks.html#B86) | Power rails | Shared contacts on 5V. |
| [GND_RAIL_2](oomp_normalized/presentation/functional_blocks.html#B87) | Ground access | Shared contacts on GND. |
| [VDD_RAIL0](oomp_normalized/presentation/functional_blocks.html#B88) | Common prototyping strip | 4 contacts share one net without a remote component |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B89) | Host breakout | A1, A2 and A5 share the six-pin host row. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B90) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [GND_RAIL_1](oomp_normalized/presentation/functional_blocks.html#B91) | Ground access | Shared contacts on GND. |
| [UNK5V_RAIL0](oomp_normalized/presentation/functional_blocks.html#B92) | Power rails | Shared contacts on 5V. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B93) | Power and control | VIN, ground, reset and host supplies share this row. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B94) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B95) | Host bus row | SCL/SDA and D8–13 with AREF and ground. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B98) | Programming lands | Only power and reset have peers. MISO_NC, MOSI_NC and SCK_NC end here. |
<!-- catalogue-blocks:end -->
