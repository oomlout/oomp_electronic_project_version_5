<!-- oomp:reference:start -->
# SparkFun Qwiic Pro Mini - ESP32

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2a149b3fb20890cfd48ef9f779c760ef69362d50b6aeaacd74a4edce4c8cf0e9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_wifi_sparkfun` · proposed · machine · 130 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B7) | ESP32 pins and rails | GPIO 25, 26, 32 to 35 and 37 to 39 accompany VCC, +3.3V and ground. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | ESP32 pins and reset | GPIO 4, 7, 8, 13, 14, 19 to 22 and 27 accompany reset and ground. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes ESP_1/TX, ESP_3/RX, GND, VCC · connects to U1 ESP32-PICO-V3-02 |
<!-- catalogue-blocks:end -->
