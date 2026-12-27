<!-- oomp:reference:start -->
# Adafruit 3.5in 480x320 Resistive Touch

[Definition](../../config/part_details/oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5in_480x320_resistive_touch_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5in_480x320_resistive_touch_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fd167f025c8ab8fb7d9ad7152e632afc06bea4a1d0b91fa1607ee3a3c7b56161`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_spi_adafruit` · proposed · machine · 194 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5in_480x320_resistive_touch_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Parallel TFT and touch | Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | TFT, SD card and touch | LCD_WR clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel. |
<!-- catalogue-blocks:end -->
