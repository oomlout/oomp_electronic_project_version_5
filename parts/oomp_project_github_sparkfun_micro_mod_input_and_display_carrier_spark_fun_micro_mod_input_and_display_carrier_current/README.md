# Hardware/SparkFun_MicroMod_Input_and_Display_Carrier

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **28 of 53 eligible references (52.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 93 other references. The PCB contains 107 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6, C7, C12 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C13 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R9, R10 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R13 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_1206_10_ohm`](https://oom.lt/electronic_resistor_1206_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D4 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D5 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D6 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D7 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D8 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| J2 | MICRO-SD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J3 | USB-C_Prog | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J5 | 2.4" TFT | FPC05040-17204 | No supported OOMP component family could be inferred. |
| J7 | CORTEX_JTAG_DEBUG | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| LS1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 1.1A/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | Joystick | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| U2 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| U5 | AP7361C-33FGE | UDFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Input_and_Display_Carrier)


<!-- catalogue-blocks:start -->
## Functional blocks

J3 shield lands have no original signal. J1 M.2 connects SPI to J2/J5. U2 ATTINY84 reads buttons and shares SCL/SDA with the J4 programming pads. BYP can bridge F2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | Host signals | RX1/TX1, A0/A1 and CAN-RX/TX reach J1 with V_USB, 3.3V and ground. CAN pins are logic, without a transceiver. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | SWD programming | Access MicroMod J1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D3](oomp_normalized/presentation/functional_blocks.html#B3) → [D4](oomp_normalized/presentation/functional_blocks.html#B3) → [D5](oomp_normalized/presentation/functional_blocks.html#B3) → [D6](oomp_normalized/presentation/functional_blocks.html#B3) → [D7](oomp_normalized/presentation/functional_blocks.html#B3) → [D8](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · J1.42

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
