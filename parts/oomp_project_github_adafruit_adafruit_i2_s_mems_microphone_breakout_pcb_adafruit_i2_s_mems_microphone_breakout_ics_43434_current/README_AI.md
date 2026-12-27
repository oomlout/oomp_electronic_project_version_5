<!-- oomp:reference:start -->
# Adafruit I2 S MEMS Microphone Breakout ICS 43434

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_i2_s_mems_microphone_breakout_pcb_adafruit_i2_s_mems_microphone_breakout_ics_43434_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_i2_s_mems_microphone_breakout_pcb_adafruit_i2_s_mems_microphone_breakout_ics_43434_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fc533f9ca4444225146936bf6ebad92ee6e574bcc731a39130ea5fa2eec646a9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 22 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_mems_microphone_breakout_pcb_adafruit_i2_s_mems_microphone_breakout_ics_43434_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | I²S microphone | BCLK and WS reach IC1 directly, DATA via R1. SELECT has a pull-down. Pins 1 and 2 supply VDD and GND. |
<!-- catalogue-blocks:end -->
