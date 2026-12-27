<!-- oomp:reference:start -->
# Spark Fun Servo Trigger

[Definition](../../config/part_details/oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `15e9692db4739608f64aa38d8254ab697d94a19d7a3810d3581430638bebc3b1`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_servo_controller_sparkfun` · proposed · machine · 58 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Trigger input | BTN and ground allow an external trigger contact. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes GND, VCC |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Exposes GND, VCC |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Servo PWM | MOSI/PWM is shared with programming header JP9. VCC and ground accompany the signal. |
<!-- catalogue-blocks:end -->
