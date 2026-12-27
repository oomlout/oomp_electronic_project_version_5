<!-- oomp:reference:start -->
# Serial LCD Backpack

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c3e37dcee1b76ba38aacd46c7cb14badb3587cba8fe94b00e49050519c92f01e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_sparkfun` · proposed · machine · 57 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Serial LCD receive | RX reaches PIC RB2/RX and JP4. No TX contact. VCC and GND supply the backpack. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | LCD control and contrast | E, R/W and RS reach RA0, RA3 and RA1. CONTRAST reaches R2 wiper between VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | LCD data and lighting | D4–7 reach RB0, RB1, RB3 and RB4. BL+ comes from Q1 collector. Pin 1 is GND. |
<!-- catalogue-blocks:end -->
