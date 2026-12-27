# Adafruit DPI Kippah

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

OOMP matched **21 of 36 eligible references (58.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 58 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C8 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C7 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R14 | 3 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R7 | 3 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9, R10, R12 | 5 | [`electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R13 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | FERRITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB2 | FERRITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB4 | FERITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| IC1 | AR1100_SSOP | TSSOP20-5.3MMBODY | No supported OOMP component family could be inferred. |
| J1 | 40PINFPC4-1734839-0M | 4-1734839-0 | No supported OOMP component family could be inferred. |
| L1 | 6.8uH power L CID 2276 | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| R2 | 6Ω | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 33 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RPI1 | RASPBERRYPI_BPLUS-SMT+SLOTS | PI_HAT_SMT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| U3 | FAN5333BSX | SOT23-5@1 | No supported OOMP component family could be inferred. |
| X1 | MicroUSB | 4UCONN_20329 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-DPI-Kippah-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 value FAN5333BSX uses FAN5331 device. Check LEDK feedback. IC1 handles touch over separate USB from host RGB lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 234 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B24) | Pi host | R2 to R7, G2 to G7 and B2 to B7 share the display path with CLK, DE, HSYNC and VSYNC. |
<!-- catalogue-blocks:end -->
