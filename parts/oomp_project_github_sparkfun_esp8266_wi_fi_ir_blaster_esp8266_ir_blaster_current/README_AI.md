<!-- oomp:reference:start -->
# esp8266 ir blaster

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d1016a44c72e9a9b26b34dd7be63f3de5b8090b50e5d3fd5fdf16bac1d74fcf5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_remote_control_infrared_sparkfun` · proposed · machine · 82 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, DTR, GND, RXI, TXO · connects to U1 ESP-12S / C2 1.0uF |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Analog signals + Digital I/O | Exposes 3.3V, ADC, GND, IO2, IO5, IO12, IO14 and more · connects to U1 ESP-12S |
<!-- catalogue-blocks:end -->
