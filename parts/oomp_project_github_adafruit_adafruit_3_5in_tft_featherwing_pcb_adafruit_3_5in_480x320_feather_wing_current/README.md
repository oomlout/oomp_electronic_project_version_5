# Adafruit 3.5in 480x320 FeatherWing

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

OOMP matched **22 of 31 eligible references (71.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 66 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C16, C20 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_diode_schottky_sod_123_onsemi_mbr0540`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| ENABLE0 | 1 | [`electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) | EG1390 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R8 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R12 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U3 | 1 | [`electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx`](https://oom.lt/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 15uH | INDUCTOR_5X5MM_NR5040_NOTHERMALS | Component family was inferred, but package size was not. |
| MS2 | FEATHERWING_SMTDUAL | FEATHERWING_SMT2 | No supported OOMP component family could be inferred. |
| U2 | STMPE811 | QFN16_3MM | No supported OOMP component family could be inferred. |
| X1 | MicroSD | MICROSD | No supported OOMP component family could be inferred. |
| X2 | 3.5" TFT | TFT_3.5IN_320X480_50PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-3.5in-TFT-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0015](../board_pattern_display/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 3.5in 480x320 Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0666/README.md) · [SPI](../interface_digital_spi/example/example_0287/README.md) · [UART](../interface_digital_uart/example/example_0348/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0600/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0231/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0206/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Diode or](#circuit-2) | [Backlight](#circuit-3) | [Panel](#circuit-4) | [Rail bias](#circuit-5) | [Strap](#circuit-6) | [Power and data header](#circuit-7) | [Switch](#circuit-8) | [Touch](#circuit-9) | [Removable](#circuit-10) | [+5V rail bypass](#circuit-11) | [3.3V rail bypass](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Reset · IC4 · APX803-SAG

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0062](../functional_block_programming_reset/example/example_0062/README.md) | IC4 APX803-SAG (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Diode or · D3 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Diode or · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0015](../functional_block_power_supply_diode_or/example/example_0015/README.md) | D3 MBR120 (unmatched) · D4 MBR120 (unmatched) |

<a name="circuit-3"></a>
### Backlight · U3 · FAN5333BSX

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backlight · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0024](../functional_block_drive_backlight/example/example_0024/README.md) | [U3 FAN5333BSX](https://oom.lt/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx) · L1 15uH (unmatched) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [R1 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C20 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · D1 MM3Z24VT1G (unmatched) |

<a name="circuit-4"></a>
### Panel · X2 · 3.5" TFT

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Panel · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0031](../functional_block_display_panel/example/example_0031/README.md) | X2 3.5" TFT (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 3 × 100K · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0467](../functional_block_analog_rail_bias/example/example_0467/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0468](../functional_block_analog_rail_bias/example/example_0468/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B7 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0469](../functional_block_analog_rail_bias/example/example_0469/README.md) | [R8 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B8 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0470](../functional_block_analog_rail_bias/example/example_0470/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-6"></a>
### Strap · 4 × SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0356](../functional_block_configuration_strap/example/example_0356/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0257](../functional_block_configuration_strap/example/example_0257/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B11 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0079](../functional_block_configuration_strap/example/example_0079/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B12 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0358](../functional_block_configuration_strap/example/example_0358/README.md) | SJ4 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-7"></a>
### Power and data header · MS2 · 56 pads

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Power and data header · MS2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0019](../functional_block_connector_feather/example/example_0019/README.md)<br>MS2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS2 FEATHERWING_SMTDUAL (unmatched) |

<a name="circuit-8"></a>
### Switch · EVQQ2 · Slide Switch

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0272](../functional_block_input_switch/example/example_0272/README.md) | [SW1 EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B15 · Switch · ENABLE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0273](../functional_block_input_switch/example/example_0273/README.md) | [ENABLE0 Slide Switch](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) |

<a name="circuit-9"></a>
### Touch · U2 · STMPE811

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Touch · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0003](../functional_block_input_touch/example/example_0003/README.md)<br>↳ Local bypass · C3 10uF · 3.3V to GND (inferred, 3.12 mm) | U2 STMPE811 (unmatched) |
| [B19 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Removable · X1 · MicroSD

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0040](../functional_block_memory_removable/example/example_0040/README.md) | X1 MicroSD (unmatched) |

