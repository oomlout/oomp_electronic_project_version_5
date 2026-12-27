# Adafruit Proto Tripler PiCowbell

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

OOMP matched **21 of 31 eligible references (67.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 103 other references. The PCB contains 89 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_19_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7, JP8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6 | 3 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$7, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB2 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB3 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| ENA_SW0 | SPDT_RA | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| LED3 | WS2812B_3535FULL | LED3535_FULLPADS | Component family was inferred, but package size was not. |
| Q3 | DMG3415UFY | DFN2015-3 | Component family was inferred, but package size was not. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| U1 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | EYE_SPI_DISPLAY_SLIM | EYE_SPI_DISPLAY_SLIM | No supported OOMP component family could be inferred. |
| X3 | JST_2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Tripler-PiCowbell-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

CB1 through CB3 share Pico signals. The shorter rows omit different end contacts. U1 and Q3 provide battery support.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 669 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Pico ADC and GPIO | IO18 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Pico GPIO | IO0 to IO13 and common ground parallel the Pico contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Pico GPIO | IO1 to IO15 and common ground parallel the Pico contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Pico ADC and GPIO | IO16 to IO22 without VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Pico GPIO | IO0 to IO15 and common ground parallel the Pico contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Pico ADC and GPIO | IO16 to IO22 with VBUS. AD0 to AD2, VREF and VSYS share the host contacts. |
| [CB1](oomp_normalized/presentation/functional_blocks.html#B19) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB2](oomp_normalized/presentation/functional_blocks.html#B20) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |
| [CB3](oomp_normalized/presentation/functional_blocks.html#B21) | Pico expansion | IO0 to IO22 and AD0 to AD2 share three host sites. Check VBUS, VSYS, reset and enable. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED3](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · R6.2 (22K, other side C1.2, C2.2, CB1.S15, CB1.S16, CB1.S25, CB1.S26, CB1.S35, CB1.S36, CB1.S45, CB1.S46, CB1.S5, CB1.S55, CB1.S56, CB1.S6, CB1.S65, CB1.S66, CB1.S75, CB1.S76, CB1.T15, CB1.T16, CB1.T25, CB1.T26, CB1.T35, CB1.T36, CB1.T45, CB1.T46, CB1.T5, CB1.T55, CB1.T56, CB1.T6, CB1.T65, CB1.T66, CB1.T75, CB1.T76, CB2.S15, CB2.S16, CB2.S25, CB2.S26, CB2.S35, CB2.S36, CB2.S45, CB2.S46, CB2.S5, CB2.S55, CB2.S56, CB2.S6, CB2.S65, CB2.S66, CB2.S75, CB2.S76, CB2.T15, CB2.T16, CB2.T25, CB2.T26, CB2.T35, CB2.T36, CB2.T45, CB2.T46, CB2.T5, CB2.T55, CB2.T56, CB2.T6, CB2.T65, CB2.T66, CB2.T75, CB2.T76, CB3.S15, CB3.S16, CB3.S25, CB3.S26, CB3.S35, CB3.S36, CB3.S45, CB3.S46, CB3.S5, CB3.S55, CB3.S56, CB3.S6, CB3.S65, CB3.S66, CB3.S75, CB3.S76, CB3.T15, CB3.T16, CB3.T25, CB3.T26, CB3.T35, CB3.T36, CB3.T45, CB3.T46, CB3.T5, CB3.T55, CB3.T56, CB3.T6, CB3.T65, CB3.T66, CB3.T75, CB3.T76, CONN1.1, ENA_SW0.A, JP1.13, JP1.18, JP1.3, JP1.8, JP2.13, JP2.18, JP2.3, JP2.8, JP5.13, JP5.18, JP5.3, JP5.8, JP6.12, JP6.17, JP6.2, JP6.7, JP7.13, JP7.18, JP7.3, JP7.8, JP8.1, JP8.11, JP8.16, JP8.6, LED2.C, LED3.4, R3.2, R5.1, SJ1.2, SW1.2, SW1.MT1, SW1.MT2, U1.2, X1.3, X1.SUPPORT1, X1.SUPPORT2, X3.1, X3.NC1, X3.NC2), SJ3.2

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
