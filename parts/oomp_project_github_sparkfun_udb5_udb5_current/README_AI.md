<!-- oomp:reference:start -->
# UDB5

[Definition](../../config/part_details/oomp_project_github_sparkfun_udb5_udb5_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_udb5_udb5_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `842c8a2d7e68641e36e1afb9112be68e2a3211b00724c305d8026152bd42a09b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_autopilot_sparkfun` · partial · machine · 369 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm GPS population. D2523T U6 and EM406 U9 share GPS_RX and GPS_TX but use different supplies and pad assignments.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_udb5_udb5_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP12](oomp_normalized/presentation/functional_blocks.html#B43) | Analog channels | AN15 through AN18 join U1. A ground pin provides the return. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B44) | Reset access | MCLR reaches U1 through R15 and has a pull-up at R12. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B45) | Ground row | All six contacts join the shared return. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B46) | I2C port 2 | SDA2 and SCL2 reach U1 alongside 3.3V and ground. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B47) | Interrupts | INT1 and INT2 reach U1 on separate contacts. |
| [O1](oomp_normalized/presentation/functional_blocks.html#B48) | Servo output 1 | U1 drives O1 alongside SVCC and ground. Check SJ1. |
| [O2](oomp_normalized/presentation/functional_blocks.html#B49) | Servo output 2 | U1 drives O2 alongside SVCC and ground. Check SJ1. |
| [O3](oomp_normalized/presentation/functional_blocks.html#B50) | Servo output 3 | U1 drives O3 alongside SVCC and ground. Check SJ1. |
| [O4](oomp_normalized/presentation/functional_blocks.html#B51) | Servo output 4 | U1 drives O4 alongside SVCC and ground. Check SJ1. |
| [O5](oomp_normalized/presentation/functional_blocks.html#B52) | Servo output 5 | U1 drives O5 alongside SVCC and ground. Check SJ1. |
| [O6](oomp_normalized/presentation/functional_blocks.html#B53) | Servo output 6 | U1 drives O6 alongside SVCC and ground. Check SJ1. |
| [O7](oomp_normalized/presentation/functional_blocks.html#B54) | Servo output 7 | U1 drives O7 alongside SVCC and ground. Check SJ1. |
| [O8](oomp_normalized/presentation/functional_blocks.html#B55) | Servo output 8 | U1 drives O8 alongside SVCC and ground. Check SJ1. |
| [I1](oomp_normalized/presentation/functional_blocks.html#B56) | Servo input 1 | Pin 3 reaches U1 I1 through R22. VCC and ground accompany the signal. |
| [I2](oomp_normalized/presentation/functional_blocks.html#B57) | Servo input 2 | Pin 3 reaches U1 I2 through R21. VCC and ground accompany the signal. |
| [I3](oomp_normalized/presentation/functional_blocks.html#B58) | Servo input 3 | Pin 3 reaches U1 I3 through R18. VCC and ground accompany the signal. |
| [I4](oomp_normalized/presentation/functional_blocks.html#B59) | Servo input 4 | Pin 3 reaches U1 I4 through R17. VCC and ground accompany the signal. |
| [I5](oomp_normalized/presentation/functional_blocks.html#B60) | Servo input 5 | Pin 3 reaches U1 I5 through R23. VCC and ground accompany the signal. |
| [I6](oomp_normalized/presentation/functional_blocks.html#B61) | Servo input 6 | Pin 3 reaches U1 I6 through R20. VCC and ground accompany the signal. |
| [I7](oomp_normalized/presentation/functional_blocks.html#B62) | Servo input 7 | Pin 3 reaches U1 I7 through R19. VCC and ground accompany the signal. |
| [I8](oomp_normalized/presentation/functional_blocks.html#B63) | Servo input 8 | Pin 3 reaches U1 I8 through R16. VCC and ground accompany the signal. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B64) | GPS port | GPS_RX and GPS_TX share U6, U9 and U1. Check the 5V contact before connecting. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B65) | SPI port 1 | SDI1, SDO1, SCK1 and SS1 reach U1 alongside 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B66) | Serial 2 | RX2, TX2, CTS2 and RTS2 join U1 with 3.3V and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B67) | Servo supply | SVCC feeds O1 to O8. Verify SJ1 and polarity. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B68) | Port A | RA1 and RA4 reach U1. Pin 1 is unassigned. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B69) | CAN logic | CRX and CTX reach U1 with 3.3V and ground. Use a transceiver for the differential bus. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B70) | Analog and port A | AN23, AN24 and RA5 reach U1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B71) | 5V supply | 5V and ground repeat the supply at U3 and JP6. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B72) | 5V supply | 5V and ground repeat the supply at U3 and JP6. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B73) | 5V supply | 5V and ground repeat the supply at U3 and JP6. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B74) | dsPIC programming | PGEC2 and PGED2 reach U1 with MCLR through R15. Check target 3.3V. |
<!-- catalogue-blocks:end -->
