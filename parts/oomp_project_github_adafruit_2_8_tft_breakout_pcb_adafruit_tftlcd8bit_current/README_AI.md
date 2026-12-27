<!-- oomp:reference:start -->
# Adafruit tftlcd8bit

[Definition](../../config/part_details/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `72d259ee9db131b5e549acc048da10d953229a5910fcb2f3279a9dfb0e9e2bd6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_adafruit` · proposed · machine · 145 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [UNK1X20BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B6) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
| [UNK2X10BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
<!-- catalogue-blocks:end -->
