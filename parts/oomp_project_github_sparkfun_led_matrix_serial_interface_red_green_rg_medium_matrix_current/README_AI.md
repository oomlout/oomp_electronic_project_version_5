<!-- oomp:reference:start -->
# RG Medium Matrix

[Definition](../../config/part_details/oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a565474d1f32e8ac1de89b2eb8b7a5f3ad6e9a9c421ac42c15bf67dbb7c7dd7d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_driver_led_matrix_sparkfun` · proposed · machine · 143 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Matrix SPI input | MOSI, SCK and CS reach IC3. Pins 5 and 6 carry VCC. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix SPI return | MISO, SCK and CS reach IC3. Pins 1 and 2 carry VCC. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Green matrix lines | IC2 G1 to G8 and ULN1 ROW_1 to ROW_4 reach this row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Red matrix lines | IC1 R1 to R8 and ULN1 ROW_5 to ROW_8 reach this row. |
<!-- catalogue-blocks:end -->
