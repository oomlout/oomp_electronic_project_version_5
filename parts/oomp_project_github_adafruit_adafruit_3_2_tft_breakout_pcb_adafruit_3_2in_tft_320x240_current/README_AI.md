<!-- oomp:reference:start -->
# Adafruit 3.2in TFT 320x240

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `343c10c088f641582dac1c812c93407bfa58730ab3759c7e599d5567a6925e71`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_spi_adafruit` · proposed · machine · 199 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Parallel TFT and touch | Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B21) | TFT, SD card and touch | LCD_RS clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel. |
<!-- catalogue-blocks:end -->
