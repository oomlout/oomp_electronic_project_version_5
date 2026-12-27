# Adafruit USB Host BFF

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

OOMP matched **23 of 30 eligible references (76.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C17, C18, C24 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6, C7 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C19, C20 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R6, R7 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| PTC1 | 500mA | 0805-NO | No supported OOMP component family could be inferred. |
| Q1 | DMG3415UFY | DFN2015-3 | Component family was inferred, but package size was not. |
| U1 | MAX3421E | PQFP32_5X5MM | No supported OOMP component family could be inferred. |
| X3 | MicroUSB | SHOU_MICROXNJ073 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz/12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |
| Z3 | PGB1010402 | CT_CN0402 | No supported OOMP component family could be inferred. |
| Z4 | PGB1010402 | CT_CN0402 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Host-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_host](../../navigation/board_pattern/usb_host/README.md) / [spi](../../navigation/board_pattern/usb_host/spi/README.md) / [adafruit](../../navigation/board_pattern/usb_host/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit USB Host BFF modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [adafruit](../../navigation/functional_block/clock/crystal_network/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/clock/crystal_network/adafruit/adaf_bb6eef/README.md) | Y1 12MHz/12pF (unmatched) · [C19 22 pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C20 22 pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Host supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_bb6eef/README.md) | Q1 DMG3415UFY (unmatched) · [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) (candidate) · [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · SJ1 SOLDERJUMPER (unmatched) · SJ2 SOLDERJUMPER (unmatched) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef_b17/README.md) | [C4 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef_b18/README.md) | [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef_b17/README.md) | [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B20 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_bb6eef/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · USB protection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [usb](../../navigation/functional_block/protection/usb/README.md) / [adafruit](../../navigation/functional_block/protection/usb/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/protection/usb/adafruit/adaf_bb6eef/README.md) | Z3 PGB1010402 (unmatched) · Z4 PGB1010402 (unmatched) · [FB2 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |
| [B22 · Fuse](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [adafruit](../../navigation/functional_block/protection/fuse/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/protection/fuse/adafruit/adaf_bb6eef/README.md) | PTC1 500mA (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/indicator/activity/adafruit/adaf_bb6eef/README.md) | [PWR0 Green](https://oom.lt/electronic_led_0603_green) · [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/analog/capacitor/adafruit/adaf_bb6eef/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_bb6eef_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_bb6eef_b6/README.md) | [C24 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_bb6eef/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/analog/resistor/adafruit/adaf_bb6eef/README.md) | [R1 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_bb6eef_b9](../../navigation/functional_block/analog/resistor/adafruit/adaf_bb6eef_b9/README.md) | [R3 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Max3421e](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_host](../../navigation/functional_block/communication/usb_host/README.md) / [max3421e](../../navigation/functional_block/communication/usb_host/max3421e/README.md) / [adafruit](../../navigation/functional_block/communication/usb_host/max3421e/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/communication/usb_host/max3421e/adafruit/adaf_bb6eef/README.md) | U1 MAX3421E (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/connector/header/adafruit/adaf_bb6eef/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bb6eef_b12](../../navigation/functional_block/connector/header/adafruit/adaf_bb6eef_b12/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66458_b13](../../navigation/functional_block/connector/header/adafruit/adaf_d66458_b13/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B14 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/connector/usb/adafruit/adaf_bb6eef/README.md) | X3 MicroUSB (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_bb6eef/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 uses CS and IRQ. R1 and R3 are USB series elements. Z3 and Z4 return via FB2 on a separate net from reset. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
- FB2 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
- Q2 — SC70 footprint conflicts with SOT-23 BSS138 match
<!-- catalogue-blocks:end -->
