<!-- oomp:reference:start -->
# Color LCD Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ca91f6888e5408bc2b79183f88dad11b2430f9e3bbc5b7a982cdce958eb04c7c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_spi_sparkfun` · partial · machine · 97 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ANALOG0](oomp_normalized/presentation/functional_blocks.html#B10) | Analog row | A0 through A5 have no other terminal in this export. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B11) | Shield supply | 3.3V feeds the panel. 5V feeds the VLED converter. VIN and RESET have no peer. |
| [DIGITAL_0_7](oomp_normalized/presentation/functional_blocks.html#B12) | Switch row | D3, D4 and D5 can reach S4, S3 and S1 through SJ2, SJ1 and SJ3 respectively. |
| [DIGITAL_8_13](oomp_normalized/presentation/functional_blocks.html#B13) | Panel bus | D8, D9, D11 and D13 feed reset, select, data and clock dividers. |
<!-- catalogue-blocks:end -->
