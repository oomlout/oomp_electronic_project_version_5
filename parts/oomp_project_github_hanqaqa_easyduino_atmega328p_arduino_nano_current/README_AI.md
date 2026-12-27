<!-- oomp:reference:start -->
# ATmega328P Arduino Nano

[Definition](../../config/part_details/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3d7207d747ac88a2833d5653a8da7f779603114df3f9737f4be55b8638e102d8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_hanqaqa` · proposed · machine · 169 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [A1](oomp_normalized/presentation/functional_blocks.html#B12) | Nano rows | Expose U1 PD0/1 shared with U3, digital I/O, ADC and AREF, reset and rails. PB3-5 also reach J2 for ISP. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | AVR programming | MISO, MOSI and SCK plus reset, +5V and ground reach U1 for in-system programming. |
<!-- catalogue-blocks:end -->