<a name="circuit-11"></a>
### +5V rail bypass · 2 × 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · +5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B23 · +5V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0580](../functional_block_power_supply_bypass/example/example_0580/README.md) | [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-12"></a>
### 3.3V rail bypass · 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0229](../functional_block_power_supply_bypass/example/example_0229/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-13"></a>
### Test contacts · 26 × TESTPOINTPAD2MM

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0380](../functional_block_test_contact/example/example_0380/README.md) | TP1 TESTPOINTPAD2MM (unmatched) |
| [B25 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0370](../functional_block_test_contact/example/example_0370/README.md) | TP10 TESTPOINTPAD2MM (unmatched) |
| [B26 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0371](../functional_block_test_contact/example/example_0371/README.md) | TP11 TESTPOINTPAD2MM (unmatched) |
| [B27 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0372](../functional_block_test_contact/example/example_0372/README.md) | TP12 TESTPOINTPAD2MM (unmatched) |
| [B28 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0373](../functional_block_test_contact/example/example_0373/README.md) | TP13 TESTPOINTPAD2MM (unmatched) |
| [B29 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0374](../functional_block_test_contact/example/example_0374/README.md) | TP14 TESTPOINTPAD2MM (unmatched) |
| [B30 · Test contacts · TP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0375](../functional_block_test_contact/example/example_0375/README.md) | TP15 TESTPOINTPAD2MM (unmatched) |
| [B31 · Test contacts · TP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0376](../functional_block_test_contact/example/example_0376/README.md) | TP16 TESTPOINTPAD2MM (unmatched) |
| [B32 · Test contacts · TP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0377](../functional_block_test_contact/example/example_0377/README.md) | TP17 TESTPOINTPAD2MM (unmatched) |
| [B33 · Test contacts · TP18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0378](../functional_block_test_contact/example/example_0378/README.md) | TP18 TESTPOINTPAD2MM (unmatched) |
| [B34 · Test contacts · TP19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0379](../functional_block_test_contact/example/example_0379/README.md) | TP19 TESTPOINTPAD2MM (unmatched) |
| [B35 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0274](../functional_block_test_contact/example/example_0274/README.md) | TP2 TESTPOINTPAD2MM (unmatched) |
| [B36 · Test contacts · TP20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0381](../functional_block_test_contact/example/example_0381/README.md) | TP20 TESTPOINTPAD2MM (unmatched) |
| [B37 · Test contacts · TP21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0382](../functional_block_test_contact/example/example_0382/README.md) | TP21 TESTPOINTPAD2MM (unmatched) |
| [B38 · Test contacts · TP22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0383](../functional_block_test_contact/example/example_0383/README.md) | TP22 TESTPOINTPAD2MM (unmatched) |
| [B39 · Test contacts · TP23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0384](../functional_block_test_contact/example/example_0384/README.md) | TP23 TESTPOINTPAD2MM (unmatched) |
| [B40 · Test contacts · TP24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0385](../functional_block_test_contact/example/example_0385/README.md) | TP24 TESTPOINTPAD2MM (unmatched) |
| [B41 · Test contacts · TP25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0386](../functional_block_test_contact/example/example_0386/README.md) | TP25 TESTPOINTPAD2MM (unmatched) |
| [B42 · Test contacts · TP26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0387](../functional_block_test_contact/example/example_0387/README.md) | TP26 TESTPOINTPAD2MM (unmatched) |
| [B43 · Test contacts · TP27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0388](../functional_block_test_contact/example/example_0388/README.md) | TP27 TESTPOINTPAD2MM (unmatched) |
| [B44 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0275](../functional_block_test_contact/example/example_0275/README.md) | TP4 TESTPOINTPAD2MM (unmatched) |
| [B45 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0391](../functional_block_test_contact/example/example_0391/README.md) | TP5 TESTPOINTPAD2MM (unmatched) |
| [B46 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0392](../functional_block_test_contact/example/example_0392/README.md) | TP6 TESTPOINTPAD2MM (unmatched) |
| [B47 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0393](../functional_block_test_contact/example/example_0393/README.md) | TP7 TESTPOINTPAD2MM (unmatched) |
| [B48 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0394](../functional_block_test_contact/example/example_0394/README.md) | TP8 TESTPOINTPAD2MM (unmatched) |
| [B49 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0395](../functional_block_test_contact/example/example_0395/README.md) | TP9 TESTPOINTPAD2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check FAN5333BSX vs FAN5331 and STMPE811 vs STMPE610. RT_CS selects the SPI touch path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

49 blocks · 223 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS2](oomp_normalized/presentation/functional_blocks.html#B13) | Feather display and touch | SCLK, MOSI and MISO serve the display, card and touch controller with separate selects. |
<!-- catalogue-blocks:end -->
