<!-- oomp:reference:start -->
# Spark Fun AVR Stick

[Definition](../../config/part_details/oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `243922f1552e45889dddfc99948588b2815c0096015efc6523293be97beb2476`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_usb_sparkfun` · proposed · machine · 50 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | VCC tap | VCC reaches the USB edge VBUS. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Return | GND connects to IC1 and USB ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | AVR control | D4 and D3 reach PB4 and PB3. RST reaches IC1 and JP3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Shared ISP pins | D+, D- and D1 share SCK, MOSI and MISO with JP3. R1 and R2 lead to USB. |
<!-- catalogue-blocks:end -->
