<!-- oomp:reference:start -->
# Adafruit Feather 32u4 RFMxx

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6dd00a7e259cbe87854aee1e938804cc2c387fafa67ee3cacd7f974bc12445b5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 162 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ANT0](oomp_normalized/presentation/functional_blocks.html#B13) | Antenna feed | Exposes ANT · connects to U4 RFM69HCW_SMT / X2 uFL |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Control and status | Use the control or status pins · Exposes 2, 3, 5, 6, 9, 10, 11 and more · connects to IC1 ATMEGA32U4-MU / R3 100k |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | SPI access | Access the synchronous serial bus · Exposes +3V3, 0, 1, A0, A1, A2, A3 and more · connects to IC1 ATMEGA32U4-MU / U4 RFM69HCW_SMT |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Radio digital I/O | Access DIO2 and DIO3 on the RFM69HCW. |
<!-- catalogue-blocks:end -->
