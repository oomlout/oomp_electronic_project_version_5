<!-- oomp:reference:start -->
# Spark Fun ESP32 Thing Plus DMX to LED Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_esp32_thing_plus_dmx_to_led_shield_spark_fun_esp32_thing_plus_dmx_to_led_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_esp32_thing_plus_dmx_to_led_shield_spark_fun_esp32_thing_plus_dmx_to_led_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d240218b1e19e00097941cd5a2c087be7b6823cda346a3f28b6ae7af52b13afe`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_rs485_sparkfun` · proposed · machine · 132 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_esp32_thing_plus_dmx_to_led_shield_spark_fun_esp32_thing_plus_dmx_to_led_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B22) | Pixel data and supply | DATA3 reaches U2 A3 alongside 5 V. SCL, SDA, GPIO, VBAT and EN have no peers. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B23) | DMX logic | 485/RX, 485/TX and enable reach the optocouplers. DATA1/2 and LED-CLOCK reach U2. |
<!-- catalogue-blocks:end -->
