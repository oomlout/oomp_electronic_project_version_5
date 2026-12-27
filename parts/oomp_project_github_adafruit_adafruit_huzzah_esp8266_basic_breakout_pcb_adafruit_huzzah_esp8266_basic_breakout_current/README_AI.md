<!-- oomp:reference:start -->
# Adafruit HUZZAH ESP8266 Basic Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `756c8557f42f825b7dbfb48eb9ef6c6c38ad03a78077f5621f790d7ab0c59220`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp8266_adafruit` · proposed · machine · 81 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals + Digital I/O | Exposes ADC, CH_PD, GND, GPIO12, GPIO13, GPIO14, GPIO16 and more · connects to X1 ESP-12 / D1 1n4148 |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, GND, GPIO0, GPIO2, GPIO4, GPIO5, GPIO15 and more · connects to X1 ESP-12 / SW2 KMR2 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXD_5V, TXD, VIN · connects to D2 1n4148 / X1 ESP-12 |
<!-- catalogue-blocks:end -->
