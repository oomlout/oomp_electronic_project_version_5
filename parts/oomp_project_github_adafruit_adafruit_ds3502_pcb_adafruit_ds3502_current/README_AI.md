<!-- oomp:reference:start -->
# Adafruit DS3502

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ds3502_pcb_adafruit_ds3502_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ds3502_pcb_adafruit_ds3502_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6546ba3c5f90dac50c518ac7b4374fbcd14558dfe0e83a00b7977dd5aea930ee`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_potentiometer_adafruit` · proposed · machine · 54 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ds3502_pcb_adafruit_ds3502_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | Pot control | SCL and SDA reach the DS3502. A0 and A1 select the address. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Pot terminals | RL, RW and RH are the ends and wiper. Pin 4 feeds VBIAS. Check SJ3 before tying RH to V+. |
<!-- catalogue-blocks:end -->
