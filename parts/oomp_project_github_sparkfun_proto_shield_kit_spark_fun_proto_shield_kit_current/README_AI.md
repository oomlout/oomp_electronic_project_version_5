<!-- oomp:reference:start -->
# Spark Fun Proto Shield Kit

[Definition](../../config/part_details/oomp_project_github_sparkfun_proto_shield_kit_spark_fun_proto_shield_kit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_proto_shield_kit_spark_fun_proto_shield_kit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0650aa3542db0433103f759fd70369092f343bae0062b1a28f45f34731d74c21`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_prototype_shield_sparkfun` · proposed · machine · 125 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_shield_kit_spark_fun_proto_shield_kit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B5) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | D8–13, AREF and ground reach the host rows. |
| [JC1](oomp_normalized/presentation/functional_blocks.html#B8) | Control contacts | RES reaches S2 and R4. |
| [JC2](oomp_normalized/presentation/functional_blocks.html#B9) | LED taps | Each tap reaches one LED branch. |
| [JC3](oomp_normalized/presentation/functional_blocks.html#B10) | LED taps | Each tap reaches one LED branch. |
| [SL7](oomp_normalized/presentation/functional_blocks.html#B11) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [SL8](oomp_normalized/presentation/functional_blocks.html#B12) | Power and control | VIN, ground, reset and host supplies share this row. |
| [SL5](oomp_normalized/presentation/functional_blocks.html#B13) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [SL6](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | D8–13, AREF and ground reach the host rows. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 5V. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Ground access | Shared contacts on GND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Power and control | VIN, ground, reset and host supplies share this row. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B21) | Programming lands | Only reset and power have peers. MISO, MOSI and SCK end at the programming lands. |
<!-- catalogue-blocks:end -->
