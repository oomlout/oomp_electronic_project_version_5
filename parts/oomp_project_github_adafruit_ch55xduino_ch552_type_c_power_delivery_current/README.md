# pcb/powerDeliveryBoard/CH552_typeC_Power_Delivery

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

OOMP matched **16 of 29 eligible references (55.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D2 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D3 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D4 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D5 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D6 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D7 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D8 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| J3 | 629722000214 | 629722000214 | No supported OOMP component family could be inferred. |
| R4 | 14.7K | R0805 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| U1 | MCP1703CB | SOT23 | No supported OOMP component family could be inferred. |
| U2 | CH552G | MY_IC_SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- catalogue-blocks:start -->
## Functional blocks

J3 CC1 and CC2 reach P1.4 and P1.5. S1 can bias D+ through R1. J4 and J5 expose VUSB ahead of U1. P3.6 and P3.7 reach D+ and D-. LED2 reports P3.3. The two diode chains meet at P3.4. Firmware and PD negotiation unknown. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 8 | B14, B8, B12, B6, B4, B1, B7 | 67.46 |
| `3.3V` | supply | 2 | B7 | 1.80 |
| `GND` | return | 17 | B14, B7, B8, B11, B12, B13, B9, B10, B6, B5, B4 | 113.27 |
| `VUSB` | supply | 8 | B8, B13, B9, B10 | 26.12 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
