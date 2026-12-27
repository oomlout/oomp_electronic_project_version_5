# Adafruit MAX9744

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

OOMP matched **41 of 58 eligible references (70.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 73 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C8, C10, C11, C13, C15 | 6 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9, C16, C17 | 4 | [`electronic_capacitor_0805_470_pico_farad`](https://oom.lt/electronic_capacitor_0805_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C22, C23 | 2 | [`electronic_capacitor_0805_470_nano_farad`](https://oom.lt/electronic_capacitor_0805_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2, Q4 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R10, R11, R12, R14, R15 | 10 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9 | 4 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$29, U$38, U$39, U$40 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 330µF | CELEC_3.5MM_8MM | Component family was inferred, but package size was not. |
| CN1 | 2.1mm | DCJACK_2MM_SMT | Component family was inferred, but package size was not. |
| FB1 | MPZ2012S221A | _0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | MPZ2012S221A | _0805 | The component value could not be normalized into an OOMP ID. |
| FB3 | MPZ2012S221A | _0805 | The component value could not be normalized into an OOMP ID. |
| FB4 | MPZ2012S221A | _0805 | The component value could not be normalized into an OOMP ID. |
| FB5 | MPZ2012S221A | _0805 | The component value could not be normalized into an OOMP ID. |
| J1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| J2 | SPKRIGHT | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| J3 | SPKLEFT | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| Q1 | AOD417 | TO252 | Component family was inferred, but package size was not. |
| Q3 | BS138 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U1 | MAX9744 | TQFN44_7MM | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| VR1 | Must be <1Kohm | TRIMPOT_100MILPTH | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | 4UCONN_19269 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX9744-Amplifier-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [adafruit](../../navigation/board_pattern/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit MAX9744 modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stereo amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [max9744](../../navigation/functional_block/audio/amplifier/max9744/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/max9744/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/audio/amplifier/max9744/adafruit/adaf_b32588/README.md) | U1 MAX9744 (unmatched) · [C5 2.2µF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C6 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C8 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C13 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C15 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C10 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C11 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B2 · Left input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input_filter](../../navigation/functional_block/audio/input_filter/README.md) / [adafruit](../../navigation/functional_block/audio/input_filter/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/audio/input_filter/adafruit/adaf_b32588/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) · [R6 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) · [C22 0.47µF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |
| [B3 · Right input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input_filter](../../navigation/functional_block/audio/input_filter/README.md) / [adafruit](../../navigation/functional_block/audio/input_filter/adafruit/README.md) / [adaf_b32588_b3](../../navigation/functional_block/audio/input_filter/adafruit/adaf_b32588_b3/README.md) | [R9 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) · [R7 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) · [C23 0.47µF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |
| [B4 · Output leg 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/audio/output_filter/adafruit/adaf_b32588/README.md) | FB2 MPZ2012S221A (unmatched) · [C9 470pF](https://oom.lt/electronic_capacitor_0805_470_pico_farad) |
| [B5 · Output leg 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_b32588_b5](../../navigation/functional_block/audio/output_filter/adafruit/adaf_b32588_b5/README.md) | FB3 MPZ2012S221A (unmatched) · [C7 470pF](https://oom.lt/electronic_capacitor_0805_470_pico_farad) |
| [B6 · Output leg 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_b32588_b6](../../navigation/functional_block/audio/output_filter/adafruit/adaf_b32588_b6/README.md) | FB4 MPZ2012S221A (unmatched) · [C17 470pF](https://oom.lt/electronic_capacitor_0805_470_pico_farad) |
| [B7 · Output leg 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_b32588_b7](../../navigation/functional_block/audio/output_filter/adafruit/adaf_b32588_b7/README.md) | FB5 MPZ2012S221A (unmatched) · [C16 470pF](https://oom.lt/electronic_capacitor_0805_470_pico_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SDA translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_b32588/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B9 · SCL translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_b32588_b9](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_b32588_b9/README.md) | Q3 BS138 (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B10 · Mute control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [inverter](../../navigation/functional_block/level_translation/inverter/README.md) / [adafruit](../../navigation/functional_block/level_translation/inverter/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/level_translation/inverter/adafruit/adaf_b32588/README.md) | [Q4 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R14 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R15 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_b32588/README.md) | U2 MIC5225-3.3 (unmatched) · [C2 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_1d1e1d_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_1d1e1d_b16/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b32588/README.md) | C1 330µF (unmatched) |
| [B34 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_b32588/README.md) | FB1 MPZ2012S221A (unmatched) |
| [B35 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/input_switch/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/power_supply/input_switch/adafruit/adaf_b32588/README.md) | Q1 AOD417 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/analog/diode/adafruit/adaf_b32588/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B13 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_b32588_b13](../../navigation/functional_block/analog/diode/adafruit/adaf_b32588_b13/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B14 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_b32588_b14](../../navigation/functional_block/analog/diode/adafruit/adaf_b32588_b14/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B15 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_b32588_b15](../../navigation/functional_block/analog/diode/adafruit/adaf_b32588_b15/README.md) | [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B16 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [adafruit](../../navigation/functional_block/analog/potentiometer/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/analog/potentiometer/adafruit/adaf_b32588/README.md) | VR1 Must be &lt;1Kohm (unmatched) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b32588/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b32588_b20](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b32588_b20/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/address_bias/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/configuration/address_bias/adafruit/adaf_b32588/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B18 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/address_bias/adafruit/README.md) / [adaf_b32588_b18](../../navigation/functional_block/configuration/address_bias/adafruit/adaf_b32588_b18/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B21 · Mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/configuration/mode/adafruit/adaf_b32588/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/configuration/strap/adafruit/adaf_b32588/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B23 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/configuration/address/adafruit/adaf_b32588/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B24 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_b32588_b24](../../navigation/functional_block/configuration/address/adafruit/adaf_b32588_b24/README.md) | SJ4 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/connector/audio/adafruit/adaf_b32588/README.md) | X2 3.5mm (unmatched) |
| [B26 · Amp controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/connector/header/adafruit/adaf_b32588/README.md) | [JP2 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B27 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [adafruit](../../navigation/functional_block/connector/power/barrel/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/connector/power/barrel/adafruit/adaf_b32588/README.md) | CN1 2.1mm (unmatched) |
| [B28 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b32588](../../navigation/functional_block/connector/terminal/adafruit/adaf_b32588/README.md) | J1 3.5mm (unmatched) |
| [B29 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b32588_b29](../../navigation/functional_block/connector/terminal/adafruit/adaf_b32588_b29/README.md) | X1 3.5mm (unmatched) |
| [B30 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b32588_b30](../../navigation/functional_block/connector/terminal/adafruit/adaf_b32588_b30/README.md) | J3 SPKLEFT (unmatched) |
| [B31 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b32588_b31](../../navigation/functional_block/connector/terminal/adafruit/adaf_b32588_b31/README.md) | J2 SPKRIGHT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q3 is marked BS138. Check its exact part. SJ5 can ground SCL while VR1 taps SDA/VOL. SJ1 can bypass the FB1 return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

35 blocks · 184 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Amp controls | SDA and SCL cross Q2 and Q3. LEFTIN and RIGHTIN feed the input capacitors. Address, mute, shutdown and sync use separate paths. |
<!-- catalogue-blocks:end -->
