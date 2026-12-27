# Adafruit PiCowbell HSTX DVI

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cow_bell_hstx_dvi_output_pcb_adafruit_pi_cowbell_hstx_dvi_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cow_bell_hstx_dvi_output_pcb_adafruit_pi_cowbell_hstx_dvi_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 116 other references. The PCB contains 110 footprints. The last render placed 12 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C11 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C14, C19 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C21 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_17_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R16, R17 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| R14 | 220 Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 220 Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | RKB2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | Slide_Vertical | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| X2 | 47151-0001 | MINIHDMI_CNCTECH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **343 DRC violations** (148 errors and 195 warnings) and **51 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiCowBell-HSTX-DVI-Output-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cow_bell_hstx_dvi_output_pcb_adafruit_pi_cowbell_hstx_dvi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [dvi](../../navigation/board_pattern/host_shield/dvi/README.md) / [adafruit](../../navigation/board_pattern/host_shield/dvi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi Cowbell HSTX DVI modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · HPD divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [adafruit](../../navigation/functional_block/level_translation/divider/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/level_translation/divider/adafruit/adaf_b078c7/README.md) | [R16 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R17 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B2 · DDC translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/adaf_b078c7/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) · [R1 10K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_e1d9e5](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_e1d9e5/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP4 HEADER-1X17](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) |
| [B7 · Hdmi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [hdmi](../../navigation/functional_block/connector/hdmi/README.md) / [adafruit](../../navigation/functional_block/connector/hdmi/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/connector/hdmi/adafruit/adaf_b078c7/README.md) | X2 47151-0001 (unmatched) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_e1d9e5](../../navigation/functional_block/connector/header/adafruit/adaf_e1d9e5/README.md) | [JP3 HEADER-1X17](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b078c7_b9](../../navigation/functional_block/connector/header/adafruit/adaf_b078c7_b9/README.md) | [JP1 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_e1d9e5_b10](../../navigation/functional_block/connector/header/adafruit/adaf_e1d9e5_b10/README.md) | [JP2 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Pico](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [adafruit](../../navigation/functional_block/connector/pico/adafruit/README.md) / [adaf_e1d9e5](../../navigation/functional_block/connector/pico/adafruit/adaf_e1d9e5/README.md) | CB1 PICOWBELL_THM (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_b078c7/README.md) | [R14 220 Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) (candidate) |
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_b078c7_b5](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_b078c7_b5/README.md) | [R15 220 Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) (candidate) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e1d9e5](../../navigation/functional_block/configuration/strap/adafruit/adaf_e1d9e5/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b078c7_b12](../../navigation/functional_block/input/switch/adafruit/adaf_b078c7_b12/README.md) | SW1 RKB2 (unmatched) |
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_e1d9e5](../../navigation/functional_block/input/switch/adafruit/adaf_e1d9e5/README.md) | SW2 Slide_Vertical (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b078c7/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b078c7_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b078c7_b15/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e1d9e5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b078c7_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b078c7_b16/README.md) | [C21 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R14 and R15 carry three data pairs and clock. X2 shell power contacts map to ground. Clock P and N reach GPIO14 and GPIO15. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 165 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
