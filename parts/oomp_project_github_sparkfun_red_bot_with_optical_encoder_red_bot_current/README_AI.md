<!-- oomp:reference:start -->
# Red Bot

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `89dcc0b3911fd87a2ef493856531f8642b509b1b6d4eb82866925bddd639f5a9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_robot_sparkfun` · proposed · machine · 290 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP16](oomp_normalized/presentation/functional_blocks.html#B25) | Battery supply | GND to MOD1. V_BATT to U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Motor output | L01 to U2. L02 to U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B27) | Motor output | R01 to U2. R02 to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Motor output | R01 to U2. R02 to U2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | Motor output | L01 to U2. L02 to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B30) | Serial sensors | SENSOR_0/SW_TXO and SENSOR_1/SW_RXI reach U1. Check software serial selection. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_2 to U1. SENSOR_3 to U1. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B32) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_4 to U1. SENSOR_5 to U1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B33) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_6 to U1. SENSOR_7 to U1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B34) | Servo pairs | GND to MOD1. SERVO_1 to U1. SERVO_2 to U1. V_GATED to JP9. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B35) | Servo pairs | GND to MOD1. SERVO_3 to U1. SERVO_4/MOSI to U1. V_GATED to JP8. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B36) | 5V rails | Only 5V and GND are assigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B37) | 5V rails | Only 5V and GND are assigned. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B38) | AVR programming | MISO, SCK and SERVO_4/MOSI reach U1. Check loading on JP9 before programming. |
| [MOD1](oomp_normalized/presentation/functional_blocks.html#B39) | XBee socket | XBEE_TXO and XBEE_RXI are radio serial. DIO3 reaches U6. Check the fitted radio and routing. |
<!-- catalogue-blocks:end -->
