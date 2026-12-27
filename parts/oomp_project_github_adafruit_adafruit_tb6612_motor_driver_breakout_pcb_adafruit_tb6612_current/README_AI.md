<!-- oomp:reference:start -->
# Adafruit TB6612

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tb6612_motor_driver_breakout_pcb_adafruit_tb6612_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tb6612_motor_driver_breakout_pcb_adafruit_tb6612_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6a3244dab3937f25595f5870e3130ee0caf313b145be79243943f2d4735572bc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_adafruit` · proposed · machine · 51 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tb6612_motor_driver_breakout_pcb_adafruit_tb6612_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Dual bridge controls | AIN1/2, BIN1/2 and PWMA/B are motor controls. STBY pulls to VCC. PWRIN reaches VMOTOR via Q1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Dual motor outputs | Pins 1–6 are MA1, MA2, GND, GND, MB2 and MB1. Each motor line reaches two U1 pads. |
<!-- catalogue-blocks:end -->
