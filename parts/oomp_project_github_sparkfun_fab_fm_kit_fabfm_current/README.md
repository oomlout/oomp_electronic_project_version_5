# hardware/fabfm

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

OOMP matched **4 of 29 eligible references (13.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C4 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C5 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C6 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C7 | 1nF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C8 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C9 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C10 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C11 | 220uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C12 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| IC2 | ATMEGA328P_PDIP_EZ_PB0 | DIL28-EZ-PB0 | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| J2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| R1 | 10k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 15k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 15k | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | DNP-330 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R5 | 10 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| U1 | LM386 | DIP08 | No supported OOMP component family could be inferred. |
| U2 | Encoder | ENCODER-16MM-QUAD | No supported OOMP component family could be inferred. |
| U3 | POT_SWITCHPOT_PTH_SWITCH | POT_PTH_SWITCH | No supported OOMP component family could be inferred. |
| U5 | V_REG_317SINK | TO220-ADJ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/fabFM-Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes SDA, SCL, RST and AOUT for a module. JP12 carries A0 to A3 and D9 to D10. JP1 DTR acts on MCU RESET independently of JP2 RST. U3 also switches RAW to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Amplified audio output | Connect the amplified signal through C11 and its ground return. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, D9, D10, GND · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, AOUT, GND, RST, SCL, SDA · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 / R3 15k |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Exposes GND, RAW |
<!-- catalogue-blocks:end -->
