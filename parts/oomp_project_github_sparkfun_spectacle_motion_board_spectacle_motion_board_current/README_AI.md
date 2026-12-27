<!-- oomp:reference:start -->
# Spectacle Motion Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `32d5eafb776c803720bdbb8acbea568db384e48542b931b00160e787d2117191`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_servo_controller_sparkfun` · proposed · machine · 141 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B14) | PWM outputs | SERVO_0 through SERVO_4 each have 5V and ground. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B15) | PWM outputs | SERVO_0 through SERVO_4 each have 5V and ground. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B16) | PWM outputs | SERVO_0 through SERVO_4 each have 5V and ground. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | PWM outputs | SERVO_0 through SERVO_4 each have 5V and ground. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B18) | PWM outputs | SERVO_0 through SERVO_4 each have 5V and ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | SWD debug | SWD_CLK and SWD_DATA reach U1 with XRES and supply contacts. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RXI and TXO accompany ground. |
<!-- catalogue-blocks:end -->
