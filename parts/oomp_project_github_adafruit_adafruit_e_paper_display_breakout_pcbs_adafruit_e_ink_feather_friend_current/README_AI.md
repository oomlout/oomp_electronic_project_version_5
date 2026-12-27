<!-- oomp:reference:start -->
# Adafruit e Ink Feather Friend

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2609fd4883688be873e58a08e792805fdc815d581883a5a4740dace87328257e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_host_shield_feather_eink_adafruit` · partial · machine · 164 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check IC5 AXP803 value against AXP083 symbol and Q5 IRLML0100 against IRLML2060 before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B6) | SPI access | Access the synchronous serial bus · Exposes 3.3V, GND, H, I, J, K, MISO and more · connects to U4 23K256-I/SN / X1 MICROSD |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes H, I, J, K · connects to SJ3 SOLDERJUMPER_CLOSED / SJ2 SOLDERJUMPER_CLOSED |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | SPI access | Access the synchronous serial bus · Exposes 3.3V, GND, MISO, MOSI, RESET, SCLK · connects to U4 23K256-I/SN / X1 MICROSD |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Feather battery and enable | These contacts repeat MS1 VBAT and EN. |
<!-- catalogue-blocks:end -->
