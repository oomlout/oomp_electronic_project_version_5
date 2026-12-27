# Adafruit TLV320DAC3100 I2S DAC

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 60 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C11, C12, C19, C22 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C15, C16, C20, C21 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R8, R9 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$12, U$13, U$14 | 3 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF/6.3V | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 100uF/6.3V | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| E$1 | — | SYMBOL_MINUS | No supported OOMP component family could be inferred. |
| U1 | TLV320DAC3100 | TLV320DAC3100 | No supported OOMP component family could be inferred. |
| U3 | AP2127K-1.8 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | CON_JST_PH_2PIN_MTPH2 | JSTPH2 | No supported OOMP component family could be inferred. |
| X3 | TRRS_2SWITCH_PJ332A | PJ-332A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **254 DRC violations** (27 errors and 227 warnings) and **64 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TLV320DAC3100-I2S-DAC-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [adafruit](../../navigation/board_pattern/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit TLV320 DAC3100 I2 S DAC modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · DAC and outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [dac](../../navigation/functional_block/audio/dac/README.md) / [adafruit](../../navigation/functional_block/audio/dac/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/audio/dac/adafruit/adaf_d9dc20/README.md) | U1 TLV320DAC3100 (unmatched) · [C1 100uF/6.3V](https://oom.lt/electronic_capacitor_1210_100_micro_farad) (candidate) · [C2 100uF/6.3V](https://oom.lt/electronic_capacitor_1210_100_micro_farad) (candidate) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microphone link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/configuration/mode/adafruit/adaf_d9dc20/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) · [R3 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_d9dc20/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2127K-1.8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_d9dc20/README.md) | U3 AP2127K-1.8 (unmatched) · [C15 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · AP2127K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_16b84b/README.md) | [U2 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_d9dc20/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b/README.md) | [C20 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b/README.md) | [C21 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_d9dc20_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_d9dc20_b13/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b15/README.md) | [C22 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Trrs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [trrs](../../navigation/functional_block/connector/audio/trrs/README.md) / [adafruit](../../navigation/functional_block/connector/audio/trrs/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/connector/audio/trrs/adafruit/adaf_d9dc20/README.md) | X3 TRRS_2SWITCH_PJ332A (unmatched) |
| [B7 · DAC bus and speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/connector/header/adafruit/adaf_d9dc20/README.md) | [JP3 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B8 · Analog audio and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d9dc20_b8](../../navigation/functional_block/connector/header/adafruit/adaf_d9dc20_b8/README.md) | [JP1 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_d9dc20](../../navigation/functional_block/connector/jst/adafruit/adaf_d9dc20/README.md) | X1 CON_JST_PH_2PIN_MTPH2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

N$1 has a 0.2032 mm back trace across SJ1.2 MIC and .1 MICDET despite OPEN name. Pad 3 AGND separate. Cut unknown. VIN feeds SPKVDD, 1.8V DVDD, 3.3V analog and I/O.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | DAC bus and speaker | SPKM/SPKP reach X1. SCL and SDA pull to 3.3V. DATA_IN, WORDSEL_IN, BITCLK_IN and MCLK reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Analog audio and reset | MIC has a copper link to MICDET at SJ1. MICBIAS via R3. AIN1/2, GPIO1, reset and coupled OUTR/L. |
<!-- catalogue-blocks:end -->
