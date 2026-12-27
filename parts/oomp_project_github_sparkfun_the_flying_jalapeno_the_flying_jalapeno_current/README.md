# HARDWARE/The Flying Jalapeno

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

OOMP matched **54 of 82 eligible references (65.9%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 97 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C9, C13, C17, C18, C19, C21, C22 | 11 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3, D4, D6 | 4 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R15, R21 | 3 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R10, R12, R13, R17, R28, R30, R32, R33, R37 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R16, R19 | 3 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R20, R22, R23, R24, R25, R31 | 8 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R18 | 3 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R29 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R14, R34 | 3 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R26, R27 | 2 | [`electronic_resistor_0603_22000000_ohm`](https://oom.lt/electronic_resistor_0603_22000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R35, R36 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | NIC_10X10.5_CAP | Component family was inferred, but package size was not. |
| C5 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 100uF | NIC_10X10.5_CAP | Component family was inferred, but package size was not. |
| C10 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D5 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | 7V | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP2 | FTDI | FTDI_DEVICE_RA_SMT | No supported OOMP component family could be inferred. |
| JP3 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP4 | 2x30 RA FEMALE HEADER | FLYING_JALAPENO_V3_F | Component family was inferred, but package size was not. |
| Q1 | BSS138, 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | NDP6020P | TO220V | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | NDP6020P | TO220V | Component family was inferred, but package size was not. |
| Q6 | BSS138, 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA2560AU | TQFP100 | No supported OOMP component family could be inferred. |
| U2 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| U3 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| U4 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| U5 | PCA9306 | PCA9306DC-1_1 | No supported OOMP component family could be inferred. |
| U6 | 3.3V MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/The_Flying_Jalapeno)


<!-- catalogue-blocks:start -->
## Functional blocks

U5 translates SCL1 and SDA1. Q2 and Q4 control the V1 and V2 high-side switches. Check rail settings before attaching the fixture.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

79 blocks · 364 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B67) | Fixture I/O | SCL1 and SDA1 reach U5. PB1 to PB3 share JP3. Three UART pairs, A0 to A12 and V1/V2 reach the fixture. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B68) | AVR programming | PB1, PB2, PB3 and RESET reach U1. The serial programming pins also reach JP4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B69) | FTDI serial | Q1 and Q6 couple the serial pair. Check DTR and FTDI_VCC. |
<!-- catalogue-blocks:end -->
