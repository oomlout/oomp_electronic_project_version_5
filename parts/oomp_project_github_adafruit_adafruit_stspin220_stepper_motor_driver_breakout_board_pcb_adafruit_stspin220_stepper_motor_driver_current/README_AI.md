<!-- oomp:reference:start -->
# Adafruit STSPIN220 Stepper Motor Driver

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `699b28d125f369e094559c6ea227a9d23cbf98fe979c9df982882f04520010b6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_stepper_adafruit` · proposed · machine · 84 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Stepper control | STEP, DIR, MS1 and MS2 reach X1. RESET shares STBY and ENABLE shares FAULT. VDD feeds R1 bias. |
<!-- catalogue-blocks:end -->
