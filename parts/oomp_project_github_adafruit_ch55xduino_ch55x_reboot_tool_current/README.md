# pcb/ch55xRebootTool/ch55xRebootTool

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

OOMP matched **19 of 29 eligible references (65.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1, F2, F3 | 3 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| USB1, USB2, USB4 | 3 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | CH443K | DCK_R-PDSO-G6 | No supported OOMP component family could be inferred. |
| IC2 | CH443K | DCK_R-PDSO-G6 | No supported OOMP component family could be inferred. |
| IC3 | 741G08DCKAHCT | SC70-5 | No supported OOMP component family could be inferred. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| T1 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| T2 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| T3 | PMOSSOT23 | SOT-23 | No supported OOMP component family could be inferred. |
| U2 | CH552G | MY_IC_SO16 | No supported OOMP component family could be inferred. |
| USB3 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |
| USB5 | 292303-1 | 292303-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- catalogue-blocks:start -->
## Functional blocks

IC1/2 read CH443K against 741G3157 symbols. P3.3 selects the USB pair. T1 and T2 control separate target and peripheral rails. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 136 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | Port 1 and reset | P1.1, P1.4–7 and RST reach U2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | P3.0–4 reach U2. P3.3 also drives LED2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | P3.0 and P3.1 reach U2 alongside ground. |
<!-- catalogue-blocks:end -->
