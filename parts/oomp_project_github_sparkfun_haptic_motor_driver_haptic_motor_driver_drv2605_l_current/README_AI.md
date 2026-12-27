<!-- oomp:reference:start -->
# Haptic Motor Driver DRV2605 L

[Definition](../../config/part_details/oomp_project_github_sparkfun_haptic_motor_driver_haptic_motor_driver_drv2605_l_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_haptic_motor_driver_haptic_motor_driver_drv2605_l_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9da79b68ab5625fca8cd8eca655450880ad417428a867b7cc1556470e3288d5b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_sparkfun` · proposed · machine · 29 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_haptic_motor_driver_haptic_motor_driver_drv2605_l_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Actuator output | Pins 1 and 2 connect directly to U1 OUT- and OUT+ respectively. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Haptic control | EN and IN/TRIG reach U1. SCL and SDA have pull paths via R1 and R2 to I2C0. Pins 5–6 are VCC and GND. |
<!-- catalogue-blocks:end -->
