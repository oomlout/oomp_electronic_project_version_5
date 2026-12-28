# Adafruit PiTFT+ 3.2in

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

OOMP matched **24 of 43 eligible references (55.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 71 other references. The PCB contains 79 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R15, R16, R17, R18 | 6 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R11 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R20 | 4 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R22, R23 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$15, U$16, U$17, U$20 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| GPIO5 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO6 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO12 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO13 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO16 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO19 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO20 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO21 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| GPIO26 | TESTPOINT1.5X2.0MM_NOCREAM | PAD-1.5X2.0 | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| JP1 | HEADER-2X13-SMT | 2X13_SMT_MALE | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_SMT | RASPBERRYPI_BPLUS_SHIELD_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | STMPE610 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U$1 | DISP_LCD_6LED_240X320_50PIN | TFT_3.2IN_240X320_50PIN | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiTFT-Plus-3.2-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_plus_3_2_pcb_adafruit_pi_tft_3_2in_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [spi](../../navigation/board_pattern/display/spi/README.md) / [example_0006](../board_pattern_display_spi/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pi TFT+ 3.2in modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0377/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0308/README.md) |

**Still to verify** · Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.

[Eeprom](#circuit-1) | [Backlight](#circuit-2) | [Panel](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Strap](#circuit-6) | [GPIO header](#circuit-7) | [Switch](#circuit-8) | [Touch](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Reset](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Eeprom · U1 · CAT24C32

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [example_0003](../functional_block_memory_eeprom_cat24c32/example/example_0003/README.md) | U1 CAT24C32 (unmatched) · [R12 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R13 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R14 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

<a name="circuit-2"></a>
### Backlight · Q2 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [backlight](../../navigation/functional_block/display/backlight/README.md) / [example_0012](../functional_block_display_backlight/example/example_0012/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R20 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-3"></a>
### Panel · U$1 · DISP_LCD_6LED_240X320_50PIN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0039](../functional_block_display_panel/example/example_0039/README.md) | U$1 DISP_LCD_6LED_240X320_50PIN (unmatched) |

<a name="circuit-4"></a>
### Rail bias · 6 × 100 · 3 × 10K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0597](../functional_block_analog_rail_bias/example/example_0597/README.md) | [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B5 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0602](../functional_block_analog_rail_bias/example/example_0602/README.md) | [R15 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B6 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0603](../functional_block_analog_rail_bias/example/example_0603/README.md) | [R16 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B7 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0604](../functional_block_analog_rail_bias/example/example_0604/README.md) | [R17 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B8 · Rail bias · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0605](../functional_block_analog_rail_bias/example/example_0605/README.md) | [R18 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B9 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0606](../functional_block_analog_rail_bias/example/example_0606/README.md) | [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B10 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0598](../functional_block_analog_rail_bias/example/example_0598/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B11 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0599](../functional_block_analog_rail_bias/example/example_0599/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B12 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0600](../functional_block_analog_rail_bias/example/example_0600/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B13 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0601](../functional_block_analog_rail_bias/example/example_0601/README.md) | R8 DNP (unmatched) |

<a name="circuit-5"></a>
### Resistor · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0305](../functional_block_analog_resistor/example/example_0305/README.md) | [R22 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B15 · Resistor · R23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0306](../functional_block_analog_resistor/example/example_0306/README.md) | [R23 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

<a name="circuit-6"></a>
### Strap · WPJ1 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · WPJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0348](../functional_block_configuration_strap/example/example_0348/README.md) | WPJ1 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-7"></a>
### GPIO header · 2 × 13 · 2.54 mm · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1100](../functional_block_connector_header/example/example_1100/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP1 HEADER-2X13-SMT (unmatched) |
| [B18 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0018](../functional_block_connector_host_raspberry_pi/example/example_0018/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 RASPBERRYPI_BPLUS_SMT (unmatched) |

<a name="circuit-8"></a>
### Switch · 4 × SWITCH_PUSHBUTTONEVQ-PE

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0359](../functional_block_input_switch/example/example_0359/README.md) | SW1 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B20 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0360](../functional_block_input_switch/example/example_0360/README.md) | SW2 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B21 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0361](../functional_block_input_switch/example/example_0361/README.md) | SW3 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B22 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0362](../functional_block_input_switch/example/example_0362/README.md) | SW4 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |

<a name="circuit-9"></a>
### Touch · U2 · STMPE610

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Touch · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [stmpe610](../../navigation/functional_block/input/touch/stmpe610/README.md) / [example_0004](../functional_block_input_touch_stmpe610/example/example_0004/README.md) | U2 STMPE610 (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0718](../functional_block_power_supply_bypass/example/example_0718/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B25 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0719](../functional_block_power_supply_bypass/example/example_0719/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Reset · IC5 · AXP803

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0080](../functional_block_programming_reset/example/example_0080/README.md) | IC5 AXP803 (unmatched) |

<a name="circuit-12"></a>
### Test contacts · 9 × TESTPOINT1.5X2.0MM_NOCREAM

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Test contacts · GPIO12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0344](../functional_block_test_contact/example/example_0344/README.md) | GPIO12 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B28 · Test contacts · GPIO13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0345](../functional_block_test_contact/example/example_0345/README.md) | GPIO13 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B29 · Test contacts · GPIO16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0346](../functional_block_test_contact/example/example_0346/README.md) | GPIO16 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B30 · Test contacts · GPIO19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0347](../functional_block_test_contact/example/example_0347/README.md) | GPIO19 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B31 · Test contacts · GPIO20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0348](../functional_block_test_contact/example/example_0348/README.md) | GPIO20 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B32 · Test contacts · GPIO21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0349](../functional_block_test_contact/example/example_0349/README.md) | GPIO21 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B33 · Test contacts · GPIO26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0350](../functional_block_test_contact/example/example_0350/README.md) | GPIO26 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B34 · Test contacts · GPIO5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0351](../functional_block_test_contact/example/example_0351/README.md) | GPIO5 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B35 · Test contacts · GPIO6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9150f&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0352](../functional_block_test_contact/example/example_0352/README.md) | GPIO6 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC5 carries AXP803 on an AXP083-SAG symbol. EEPROM WP uses SJ1. R8 on RT_INT is DNP. TFT and touch share SPI.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

35 blocks · 207 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Pi extension | SCLK, MOSI and MISO share the display and touch bus. TXD, RXD, SCL and SDA only pass through to RPI1. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B18) | Pi display host | TFT_CS and RT_CS separate display and touch. EECLK/EEDATA reach U1. UART and main I²C pass to JP1. |
<!-- catalogue-blocks:end -->
