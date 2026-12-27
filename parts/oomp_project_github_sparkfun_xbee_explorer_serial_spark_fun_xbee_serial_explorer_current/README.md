# Hardware/SparkFun_XBee_Serial_Explorer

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

OOMP matched **24 of 36 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C8 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R7, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | RS232 | DB9 | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| Q1 | MBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | TAC_SWITCHSMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | MAX232SOIC16 | SO016 | No supported OOMP component family could be inferred. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | LM117 | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_Serial)


<!-- catalogue-blocks:start -->
## Functional blocks

U2 DOUT feeds U1 T1IN. R1OUT returns to DIN. SJ1 and SJ2 select RS232 line order. Q1 inverts DTR.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 143 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.
<!-- catalogue-blocks:end -->
