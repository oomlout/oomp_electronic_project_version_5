<!-- oomp:reference:start -->
# Adafruit I2 S Amplifier BFF

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_i2_s_amplifier_bff_pcb_adafruit_i2_s_amplifier_bff_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_i2_s_amplifier_bff_pcb_adafruit_i2_s_amplifier_bff_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `eeffb74b5c65490a6410a5ed66cda43712bf8aa1303db15cfb91f78e47a68beb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_adafruit` · proposed · machine · 73 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_amplifier_bff_pcb_adafruit_i2_s_amplifier_bff_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | I²S DIN | DIN reaches U1 directly and has a link via SJ3 to A0. Cut state unknown. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | I²S LRCLK | LRCLK reaches U1 directly and has a link via SJ2 to A1. Cut state unknown. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | I²S BCLK | BCLK reaches U1 directly and has a link via SJ1 to A2. Cut state unknown. |
<!-- catalogue-blocks:end -->
