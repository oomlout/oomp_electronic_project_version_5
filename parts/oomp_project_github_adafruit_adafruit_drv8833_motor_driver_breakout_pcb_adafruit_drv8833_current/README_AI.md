<!-- oomp:reference:start -->
# Adafruit DRV8833

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `503f323422298ce6d6347f6a2e9f72be5479bcf12d921b685260fe02700d4601`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_adafruit` · proposed · machine · 52 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Bridge A outputs | AOUT1 and AOUT2 reach U1 bridge A. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Bridge B outputs | BOUT1 and BOUT2 reach U1 bridge B. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Current sense | ASEN and BSEN reach R2 and R1. Check SJ1 and SJ2 for shunts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Dual bridge control | AIN1/2 and BIN1/2 control U1. SLEEP and NFAULT share the row with VMOTOR and GND. |
<!-- catalogue-blocks:end -->
