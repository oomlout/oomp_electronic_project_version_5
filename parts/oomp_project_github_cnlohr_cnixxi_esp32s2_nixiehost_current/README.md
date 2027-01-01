# esp32s2-nixiehost/esp32s2-nixiehost

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnixxi_esp32s2_nixiehost_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnixxi_esp32s2_nixiehost_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **27 of 60 eligible references (45.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 84 other references. The PCB contains 60 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7 | 5 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C12 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C11, C13, C15 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1 | 1 | [`electronic_inductor_0402_6_8_nano_henry`](https://oom.lt/electronic_inductor_0402_6_8_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R9, R10 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R11, R12 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ANT | Resistor_SMD:R_1206_3216Metric | No supported OOMP component family could be inferred. |
| C1 | NP | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C2 | NP | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| D1 | USBLC6-2P6-TVS | Package_TO_SOT_SMD:SOT-666 | Component family was inferred, but package size was not. |
| D2 | SCH | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| J1 | USB_C_Receptacle_USB2.0 | Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| J3 | OUTPUTPINS0 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J4 | OUTPUTPINS1 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J5 | OUTPUTPINS2 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J6 | OUTPUTPINS3 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J7 | OUTPUTSLOTS0 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J8 | OUTPUTSLOTS1 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J9 | OUTPUTSLOTS2 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J10 | OUTPUTSLOTS3 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J11 | OUTPUTPINS5 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J12 | OUTPUTPINS4 | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J13 | OUTPUTSLOTS5 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J14 | OUTPUTSLOTS4 | nixiehostslot:nixiehostslot | Component family was inferred, but package size was not. |
| J15 | ~ | MountingHole:MountingHole_3.5mm_Pad | Component family was inferred, but package size was not. |
| J16 | ~ | MountingHole:MountingHole_3.5mm_Pad | Component family was inferred, but package size was not. |
| J17 | ~ | MountingHole:MountingHole_3.5mm_Pad | Component family was inferred, but package size was not. |
| J18 | ~ | MountingHole:MountingHole_3.5mm_Pad | Component family was inferred, but package size was not. |
| SW1 | TS-1187A-B-A-B | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| T1 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| T2 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| T3 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| T4 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| T5 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| T6 | TOUCH | TouchPadTest:TouchExposed6 | No supported OOMP component family could be inferred. |
| U1 | ESP32-S2 | localparts:ESP32S2 | No supported OOMP component family could be inferred. |
| U2 | ME6206A36M3G | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| Y1 | 40MHz | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | Component family was inferred, but package size was not. |
| Y2 | 32.786k | Crystal:Crystal_SMD_2012-2Pin_2.0x1.2mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnixxi)
