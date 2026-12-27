<!-- oomp:reference:start -->
# RGB Matrix

[Definition](../../config/part_details/oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6984e10d0ce8dab51087d213f24da5836d17bc75cad698ad5b349e4a68609140`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_matrix_sparkfun` · proposed · machine · 217 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | SPI feed | MOSI, SCK and CS reach IC3. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI return | MISO, SCK and CS reach IC3. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Matrix rows 5–8 | ROW5 to ROW8 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Matrix rows 1–4 | ROW1 to ROW4 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B20) | AVR programming | MISO, MOSI, SCK and RST reach IC3. Supply and ground complete the ISP row. |
<!-- catalogue-blocks:end -->
