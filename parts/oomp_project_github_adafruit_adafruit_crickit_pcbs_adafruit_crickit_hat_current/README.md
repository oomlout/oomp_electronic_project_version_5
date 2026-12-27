# Adafruit Crickit HAT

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

OOMP matched **34 of 65 eligible references (52.3%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 83 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C7, C16, C17, C19, C21, C24 | 10 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C11, C12, C18, C20, C22, C23 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWERFAIL0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWEROK0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R7, R15, R18 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R9, R10 | 3 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_510_ohm`](https://oom.lt/electronic_resistor_0603_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C10 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| CN1 | 4U#20329 | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| D1 | MBA120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBA120 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | FERRITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| GPIO1 | 3x8 FEMALE | 3X08 | No supported OOMP component family could be inferred. |
| IC1 | ATSAMD21G | TQFN48_7MM | No supported OOMP component family could be inferred. |
| IC2 | ULN2003AD | SO16 | No supported OOMP component family could be inferred. |
| IC3 | 74AHCT1G125DBV | SOT23-5_1 | No supported OOMP component family could be inferred. |
| IC4 | TPS259573 | WSON8 | No supported OOMP component family could be inferred. |
| JP2 | 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| JP8 | 5pin 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| NEOPIX0 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| ON/OFF0 | MSS-22C01G2 | EG1390 | No supported OOMP component family could be inferred. |
| Q2 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| R1 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RPI1 | RASPBERRYPI_BPLUS_HAT_SMTTHM_SLOTS | PI_HAT_SMTTHM_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| SERVO0 | 3x4 Male | 3X04 | No supported OOMP component family could be inferred. |
| SW1 | EVQQ2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | mic5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | DRV8833PWPR | HTSSOP16 | No supported OOMP component family could be inferred. |
| U3 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Crickit_PCBs)


<!-- catalogue-blocks:start -->
## Functional blocks

The Raspberry Pi uses IC1 for control and U3 for I2S audio to X1. Keep PI_5V and 5.0V separate. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

66 blocks · 381 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B36) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B37) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B38) | Coprocessor reset | SEESAW_RESET joins IC1, SW1 and R17. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B39) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B40) | Pi robotics host | PI_SCL, PI_SDA, PI_RX and PI_TX reach IC1. BCLK, LRCLK and DIN feed U3. Check paired contacts and PI_5V. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B48)

Input side · IC1.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
