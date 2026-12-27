# Adafruit CH334F Mini 4-Port USB Hub Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch334_f_breakout_pcb_adafruit_ch334_f_mini_4_port_usb_hub_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch334_f_breakout_pcb_adafruit_ch334_f_mini_4_port_usb_hub_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 30 eligible references (73.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 68 other references. The PCB contains 68 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ACTLED0, P1LED0, P2LED0 | 3 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP3, JP4, JP5 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| P3LED0, P4LED0 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$23, U$28, U$29, U$31 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 100uF | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 100uF | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 100uF | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| PTC2 | 5V/2A | 0805-NO | No supported OOMP component family could be inferred. |
| X1 | USB C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X2 | CH334F | QFN24_4MM | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **163 DRC violations** (45 errors and 118 warnings) and **20 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-CH334F-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch334_f_breakout_pcb_adafruit_ch334_f_mini_4_port_usb_hub_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_hub](../../navigation/board_pattern/usb_hub/README.md) / [adafruit](../../navigation/board_pattern/usb_hub/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit CH334 F Mini 4 Port USB Hub Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Port indicators](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [port_status](../../navigation/functional_block/indicator/port_status/README.md) / [adafruit](../../navigation/functional_block/indicator/port_status/adafruit/README.md) / [adaf_635d73](../../navigation/functional_block/indicator/port_status/adafruit/adaf_635d73/README.md) | [P1LED0 GREEN](https://oom.lt/electronic_led_0603_green) · [P2LED0 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) · [P3LED0 GREEN](https://oom.lt/electronic_led_0603_green) · [P4LED0 GREEN](https://oom.lt/electronic_led_0603_green) · [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_635d73](../../navigation/functional_block/indicator/activity/adafruit/adaf_635d73/README.md) | [ACTLED0 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_7b2916/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_7b2916_b4](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_7b2916_b4/README.md) | [R2 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/clock/crystal/adafruit/adaf_7b2916/README.md) | Y1 12MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Ch334f](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_hub](../../navigation/functional_block/communication/usb_hub/README.md) / [ch334f](../../navigation/functional_block/communication/usb_hub/ch334f/README.md) / [adafruit](../../navigation/functional_block/communication/usb_hub/ch334f/adafruit/README.md) / [adaf_635d73](../../navigation/functional_block/communication/usb_hub/ch334f/adafruit/adaf_635d73/README.md) | X2 CH334F (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/connector/header/adafruit/adaf_7b2916/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7b2916_b8](../../navigation/functional_block/connector/header/adafruit/adaf_7b2916_b8/README.md) | [JP2 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_635d73](../../navigation/functional_block/connector/header/adafruit/adaf_635d73/README.md) | [JP3 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_635d73_b10](../../navigation/functional_block/connector/header/adafruit/adaf_635d73_b10/README.md) | [JP4 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7b2916_b9](../../navigation/functional_block/connector/header/adafruit/adaf_7b2916_b9/README.md) | [JP5 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/connector/usb/adafruit/adaf_7b2916/README.md) | [X1 USB C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7b2916/README.md) | [C3 100uF](https://oom.lt/electronic_capacitor_1206_100_micro_farad) (candidate) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7b2916/README.md) | [C4 100uF](https://oom.lt/electronic_capacitor_1206_100_micro_farad) (candidate) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7b2916/README.md) | [C5 100uF](https://oom.lt/electronic_capacitor_1206_100_micro_farad) (candidate) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7b2916/README.md) | [C6 100uF](https://oom.lt/electronic_capacitor_1206_100_micro_farad) (candidate) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6609c1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6609c1/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Fuse](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=635d73&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [adafruit](../../navigation/functional_block/protection/fuse/adafruit/README.md) / [adaf_7b2916](../../navigation/functional_block/protection/fuse/adafruit/adaf_7b2916/README.md) | PTC2 5V/2A (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 and JP5 share DPH and DMH. Four downstream pairs reach headers. PTC2 links 5.0V to VBUS. Y1 spans XIN and XOUT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 99 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
