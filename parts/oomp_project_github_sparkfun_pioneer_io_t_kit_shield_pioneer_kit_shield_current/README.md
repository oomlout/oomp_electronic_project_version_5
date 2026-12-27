# Hardware/Pioneer_Kit_Shield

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

OOMP matched **22 of 34 eligible references (64.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_180000_ohm`](https://oom.lt/electronic_resistor_0603_180000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_820000_ohm`](https://oom.lt/electronic_resistor_0603_820000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| JP8 | XBEESMD | XBEE-SMD | No supported OOMP component family could be inferred. |
| JP9 | JUMPER-SMT_3_1-NC_PASTE_SILK | SMT-JUMPER_3_1-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| L1 | 1uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 | SO16 | No supported OOMP component family could be inferred. |
| U4 | PCA9306 | PCA9306DC | No supported OOMP component family could be inferred. |
| U5 | TPS62065 | WSON-8-PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pioneer_IoT_Kit_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers card select, data in, clock and XBee TX_LV. MISO and RX return directly. JP9 selects host-side I2C bias. J1 powers the U5 stage without data.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino shield | U2 connects host SPI to U1 via U3, UART to JP8 and I2C via U4 to J2. Analog, GPIO, reset and supplies reach JP4-7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Analog row | A0 through A5 pass directly to U2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital and UART | D2-7 and RX/TX meet U2. S1 grounds D7. TX reaches JP8 via U3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Host power | U2 VIN, IOREF, 5V, 3.3V, reset and returns plus an NC label. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | SPI and I2C | U2 card lines include CS, CD, MOSI, MISO and SCK. SCL/SDA reach U4. Also exposes AREF, ground and D9 at S2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | XBee socket rows | DIN takes TX_LV from U3. DOUT reaches host RX. DIO5 drives LED2 and U5 supplies VCC. |
<!-- catalogue-blocks:end -->
