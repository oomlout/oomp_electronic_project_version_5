# adapters/BulkyMIDI-32 Wavetable/BulkyMIDI-32 Wavetable

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_wavetable_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_midi_32_bulky_midi_32_wavetable_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **4 of 16 eligible references (25.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_quarter_watt_through_hole_2200_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_quarter_watt_through_hole_220_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | Wavetable | BulkyMIDI-32:Wavetable | No supported OOMP component family could be inferred. |
| J2 | MIDI_IN | audio_jack:PJ-317_IN | No supported OOMP component family could be inferred. |
| J3 | MIDI_IN_TYPE | solder_bridge:select_swappable | No supported OOMP component family could be inferred. |
| J4 | AUDIO_IN | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | SWAP_LR | solder_bridge:select_swappable | No supported OOMP component family could be inferred. |
| J6 | MIDI_OUT_TYPE | solder_bridge:select_swappable | No supported OOMP component family could be inferred. |
| J7 | MIDI_OUT | audio_jack:PJ-317_OUT | No supported OOMP component family could be inferred. |
| U1 | 6N138 | Package_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U3 | 74LS00 | Package_DIP:DIP-14_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BulkyMIDI-32)
