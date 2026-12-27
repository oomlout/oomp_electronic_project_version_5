<!-- oomp:reference:start -->
# Serial 7 Segment Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `13e3eb4cfa902ded2ea9d45d10f1e0647fe1e86b79118aedc6b30fa32a69dbd2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_serial_sparkfun` · proposed · machine · 126 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | RX and TX reach the ATmega. JP1 adds DTR coupling to reset. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B14) | Arduino segment display | SCL and SDA reach the display board. Check JP3 and JP4 for RX and select routing. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | RX and TX reach the ATmega. JP1 adds DTR coupling to reset. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B16) | AVR programming | MOSI, MISO, SCK and RESET reach the ATmega alongside VCC and ground. |
<!-- catalogue-blocks:end -->
