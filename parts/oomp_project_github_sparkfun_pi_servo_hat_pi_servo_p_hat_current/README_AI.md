<!-- oomp:reference:start -->
# Pi Servo p HAT

[Definition](../../config/part_details/oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ea1307598543ca22e2feeb97a05511d2b1e86c8ce4f14b0594e602ecce48e4de`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_servo_sparkfun` · proposed · machine · 313 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B42) | Servo 7 | U1 CH7 with SERVO and GND. Confirm supply and loading. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B43) | Servo 8 | U1 CH8 with SERVO and GND. Confirm supply and loading. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B44) | Servo 9 | U1 CH9 with SERVO and GND. Confirm supply and loading. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B45) | Servo 10 | U1 CH10 with SERVO and GND. Confirm supply and loading. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B46) | Servo 11 | U1 CH11 with SERVO and GND. Confirm supply and loading. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B47) | Servo 12 | U1 CH12 with SERVO and GND. Confirm supply and loading. |
| [J16](oomp_normalized/presentation/functional_blocks.html#B48) | Servo 13 | U1 CH13 with SERVO and GND. Confirm supply and loading. |
| [J17](oomp_normalized/presentation/functional_blocks.html#B49) | Servo 14 | U1 CH14 with SERVO and GND. Confirm supply and loading. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B50) | Servo 15 | U1 CH15 with SERVO and GND. Confirm supply and loading. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B51) | Servo 0 | U1 CH0 with SERVO and GND. Confirm supply and loading. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B52) | Servo 1 | U1 CH1 with SERVO and GND. Confirm supply and loading. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B53) | Servo 2 | U1 CH2 with SERVO and GND. Confirm supply and loading. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B54) | Servo 3 | U1 CH3 with SERVO and GND. Confirm supply and loading. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B55) | Servo 4 | U1 CH4 with SERVO and GND. Confirm supply and loading. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B56) | Servo 5 | U1 CH5 with SERVO and GND. Confirm supply and loading. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B57) | Servo 6 | U1 CH6 with SERVO and GND. Confirm supply and loading. |
| [J21](oomp_normalized/presentation/functional_blocks.html#B58) | Rover serial | PI-TXO and RVR-TXO are separately labelled transmit paths with RVR-5V and GND. Check receive routing. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B59) | Pi host | LV_SCL and LV_SDA reach Q1 and Q4. PI-RXI and PI-TXO carry serial. Check 5V pads separately. |
<!-- catalogue-blocks:end -->
