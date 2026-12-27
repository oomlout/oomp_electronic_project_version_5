# Hardware/Top pHAT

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

OOMP matched **17 of 36 eligible references (47.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 76 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C10, C11, C12 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9 | 4 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D2 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D3 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D6 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| J1 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J3 | 2.4" TFT | FPC05040-17204 | No supported OOMP component family could be inferred. |
| LS2 | CVS-1508 | CVS-1508_PCBSPKR | No supported OOMP component family could be inferred. |
| Q2 | 1.1A/60V/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | Joystick | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| U1 | Raspberry Pi Header | RASPBERRY_PI_SHIELD_BOTTOM_ENTRY_NOHOLES | No supported OOMP component family could be inferred. |
| U2 | ADMP401 | ADMP401 | No supported OOMP component family could be inferred. |
| U3 | ADMP401 | ADMP401 | No supported OOMP component family could be inferred. |
| U4 | WM8960 | QFN-32 | No supported OOMP component family could be inferred. |
| U5 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| Y1 | 24 MHz | RESONATOR-SMD-3.2X2.5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Top_pHat)


<!-- catalogue-blocks:start -->
## Functional blocks

U4 handles codec audio and J3 handles TFT SPI. U5 has ISP test pads J2 on MISO, SCL, SDA and reset. Check bus sharing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 235 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi host | SDA and SCL are shared. SCK, SDI and SDO reach J3. ADC-DAT, DAC-DAT, BCLK and DAC-LRC carry audio. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B23) → [D2](oomp_normalized/presentation/functional_blocks.html#B24) → [D3](oomp_normalized/presentation/functional_blocks.html#B25) → [D4](oomp_normalized/presentation/functional_blocks.html#B26) → [D5](oomp_normalized/presentation/functional_blocks.html#B27) → [D6](oomp_normalized/presentation/functional_blocks.html#B28)

Input side · TP7.P$1, U1.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
