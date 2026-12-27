# Hardware/Danger_Shield-v17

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

OOMP matched **1 of 32 eligible references (3.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| LED1 | Red | LED5MM | Component family was inferred, but package size was not. |
| LED2 | Yellow | LED5MM | Component family was inferred, but package size was not. |
| LED3 | Yellow | LED5MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | CdS | PHOTOCELL | Component family was inferred, but package size was not. |
| R6 | Slider3 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R7 | Slider2 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R8 | Slider1 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R9 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R10 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R11 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R12 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R13 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R14 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R15 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R16 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R30 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | Button1 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S2 | Button2 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S3 | Button3 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S4 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| SG1 | BUZZER | BUZZER-12MM | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_VIAS | No supported OOMP component family could be inferred. |
| U2 | 74595NLS | DIL16 | No supported OOMP component family could be inferred. |
| U4 | TMP36 | TO-92 | No supported OOMP component family could be inferred. |
| U6 | 7-SEGMENT-DISPLAY-1{dblquote}-RED | 7-SEGMENT-1_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/DangerShield)


<!-- catalogue-blocks:start -->
## Functional blocks

74LS595N drives the display via R9 to R16. R4 links D2 to D9. A3 senses the CdS divider and A4 takes TMP36 output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 119 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Serial cascade | U2 QH* feeds SERIAL_OUT. LATCH and CLOCK share U2 inputs. Pin 1 takes VCC. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B10) | Shield host | A0 to A4 read controls and sensors. D3 feeds SG1. D4, D7 and D8 feed U2. D10 to D12 take buttons. |
<!-- catalogue-blocks:end -->
