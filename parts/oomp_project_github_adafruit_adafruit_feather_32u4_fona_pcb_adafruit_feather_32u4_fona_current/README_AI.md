<!-- oomp:reference:start -->
# Adafruit Feather 32u4 FONA

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b384bda62e0c64e29ee8785d591ee8f4b1619145a245ed741d1be809df3e6b34`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_feather_adafruit` · partial · machine · 275 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm SIM800H versus SIM800L and the X7 part used on the FM antenna path.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [X5](oomp_normalized/presentation/functional_blocks.html#B26) | Microphone pair | MIC2+ and MIC2- from the modem. |
| [X6](oomp_normalized/presentation/functional_blocks.html#B27) | Speaker pair | SPEAKER2+ and SPEAKER2- from the modem. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B28) | Modem controls | D5, D6 and D9 reach UART_DTR, UART_RTS and UART_RXD via D1, D3 and D9. The modem TX line is separate. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B29) | Feather serial I/O | MISO, MOSI, SCK and A0 through A5 reach IC1. KEY reaches the modem and SJ1. |
<!-- catalogue-blocks:end -->
