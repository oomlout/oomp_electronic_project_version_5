<!-- oomp:reference:start -->
# Adafruit AD849x Thermo

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ad8495_breakout_pcb_adafruit_ad849x_thermo_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ad8495_breakout_pcb_adafruit_ad849x_thermo_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3703fa9956c021f27d2aa2fec71a741ab1b9b4dbacd1fc2533036eddfc4aa5ad`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_adafruit` · proposed · machine · 35 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ad8495_breakout_pcb_adafruit_ad849x_thermo_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Amplified output | Pin 3 takes VOUT. Pin 1 feeds VCC via FB1. Pins 2 and 4 are ground. |
<!-- catalogue-blocks:end -->
