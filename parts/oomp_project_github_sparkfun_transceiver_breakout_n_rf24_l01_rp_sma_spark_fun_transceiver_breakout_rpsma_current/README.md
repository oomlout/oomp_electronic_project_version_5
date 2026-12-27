# Hardware/SparkFun_Transceiver_Breakout_RPSMA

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

OOMP matched **13 of 20 eligible references (65.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_4_7_pico_farad`](https://oom.lt/electronic_capacitor_0402_4_7_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_1_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0402_1_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J$1 | 1 | [`electronic_connector_sma_edge_mount`](https://oom.lt/electronic_connector_sma_edge_mount) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 33nF | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| L1 | 3.9nH | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 2.7nH | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 8.2nH | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| Q1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| U1 | NRF24L01SMD | QFN20 | No supported OOMP component family could be inferred. |
| U2 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Transceiver_Breakout-nRF24L01_RP-SMA)


<!-- catalogue-blocks:start -->
## Functional blocks

U1 IRQ reaches IQR. L3 bridges ANT1 and ANT2. C7 couples the feed to J$1. Q1 spans XC1 and XC2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 71 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
